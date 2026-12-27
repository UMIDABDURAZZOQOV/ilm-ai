import time
from unittest.mock import patch, MagicMock

import pytest

from services import ai_router


@pytest.fixture(autouse=True)
def _clean_router_state(monkeypatch):
    ai_router.reset_state()
    monkeypatch.setattr(ai_router, "LLM_CHAIN", "")
    monkeypatch.setattr(ai_router, "LLM_PRIMARY", "gemini")
    yield
    ai_router.reset_state()


class TestProviderBreakers:
    def test_each_provider_has_own_breaker(self):
        x = ai_router._breaker("xkiro")
        g = ai_router._breaker("gemini")
        assert x is not g
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            x.failure()
        assert x.is_open() is True
        assert g.is_open() is False

    def test_opens_after_threshold(self):
        breaker = ai_router._breaker("gemini")
        assert breaker.is_open() is False
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            breaker.failure()
        assert breaker.is_open() is True

    def test_resets_on_success(self):
        breaker = ai_router._breaker("gemini")
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            breaker.failure()
        assert breaker.is_open() is True
        breaker.success()
        assert breaker.is_open() is False
        assert breaker.failures == 0

    def test_cooldown_expiry(self):
        breaker = ai_router._breaker("gemini")
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            breaker.failure()
        assert breaker.is_open() is True
        breaker.opened_at = time.monotonic() - ai_router.CB_COOLDOWN_SECONDS - 1
        assert breaker.is_open() is False


class TestMetrics:
    def test_get_metrics_returns_copy(self):
        m = ai_router.get_metrics()
        for key in ("primary_successes", "fallback_successes",
                    "reviewed_fallbacks", "primary_errors"):
            assert key in m
        m["primary_successes"] = 999
        assert ai_router.get_metrics()["primary_successes"] != 999

    def test_token_usage_aggregated_per_provider(self):
        fb = MagicMock()
        fb.provider_name = "gemini"
        fb.token_usage = {"calls": 3, "prompt_tokens": 120, "completion_tokens": 45}
        fb.explain.return_value = {"text": "gemini izoh"}
        ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
        usage = ai_router.get_metrics()["token_usage"]
        assert usage["gemini"]["prompt_tokens"] == 120
        assert usage["gemini"]["completion_tokens"] == 45
        assert usage["gemini"]["calls"] == 3


class TestChainOrder:
    def test_default_chain_follows_llm_primary(self):
        assert ai_router._chain_names() == ["gemini", "xkiro"]

    def test_llm_primary_xkiro_orders_xkiro_first(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "xkiro")
        assert ai_router._chain_names() == ["xkiro", "gemini"]

    def test_explicit_chain_wins_over_primary(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro,gemini")
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "gemini")
        assert ai_router._chain_names() == ["xkiro", "gemini"]

    def test_chain_dedupes_and_keeps_unknown_entries(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro, xkiro, openrouter,gemini")
        assert ai_router._chain_names() == ["xkiro", "openrouter", "gemini"]


class TestDailyLimit:
    def test_under_limit_calls_provider(self, monkeypatch):
        monkeypatch.setenv("AI_DAILY_LIMIT_PER_USER", "2")
        fb = MagicMock()
        fb.explain.return_value = {"text": "ok"}
        ctx = {"subject": "kimyo"}
        assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=7) is not None
        assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=7) is not None
        assert fb.explain.call_count == 2

    def test_over_limit_returns_sentinel_without_calling_provider(self, monkeypatch):
        monkeypatch.setenv("AI_DAILY_LIMIT_PER_USER", "2")
        fb = MagicMock()
        fb.explain.return_value = {"text": "ok"}
        ctx = {"subject": "kimyo"}
        ai_router.route_explain(ctx, fallback_provider=fb, user_id=7)
        ai_router.route_explain(ctx, fallback_provider=fb, user_id=7)
        third = ai_router.route_explain(ctx, fallback_provider=fb, user_id=7)
        assert third is ai_router.DAILY_LIMIT
        assert fb.explain.call_count == 2

    def test_limit_is_per_user(self, monkeypatch):
        monkeypatch.setenv("AI_DAILY_LIMIT_PER_USER", "1")
        fb = MagicMock()
        fb.explain.return_value = {"text": "ok"}
        ctx = {"subject": "kimyo"}
        assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=1) is not None
        assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=2) is not None
        assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=1) is ai_router.DAILY_LIMIT

    def test_zero_disables_limit(self, monkeypatch):
        monkeypatch.setenv("AI_DAILY_LIMIT_PER_USER", "0")
        fb = MagicMock()
        fb.explain.return_value = {"text": "ok"}
        ctx = {"subject": "kimyo"}
        for _ in range(5):
            assert ai_router.route_explain(ctx, fallback_provider=fb, user_id=9) is not None
        assert fb.explain.call_count == 5

    def test_chat_route_also_limited(self, monkeypatch):
        monkeypatch.setenv("AI_DAILY_LIMIT_PER_USER", "1")
        fb = MagicMock()
        fb.chat.return_value = {"status": "answered", "paragraphs": []}
        ctx = {"subject": "kimyo"}
        assert ai_router.route_chat(ctx, fallback_provider=fb, user_id=3) is not None
        assert ai_router.route_chat(ctx, fallback_provider=fb, user_id=3) is ai_router.DAILY_LIMIT


