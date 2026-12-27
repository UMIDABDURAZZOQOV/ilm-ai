import logging
import os
import threading
import time
from datetime import datetime, timezone

logger = logging.getLogger(__name__)

LLM_PRIMARY = (os.environ.get("LLM_PRIMARY") or "gemini").strip().lower()
# Ordered provider chain, e.g. LLM_CHAIN="xkiro,gemini". Empty means derive a
# two-entry chain from LLM_PRIMARY so existing deployments keep their behavior.
LLM_CHAIN = (os.environ.get("LLM_CHAIN") or "").strip()
XKIRO_BASE_URL = os.environ.get("XKIRO_BASE_URL", "").strip() or None
XKIRO_API_KEY = os.environ.get("XKIRO_API_KEY", "").strip() or None
XKIRO_MODEL = os.environ.get("XKIRO_MODEL", "").strip() or "qwen3.8-max"
XKIRO_TIMEOUT_SECONDS = int(os.environ.get("XKIRO_TIMEOUT_SECONDS", "12"))

CB_FAILURE_THRESHOLD = 3
CB_COOLDOWN_SECONDS = 600

# Sentinel returned when the per-user daily AI budget is exhausted. Callers
# turn it into a normal friendly response, never an HTTP error.
DAILY_LIMIT = object()

_lock = threading.Lock()
_metrics = {
    "primary_successes": 0,
    "fallback_successes": 0,
    "reviewed_fallbacks": 0,
    "primary_errors": 0,
    "fallback_errors": 0,
    "provider_errors": {},
}

_xkiro_provider = None
_xkiro_init_attempted = False

# Per-provider circuit breakers and the provider objects seen at call time
# (used only for aggregate token counters; never logged with content).
_breakers = {}
_providers = {}
# user_id -> [utc day, generation count]
_daily_usage = {}


def _env_int(name, default):
    try:
        return int(os.environ.get(name, "") or default)
    except (TypeError, ValueError):
        return default


def _daily_limit():
    # High default: normal learners never reach it; it is a safety ceiling,
    # not a paywall. 0 or negative disables the check entirely.
    return _env_int("AI_DAILY_LIMIT_PER_USER", 50)


def _utc_day():
    return datetime.now(timezone.utc).date().isoformat()


def daily_limit_exceeded(user_id):
    limit = _daily_limit()
    if limit <= 0 or user_id is None:
        return False
    day = _utc_day()
    with _lock:
        entry = _daily_usage.get(user_id)
        return entry is not None and entry[0] == day and entry[1] >= limit


def _record_daily_use(user_id):
    if user_id is None:
        return
    day = _utc_day()
    with _lock:
        entry = _daily_usage.get(user_id)
        if entry is None or entry[0] != day:
            _daily_usage[user_id] = [day, 1]
        else:
            entry[1] += 1
        if len(_daily_usage) > 20000:
            today = day
            for key in [k for k, v in _daily_usage.items() if v[0] != today]:
                del _daily_usage[key]


class _ProviderBreaker:
    """One circuit breaker per chain provider: 3 failures open it for 600 s."""

    __slots__ = ("failures", "opened_at")

    def __init__(self):
        self.failures = 0
        self.opened_at = 0.0

    def is_open(self):
        return bool(self.opened_at) and time.monotonic() - self.opened_at < CB_COOLDOWN_SECONDS

    def success(self):
        self.failures = 0
        self.opened_at = 0.0

    def failure(self):
        self.failures += 1
        if self.failures >= CB_FAILURE_THRESHOLD:
            self.opened_at = time.monotonic()


def _breaker(name):
    return _breakers.setdefault(name, _ProviderBreaker())


def _chain_names():
    names = [n.strip().lower() for n in LLM_CHAIN.split(",") if n.strip()]
    if not names:
        primary = LLM_PRIMARY if LLM_PRIMARY in ("xkiro", "gemini") else "gemini"
        names = [primary, "xkiro" if primary == "gemini" else "gemini"]
    seen = []
    for name in names:
        if name not in seen:
            seen.append(name)
    return seen


def _provider_for(name, fallback_provider):
    """Resolve a chain entry to a provider object.

    'gemini' is the hosted reviewed provider passed in by the caller (it may
    be the Gemini, OpenAI or another reviewed adapter). 'xkiro' is the
    OpenAI-compatible secondary built from XKIRO_* env vars. Adding a third
    provider later means one factory branch here plus its env config.
    """
    if name == "xkiro":
        return _get_xkiro_provider()
    if name == "gemini":
        return fallback_provider
    return None


def get_metrics():
    with _lock:
        metrics = dict(_metrics)
        metrics["provider_errors"] = dict(_metrics["provider_errors"])
        providers = dict(_providers)
    usage = {}
    for name, provider in providers.items():
        totals = getattr(provider, "token_usage", None)
        if isinstance(totals, dict):
            usage[name] = {k: totals.get(k, 0) for k in
                           ("calls", "prompt_tokens", "completion_tokens")}
    metrics["token_usage"] = usage
    return metrics


