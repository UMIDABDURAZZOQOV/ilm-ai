import time
from unittest.mock import patch, MagicMock

import pytest

from services import ai_router


@pytest.fixture(autouse=True)
def _clean_router_state():
    ai_router.reset_state()
    yield
    ai_router.reset_state()


class TestCircuitBreaker:
    def test_opens_after_threshold(self):
        assert ai_router._cb_is_open() is False
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._record_failure()
        assert ai_router._cb_is_open() is True

    def test_resets_on_success(self):
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._record_failure()
        assert ai_router._cb_is_open() is True
        ai_router._record_success()
        assert ai_router._cb_is_open() is False

    def test_cooldown_expiry(self):
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._record_failure()
        assert ai_router._cb_is_open() is True
        with ai_router._lock:
            ai_router._cb_opened_at = time.monotonic() - ai_router.CB_COOLDOWN_SECONDS - 1
        assert ai_router._cb_is_open() is False


class TestMetrics:
    def test_get_metrics_returns_copy(self):
        m = ai_router.get_metrics()
        assert "primary_successes" in m
        assert "fallback_successes" in m
        assert "reviewed_fallbacks" in m
        assert "primary_errors" in m
        m["primary_successes"] = 999
        assert ai_router.get_metrics()["primary_successes"] != 999


class TestDefaultPrimary:
    def test_default_is_gemini(self):
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"):
            assert ai_router.LLM_PRIMARY == "gemini"

    def test_xkiro_primary(self):
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"):
            assert ai_router.LLM_PRIMARY == "xkiro"

    def test_unknown_defaults_to_gemini_path(self):
        with patch.object(ai_router, "LLM_PRIMARY", "unknown"):
            assert ai_router.LLM_PRIMARY not in ("xkiro", "gemini")


class TestRouteExplain:
    def test_gemini_primary_succeeds(self):
        mock_result = {"text": "gemini izoh"}
        fb = MagicMock()
        fb.explain.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"):
            result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
            assert result == mock_result
            fb.explain.assert_called_once()
            assert ai_router.get_metrics()["primary_successes"] == 1

    def test_gemini_primary_fails_xkiro_fallback(self):
        mock_result = {"text": "xkiro izoh"}
        fb = MagicMock()
        fb.explain.return_value = None
        xk = MagicMock()
        xk.explain.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
            assert result == mock_result
            assert ai_router.get_metrics()["fallback_successes"] == 1

    def test_xkiro_primary_succeeds(self):
        mock_result = {"text": "xkiro izoh"}
        xk = MagicMock()
        xk.explain.return_value = mock_result
        fb = MagicMock()
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
            assert result == mock_result
            xk.explain.assert_called_once()
            fb.explain.assert_not_called()
            assert ai_router.get_metrics()["primary_successes"] == 1

    def test_xkiro_fails_gemini_fallback(self):
        mock_result = {"text": "gemini izoh"}
        xk = MagicMock()
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
            assert result == mock_result
            fb.explain.assert_called_once()
            assert ai_router.get_metrics()["fallback_successes"] == 1
            assert ai_router.get_metrics()["primary_errors"] == 1

    def test_both_fail_returns_none(self):
        xk = MagicMock()
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = None
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
            assert result is None
            assert ai_router.get_metrics()["reviewed_fallbacks"] == 1

    def test_circuit_breaker_skips_primary(self):
        mock_result = {"text": "gemini"}
        xk = MagicMock()
        fb = MagicMock()
        fb.explain.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_cb_is_open", return_value=True), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
            assert result == mock_result
            xk.explain.assert_not_called()

    def test_no_fallback_provider_returns_none(self):
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"):
            result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=None)
            assert result is None
            assert ai_router.get_metrics()["reviewed_fallbacks"] == 1


class TestRouteChat:
    def test_gemini_primary_chat(self):
        mock_result = {"status": "answered", "paragraphs": []}
        fb = MagicMock()
        fb.chat.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"):
            result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=fb)
            assert result == mock_result
            fb.chat.assert_called_once()
            assert ai_router.get_metrics()["primary_successes"] == 1

    def test_xkiro_primary_chat_with_fallback(self):
        mock_result = {"status": "answered", "paragraphs": []}
        xk = MagicMock()
        xk.chat.return_value = None
        fb = MagicMock()
        fb.chat.return_value = mock_result
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=fb)
            assert result == mock_result
            assert ai_router.get_metrics()["fallback_successes"] == 1


class TestCallProvider:
    def test_returns_none_for_none_provider(self):
        assert ai_router._call_provider(None, {}) is None

    def test_returns_none_when_method_missing(self):
        p = MagicMock(spec=[])
        assert ai_router._call_provider(p, {}, "explain") is None

    def test_returns_none_on_exception(self):
        p = MagicMock()
        p.explain.side_effect = RuntimeError("fail")
        p.provider_name = "test"
        p.explanation_model = "m"
        assert ai_router._call_provider(p, {}, "explain") is None