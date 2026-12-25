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
    global _cb_failures, _cb_opened_at
    with _lock:
        _cb_failures = 0
        _cb_opened_at = 0.0
        for k in _metrics:
            _metrics[k] = 0


def _log_provider(provider_name, model):
    logger.info("ai_router provider=%s model=%s", provider_name, model)


def _call_xkiro(context):
    if not XKIRO_BASE_URL or not XKIRO_API_KEY:
        return None
    from services.gemini_explanations import GeminiExplanationProvider
    try:
        provider = GeminiExplanationProvider.__new__(GeminiExplanationProvider)
        provider.provider_name = "xkiro"
        provider.explanation_model = XKIRO_MODEL
        provider.fallback_models = (XKIRO_MODEL,)
        provider.open_fallback_models = ()
        provider.model_overrides = {}
        provider.busy_retry_delay = 1.5
        provider.explanation_url = XKIRO_BASE_URL
        provider.capabilities = frozenset({"reviewed-text-v2"})
        provider.read_timeout_seconds = XKIRO_TIMEOUT_SECONDS
        provider.request_options = dict(
            reasoning_effort="none",
            max_tokens=2000,
            stream=False,
            response_format={"type": "json_object"},
        )
        provider.system_suffix = GeminiExplanationProvider.system_suffix
        provider._api_key = XKIRO_API_KEY
        provider._usage = "internal_evaluation"
        provider.minimum_age = 1
        provider.owner_accepted_mixed_audience = True
        provider._lock = threading.Lock()
        provider._slots = threading.BoundedSemaphore(2)
        provider._failures = 0
        provider._circuit_until = 0.0
        provider._half_open = False
        provider._clock = time.monotonic
        result = provider.explain(context)
        _log_provider("xkiro", XKIRO_MODEL)
        return result
    except Exception as exc:
        logger.debug("xkiro call failed: %s", type(exc).__name__)
        return None


def _call_gemini(context):
    from services.gemini_explanations import GeminiExplanationProvider, from_reviewed_config
    secret_path = os.environ.get("GEMINI_HOSTED_CONFIG", "")
    if secret_path and os.path.isfile(secret_path):
        import json
        try:
            data = json.loads(open(secret_path, encoding="utf-8-sig").read())
            provider = from_reviewed_config(data)
            result = provider.explain(context)
            _log_provider("gemini", provider.explanation_model)
            return result
        except Exception as exc:
            logger.debug("gemini config call failed: %s", type(exc).__name__)
            return None
    api_key = os.environ.get("GEMINI_API_KEY", "").strip() or None
    if not api_key:
        return None
    try:
        provider = GeminiExplanationProvider(api_key, usage="internal_evaluation")
        provider.minimum_age = 1
        provider.owner_accepted_mixed_audience = True
        result = provider.explain(context)
        _log_provider("gemini", provider.explanation_model)
        return result
    except Exception as exc:
        logger.debug("gemini call failed: %s", type(exc).__name__)
        return None


def route_explanation(context):
    primary = LLM_PRIMARY if LLM_PRIMARY in ("xkiro", "gemini") else "gemini"

    if primary == "xkiro" and not _cb_is_open():
        result = _call_xkiro(context)
        if result is not None:
            _record_success()
            with _lock:
                _metrics["primary_successes"] += 1
            return result
        _record_failure()
        with _lock:
            _metrics["primary_errors"] += 1

    if primary == "xkiro":
        result = _call_gemini(context)
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result
    elif primary == "gemini":
        result = _call_gemini(context)
        if result is not None:
            _record_success()
            with _lock:
                _metrics["primary_successes"] += 1
            return result
        _record_failure()
        with _lock:
            _metrics["primary_errors"] += 1
        result = _call_xkiro(context)
        if result is not None:
            with _lock:
                _metrics["fallback_successes"] += 1
            return result

    with _lock:
        _metrics["reviewed_fallbacks"] += 1
    return None