class TestRouteExplain:
    def test_gemini_primary_succeeds(self):
        mock_result = {"text": "gemini izoh"}
        fb = MagicMock()
        fb.explain.return_value = mock_result
        result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
        assert result == mock_result
        fb.explain.assert_called_once()
        assert ai_router.get_metrics()["primary_successes"] == 1

    def test_gemini_primary_fails_xkiro_fallback(self):
        mock_result = {"text": "xkiro izoh"}
        fb = MagicMock()
        fb.explain.return_value = None
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = mock_result
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
        assert result == mock_result
        assert ai_router.get_metrics()["fallback_successes"] == 1

    def test_xkiro_primary_succeeds(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "xkiro")
        mock_result = {"text": "xkiro izoh"}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = mock_result
        fb = MagicMock()
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result == mock_result
        xk.explain.assert_called_once()
        fb.explain.assert_not_called()
        assert ai_router.get_metrics()["primary_successes"] == 1

    def test_xkiro_fails_gemini_fallback(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "xkiro")
        mock_result = {"text": "gemini izoh"}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = mock_result
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result == mock_result
        fb.explain.assert_called_once()
        assert ai_router.get_metrics()["fallback_successes"] == 1
        assert ai_router.get_metrics()["primary_errors"] == 1

    def test_both_fail_returns_none(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "xkiro")
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = None
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result is None
        assert ai_router.get_metrics()["reviewed_fallbacks"] == 1

    def test_open_breaker_skips_provider(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro,gemini")
        mock_result = {"text": "gemini"}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        fb = MagicMock()
        fb.explain.return_value = mock_result
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._breaker("xkiro").failure()
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result == mock_result
        xk.explain.assert_not_called()

    def test_gemini_breaker_does_not_block_xkiro(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "gemini,xkiro")
        mock_result = {"text": "xkiro izoh"}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = mock_result
        fb = MagicMock()
        fb.explain.return_value = None
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._breaker("gemini").failure()
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result == mock_result
        fb.explain.assert_not_called()
        assert ai_router.get_metrics()["fallback_successes"] == 1

    def test_all_breakers_open_still_tries_chain_in_order(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro,gemini")
        mock_result = {"text": "gemini"}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = mock_result
        for name in ("xkiro", "gemini"):
            for _ in range(ai_router.CB_FAILURE_THRESHOLD):
                ai_router._breaker(name).failure()
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result == mock_result
        xk.explain.assert_called_once()
        fb.explain.assert_called_once()

    def test_all_breakers_open_returns_none_when_all_fail(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro,gemini")
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.explain.return_value = None
        fb = MagicMock()
        fb.explain.return_value = None
        for name in ("xkiro", "gemini"):
            for _ in range(ai_router.CB_FAILURE_THRESHOLD):
                ai_router._breaker(name).failure()
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
            result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=fb)
        assert result is None
        # All breakers open still probes the chain in order (see the sibling
        # test); only genuinely failing providers yield the reviewed fallback.
        xk.explain.assert_called_once()
        fb.explain.assert_called_once()
        assert ai_router.get_metrics()["reviewed_fallbacks"] == 1

    def test_no_fallback_provider_returns_none(self):
        result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=None)
        assert result is None
        assert ai_router.get_metrics()["reviewed_fallbacks"] == 1


class TestRouteChat:
    def test_gemini_primary_chat(self):
        mock_result = {"status": "answered", "paragraphs": []}
        fb = MagicMock()
        fb.chat.return_value = mock_result
        result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=fb)
        assert result == mock_result
        fb.chat.assert_called_once()
        assert ai_router.get_metrics()["primary_successes"] == 1

    def test_xkiro_primary_chat_with_fallback(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "xkiro")
        mock_result = {"status": "answered", "paragraphs": []}
        xk = MagicMock()
        xk.provider_name = "xkiro"
        xk.chat.return_value = None
        fb = MagicMock()
        fb.chat.return_value = mock_result
        with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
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


class TestXkiroProviderConfig:
    def _build(self, monkeypatch):
        monkeypatch.setattr(ai_router, "XKIRO_BASE_URL", "https://xkiro.example/v1")
        monkeypatch.setattr(ai_router, "XKIRO_API_KEY", "synthetic-test-key")
        return ai_router._get_xkiro_provider()

    def test_usage_is_authorized_hosted_application(self, monkeypatch):
        provider = self._build(monkeypatch)
        assert provider is not None
        assert provider.usage == "authorized_hosted_application"

    def test_base_url_gets_chat_completions_suffix(self, monkeypatch):
        monkeypatch.setattr(ai_router, "XKIRO_BASE_URL", "https://api.xkiro.com/v1/")
        monkeypatch.setattr(ai_router, "XKIRO_API_KEY", "synthetic-test-key")
        provider = ai_router._get_xkiro_provider()
        assert provider.explanation_url == "https://api.xkiro.com/v1/chat/completions"

    def test_full_endpoint_url_is_kept(self, monkeypatch):
        url = "https://api.xkiro.com/v1/chat/completions"
        monkeypatch.setattr(ai_router, "XKIRO_BASE_URL", url)
        monkeypatch.setattr(ai_router, "XKIRO_API_KEY", "synthetic-test-key")
        provider = ai_router._get_xkiro_provider()
        assert provider.explanation_url == url

    def test_trial_gate_is_not_consulted(self, monkeypatch):
        provider = self._build(monkeypatch)
        assert provider is not None
        from services.study_help_provider import SelectorUnavailable
        with patch("services.nvidia_study_help.trial_allowed",
                   side_effect=AssertionError("trial gate must not run")):
            # An empty context fails payload validation before any network
            # call; reaching SelectorUnavailable proves the internal_evaluation
            # trial_allowed() branch was skipped for this usage value.
            with pytest.raises(SelectorUnavailable):
                provider.explain({})
