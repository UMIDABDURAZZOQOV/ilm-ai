import logging
import os
import threading
import time

logger = logging.getLogger(__name__)

LLM_PRIMARY = (os.environ.get("LLM_PRIMARY") or "gemini").strip().lower()
XKIRO_BASE_URL = os.environ.get("XKIRO_BASE_URL", "").strip() or None
XKIRO_API_KEY = os.environ.get("XKIRO_API_KEY", "").strip() or None
XKIRO_MODEL = os.environ.get("XKIRO_MODEL", "").strip() or "qwen3.8-max"
XKIRO_TIMEOUT_SECONDS = int(os.environ.get("XKIRO_TIMEOUT_SECONDS", "12"))

CB_FAILURE_THRESHOLD = 3
CB_COOLDOWN_SECONDS = 600

_lock = threading.Lock()
_cb_failures = 0
_cb_opened_at = 0.0
_metrics = {
    "primary_successes": 0,
    "fallback_successes": 0,
    "reviewed_fallbacks": 0,
    "primary_errors": 0,
}

_xkiro_provider = None
_xkiro_init_attempted = False


def _cb_is_open():
    with _lock:
        if _cb_opened_at == 0.0:
            return False
        if time.monotonic() - _cb_opened_at >= CB_COOLDOWN_SECONDS:
            return False
        return True


def _record_success():
    global _cb_failures, _cb_opened_at
    with _lock:
        _cb_failures = 0
        _cb_opened_at = 0.0


def _record_failure():
    global _cb_failures, _cb_opened_at
    with _lock:
        _cb_failures += 1
        if _cb_failures >= CB_FAILURE_THRESHOLD:
            _cb_opened_at = time.monotonic()


def get_metrics():
    with _lock:
        return dict(_metrics)


def reset_state():
    global _cb_failures, _cb_opened_at, _xkiro_provider, _xkiro_init_attempted
    with _lock:
        _cb_failures = 0
        _cb_opened_at = 0.0
        for k in _metrics:
            _metrics[k] = 0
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
        provider = GeminiExplanationProvider(XKIRO_API_KEY, usage="internal_evaluation")
        provider.provider_name = "xkiro"
        provider.explanation_model = XKIRO_MODEL
        provider.fallback_models = (XKIRO_MODEL,)
        provider.open_fallback_models = ()
        provider.model_overrides = {}
        provider.busy_retry_delay = 1.5
        provider.explanation_url = XKIRO_BASE_URL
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
        logger.warning("ai_router_provider_failure provider=%s stage=%s status=%s",
                       getattr(provider, "provider_name", "unknown"),
                       type(exc).__name__, status if status is not None else "-")
        return None


def route_explain(context, fallback_provider=None):
    primary = LLM_PRIMARY if LLM_PRIMARY in ("xkiro", "gemini") else "gemini"

    if primary == "xkiro":
        if not _cb_is_open():
            xkiro = _get_xkiro_provider()
            result = _call_provider(xkiro, context, "explain")
            if result is not None:
                _record_success()
                with _lock:
                    _metrics["primary_successes"] += 1
                return result
            _record_failure()
            with _lock:
                _metrics["primary_errors"] += 1
        result = _call_provider(fallback_provider, context, "explain")
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result
    else:
        result = _call_provider(fallback_provider, context, "explain")
        if result is not None:
            _record_success()
            with _lock:
                _metrics["primary_successes"] += 1
            return result
        _record_failure()
        with _lock:
            _metrics["primary_errors"] += 1
        xkiro = _get_xkiro_provider()
        result = _call_provider(xkiro, context, "explain")
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result

    with _lock:
        _metrics["reviewed_fallbacks"] += 1
    return None


def route_chat(context, fallback_provider=None):
    primary = LLM_PRIMARY if LLM_PRIMARY in ("xkiro", "gemini") else "gemini"

    if primary == "xkiro":
        if not _cb_is_open():
            xkiro = _get_xkiro_provider()
            result = _call_provider(xkiro, context, "chat")
            if result is not None:
                _record_success()
                with _lock:
                    _metrics["primary_successes"] += 1
                return result
            _record_failure()
            with _lock:
                _metrics["primary_errors"] += 1
        result = _call_provider(fallback_provider, context, "chat")
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result
    else:
        result = _call_provider(fallback_provider, context, "chat")
        if result is not None:
            _record_success()
            with _lock:
                _metrics["primary_successes"] += 1
            return result
        _record_failure()
        with _lock:
            _metrics["primary_errors"] += 1
        xkiro = _get_xkiro_provider()
        result = _call_provider(xkiro, context, "chat")
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result

    with _lock:
        _metrics["reviewed_fallbacks"] += 1
    return None
