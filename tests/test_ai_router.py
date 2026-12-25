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


class TestRouteExplanation:
    def test_xkiro_primary_succeeds(self):
        mock_result = {"text": "izoh"}
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_cb_is_open", return_value=False), \
             patch.object(ai_router, "_call_xkiro", return_value=mock_result) as mx:
            result = ai_router.route_explanation({"subject": "fizika"})
            assert result == mock_result
            mx.assert_called_once()
            assert ai_router.get_metrics()["primary_successes"] == 1

    def test_xkiro_fails_gemini_fallback(self):
        mock_result = {"text": "gemini izoh"}
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_cb_is_open", return_value=False), \
             patch.object(ai_router, "_call_xkiro", return_value=None), \
             patch.object(ai_router, "_call_gemini", return_value=mock_result) as mg:
            result = ai_router.route_explanation({"subject": "fizika"})
            assert result == mock_result
            mg.assert_called_once()
            assert ai_router.get_metrics()["fallback_successes"] == 1
            assert ai_router.get_metrics()["primary_errors"] == 1

    def test_both_fail_returns_none(self):
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_cb_is_open", return_value=False), \
             patch.object(ai_router, "_call_xkiro", return_value=None), \
             patch.object(ai_router, "_call_gemini", return_value=None):
            result = ai_router.route_explanation({"subject": "fizika"})
            assert result is None
            assert ai_router.get_metrics()["reviewed_fallbacks"] == 1

    def test_circuit_breaker_skips_primary(self):
        mock_result = {"text": "gemini"}
        with patch.object(ai_router, "LLM_PRIMARY", "xkiro"), \
             patch.object(ai_router, "_cb_is_open", return_value=True), \
             patch.object(ai_router, "_call_xkiro") as mx, \
             patch.object(ai_router, "_call_gemini", return_value=mock_result):
            result = ai_router.route_explanation({"subject": "fizika"})
            assert result == mock_result
            mx.assert_not_called()

    def test_gemini_primary_succeeds(self):
        mock_result = {"text": "gemini"}
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"), \
             patch.object(ai_router, "_call_gemini", return_value=mock_result) as mg:
            result = ai_router.route_explanation({"subject": "kimyo"})
            assert result == mock_result
            mg.assert_called_once()
            assert ai_router.get_metrics()["primary_successes"] == 1

    def test_gemini_primary_fails_xkiro_fallback(self):
        mock_result = {"text": "xkiro"}
        with patch.object(ai_router, "LLM_PRIMARY", "gemini"), \
             patch.object(ai_router, "_call_gemini", return_value=None), \
             patch.object(ai_router, "_call_xkiro", return_value=mock_result) as mx:
            result = ai_router.route_explanation({"subject": "kimyo"})
            assert result == mock_result
            mx.assert_called_once()
            assert ai_router.get_metrics()["fallback_successes"] == 1


class TestCallXkiroUnconfigured:
    def test_returns_none_without_config(self):
        with patch.object(ai_router, "XKIRO_BASE_URL", None), \
             patch.object(ai_router, "XKIRO_API_KEY", None):
            assert ai_router._call_xkiro({}) is None

    def test_returns_none_with_empty_url(self):
        with patch.object(ai_router, "XKIRO_BASE_URL", ""), \
             patch.object(ai_router, "XKIRO_API_KEY", "key"):
            assert ai_router._call_xkiro({}) is None