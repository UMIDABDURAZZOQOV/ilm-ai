"""Fallback must fire when the primary provider raises, not only returns None.

Regression cover for the production symptom where a validator-rejected
xKiro answer surfaced as 'unavailable' instead of trying the hosted
Gemini fallback. Synthetic providers only; no network.
"""
from unittest.mock import MagicMock, patch

import pytest

from services import ai_router
from services.study_help_provider import SelectorUnavailable


@pytest.fixture(autouse=True)
def _clean(monkeypatch):
    ai_router.reset_state()
    monkeypatch.setattr(ai_router, "LLM_CHAIN", "xkiro,gemini")
    yield
    ai_router.reset_state()


def _rejected_xkiro():
    provider = MagicMock()
    provider.provider_name = "xkiro"
    provider.chat.side_effect = SelectorUnavailable("grounding rejected")
    provider.explain.side_effect = SelectorUnavailable("grounding rejected")
    return provider


def _answered_gemini():
    provider = MagicMock()
    provider.provider_name = "gemini"
    provider.chat.return_value = {"status": "answered", "paragraphs": []}
    provider.explain.return_value = {"provider": "gemini", "paragraphs": []}
    return provider


def test_chat_falls_back_when_primary_raises():
    xk, fb = _rejected_xkiro(), _answered_gemini()
    with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
        result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=fb)
    assert result == {"status": "answered", "paragraphs": []}
    fb.chat.assert_called_once()
    assert ai_router.get_metrics()["fallback_successes"] == 1


def test_explain_falls_back_when_primary_raises():
    xk, fb = _rejected_xkiro(), _answered_gemini()
    with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
        result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=fb)
    assert result == {"provider": "gemini", "paragraphs": []}
    fb.explain.assert_called_once()
    assert ai_router.get_metrics()["fallback_successes"] == 1


def test_both_raising_returns_none_for_reviewed_fallback():
    xk, fb = _rejected_xkiro(), _rejected_xkiro()
    fb.provider_name = "gemini"
    with patch.object(ai_router, "_get_xkiro_provider", return_value=xk):
        assert ai_router.route_chat({"subject": "kimyo"}, fallback_provider=fb) is None
    assert ai_router.get_metrics()["reviewed_fallbacks"] == 1