def reset_state():
    global _xkiro_provider, _xkiro_init_attempted
    with _lock:
        for key in _metrics:
            if key == "provider_errors":
                _metrics[key] = {}
            else:
                _metrics[key] = 0
        _breakers.clear()
        _providers.clear()
        _daily_usage.clear()
        _xkiro_provider = None
        _xkiro_init_attempted = False


def _log_provider(provider_name, model):
    logger.info("ai_router provider=%s model=%s", provider_name, model)


def _get_xkiro_provider():
    global _xkiro_provider, _xkiro_init_attempted
    if _xkiro_provider is not None:
        return _xkiro_provider
    if _xkiro_init_attempted:
        return None
    _xkiro_init_attempted = True
    if not XKIRO_BASE_URL or not XKIRO_API_KEY:
        return None
    try:
        from services.gemini_explanations import GeminiExplanationProvider
        provider = GeminiExplanationProvider(XKIRO_API_KEY, usage="authorized_hosted_application")
        provider.provider_name = "xkiro"
        provider.explanation_model = XKIRO_MODEL
        provider.fallback_models = (XKIRO_MODEL,)
        provider.open_fallback_models = ()
        provider.model_overrides = {}
        provider.busy_retry_delay = 1.5
        # XKIRO_BASE_URL may be given as the API root; the provider posts to
        # explanation_url verbatim, so normalize to the chat endpoint.
        base_url = XKIRO_BASE_URL.rstrip("/")
        if not base_url.endswith("/chat/completions"):
            base_url += "/chat/completions"
        provider.explanation_url = base_url
        provider.read_timeout_seconds = XKIRO_TIMEOUT_SECONDS
        provider.request_options = dict(
            reasoning_effort="none",
            max_tokens=2000,
            stream=False,
            response_format={"type": "json_object"},
        )
        # TODO(owner decision): minimum_age=1 and owner_accepted_mixed_audience
        # mark this provider as usable for the mixed-age audience. Confirm the
        # xKiro terms allow under-18 learners before enabling in production.
        provider.minimum_age = 1
        provider.owner_accepted_mixed_audience = True
        _xkiro_provider = provider
        return provider
    except Exception:
        logger.debug("xkiro provider init failed")
        return None


def _call_provider(provider, context, method_name="explain"):
    """Call a provider's validated entry point; never leak prompt or key.

    Only the exception class and an upstream HTTP status are logged. The
    prompt, evidence, learner data and the API key never reach the log.
    """
    if provider is None:
        return None
    try:
        method = getattr(provider, method_name, None)
        if method is None:
            return None
        result = method(context)
        _log_provider(getattr(provider, "provider_name", "unknown"),
                      getattr(provider, "explanation_model", "unknown"))
        return result
    except Exception as exc:
        status = getattr(exc, "status_code", None)
        if status is None:
            response = getattr(exc, "response", None)
            status = getattr(response, "status_code", None)
        logger.warning("ai_router_provider_failure provider=%s stage=%s status=%s key#%s",
                       getattr(provider, "provider_name", "unknown"),
                       type(exc).__name__, status if status is not None else "-",
                       getattr(exc, "key_index", "-"))
        return None


def _register_provider(provider, chain_name):
    if provider is None:
        return
    name = getattr(provider, "provider_name", None) or chain_name
    with _lock:
        _providers[name] = provider


def _route(context, method_name, fallback_provider, user_id=None):
    if daily_limit_exceeded(user_id):
        return DAILY_LIMIT
    names = _chain_names()
    # If every breaker is open the chain is tried anyway, in order: a stale
    # breaker must never turn a recoverable provider into a hard outage.
    all_open = all(_breaker(name).is_open() for name in names)
    for index, name in enumerate(names):
        breaker = _breaker(name)
        if breaker.is_open() and not all_open:
            continue
        provider = _provider_for(name, fallback_provider)
        _register_provider(provider, name)
        result = _call_provider(provider, context, method_name)
        if result is not None:
            breaker.success()
            with _lock:
                key = "primary_successes" if index == 0 else "fallback_successes"
                _metrics[key] += 1
            _record_daily_use(user_id)
            return result
        breaker.failure()
        with _lock:
            if index == 0:
                _metrics["primary_errors"] += 1
            else:
                _metrics["fallback_errors"] += 1
            errors = _metrics["provider_errors"]
            errors[name] = errors.get(name, 0) + 1
    with _lock:
        _metrics["reviewed_fallbacks"] += 1
    return None


def route_explain(context, fallback_provider=None, user_id=None):
    return _route(context, "explain", fallback_provider, user_id=user_id)


def route_chat(context, fallback_provider=None, user_id=None):
    return _route(context, "chat", fallback_provider, user_id=user_id)
