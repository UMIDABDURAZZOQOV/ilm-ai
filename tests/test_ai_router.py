import logging
import time
from unittest.mock import MagicMock

import pytest

from services import ai_router


@pytest.fixture(autouse=True)
def _clean_router_state(monkeypatch):
    ai_router.reset_state()
    monkeypatch.setattr(ai_router, "LLM_CHAIN", "")
    monkeypatch.setattr(ai_router, "LLM_PRIMARY", "gemini")
    yield
    ai_router.reset_state()


def _chain(monkeypatch, *providers):
    """Register synthetic providers under generic chain names."""
    names = [f"p{i}" for i in range(len(providers))]
    monkeypatch.setattr(ai_router, "LLM_CHAIN", ",".join(names))
    monkeypatch.setattr(ai_router, "_KNOWN_PROVIDERS", frozenset(names))
    table = dict(zip(names, providers))
    monkeypatch.setattr(ai_router, "_provider_for",
                        lambda name, fallback: table.get(name))
    return names


class TestProviderBreakers:
    def test_each_provider_has_own_breaker(self):
        x = ai_router._breaker("secondary")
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
    def test_default_chain_is_gemini_only(self):
        assert ai_router._chain_names() == ["gemini"]

    def test_unknown_primary_falls_back_to_gemini_with_warning(self, monkeypatch, caplog):
        monkeypatch.setattr(ai_router, "LLM_PRIMARY", "retired-provider")
        with caplog.at_level(logging.WARNING):
            assert ai_router._chain_names() == ["gemini"]
        assert "ai_router_unknown_provider" in caplog.text

    def test_explicit_chain_dedupes_known_entries(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "gemini,gemini")
        assert ai_router._chain_names() == ["gemini"]

    def test_unknown_chain_entries_skipped_with_warning(self, monkeypatch, caplog):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "retired,gemini,also-retired")
        with caplog.at_level(logging.WARNING):
            assert ai_router._chain_names() == ["gemini"]
        assert caplog.text.count("ai_router_unknown_provider") == 2

    def test_all_unknown_chain_still_returns_gemini(self, monkeypatch):
        monkeypatch.setattr(ai_router, "LLM_CHAIN", "retired")
        assert ai_router._chain_names() == ["gemini"]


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

    def test_primary_fails_secondary_fallback(self, monkeypatch):
        mock_result = {"text": "secondary izoh"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = mock_result
        _chain(monkeypatch, p0, p1)
        result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=None)
        assert result == mock_result
        assert ai_router.get_metrics()["fallback_successes"] == 1

    def test_secondary_primary_succeeds(self, monkeypatch):
        mock_result = {"text": "primary izoh"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = mock_result
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = {"text": "never"}
        _chain(monkeypatch, p0, p1)
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result == mock_result
        p0.explain.assert_called_once()
        p1.explain.assert_not_called()
        assert ai_router.get_metrics()["primary_successes"] == 1

    def test_primary_fails_secondary_succeeds_metrics(self, monkeypatch):
        mock_result = {"text": "secondary izoh"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = mock_result
        _chain(monkeypatch, p0, p1)
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result == mock_result
        p1.explain.assert_called_once()
        assert ai_router.get_metrics()["fallback_successes"] == 1
        assert ai_router.get_metrics()["primary_errors"] == 1

    def test_both_fail_returns_none(self, monkeypatch):
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = None
        _chain(monkeypatch, p0, p1)
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result is None
        assert ai_router.get_metrics()["reviewed_fallbacks"] == 1

    def test_open_breaker_skips_provider(self, monkeypatch):
        mock_result = {"text": "secondary"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = {"text": "never"}
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = mock_result
        _chain(monkeypatch, p0, p1)
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._breaker("p0").failure()
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result == mock_result
        p0.explain.assert_not_called()

    def test_secondary_breaker_does_not_block_primary(self, monkeypatch):
        mock_result = {"text": "primary izoh"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = mock_result
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = None
        _chain(monkeypatch, p0, p1)
        for _ in range(ai_router.CB_FAILURE_THRESHOLD):
            ai_router._breaker("p1").failure()
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result == mock_result
        p1.explain.assert_not_called()
        assert ai_router.get_metrics()["primary_successes"] == 1

    def test_all_breakers_open_still_tries_chain_in_order(self, monkeypatch):
        mock_result = {"text": "secondary"}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = mock_result
        _chain(monkeypatch, p0, p1)
        for name in ("p0", "p1"):
            for _ in range(ai_router.CB_FAILURE_THRESHOLD):
                ai_router._breaker(name).failure()
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result == mock_result
        p0.explain.assert_called_once()
        p1.explain.assert_called_once()

    def test_all_breakers_open_returns_none_when_all_fail(self, monkeypatch):
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.explain.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.explain.return_value = None
        _chain(monkeypatch, p0, p1)
        for name in ("p0", "p1"):
            for _ in range(ai_router.CB_FAILURE_THRESHOLD):
                ai_router._breaker(name).failure()
        result = ai_router.route_explain({"subject": "fizika"}, fallback_provider=None)
        assert result is None
        # All breakers open still probes the chain in order (see the sibling
        # test); only genuinely failing providers yield the reviewed fallback.
        p0.explain.assert_called_once()
        p1.explain.assert_called_once()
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

    def test_secondary_fallback_chat(self, monkeypatch):
        mock_result = {"status": "answered", "paragraphs": []}
        p0 = MagicMock()
        p0.provider_name = "p0"
        p0.chat.return_value = None
        p1 = MagicMock()
        p1.provider_name = "p1"
        p1.chat.return_value = mock_result
        _chain(monkeypatch, p0, p1)
        result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=None)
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
