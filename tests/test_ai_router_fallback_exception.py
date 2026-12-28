"""Fallback must fire when the primary provider raises, not only returns None.

Regression cover for the production symptom where a validator-rejected
primary answer surfaced as 'unavailable' instead of trying the hosted
fallback. Synthetic providers only; no network.
"""
from unittest.mock import MagicMock

import pytest

from services import ai_router
from services.study_help_provider import SelectorUnavailable


@pytest.fixture(autouse=True)
def _clean():
    ai_router.reset_state()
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


def _rejected():
    provider = MagicMock()
    provider.provider_name = "primary"
    provider.chat.side_effect = SelectorUnavailable("grounding rejected")
    provider.explain.side_effect = SelectorUnavailable("grounding rejected")
    return provider


def _answered():
    provider = MagicMock()
    provider.provider_name = "secondary"
    provider.chat.return_value = {"status": "answered", "paragraphs": []}
    provider.explain.return_value = {"provider": "secondary", "paragraphs": []}
    return provider


def test_chat_falls_back_when_primary_raises(monkeypatch):
    _chain(monkeypatch, _rejected(), _answered())
    result = ai_router.route_chat({"subject": "kimyo"}, fallback_provider=None)
    assert result == {"status": "answered", "paragraphs": []}
    assert ai_router.get_metrics()["fallback_successes"] == 1


def test_explain_falls_back_when_primary_raises(monkeypatch):
    _chain(monkeypatch, _rejected(), _answered())
    result = ai_router.route_explain({"subject": "kimyo"}, fallback_provider=None)
    assert result == {"provider": "secondary", "paragraphs": []}
    assert ai_router.get_metrics()["fallback_successes"] == 1


def test_both_raising_returns_none_for_reviewed_fallback(monkeypatch):
    _chain(monkeypatch, _rejected(), _rejected())
    assert ai_router.route_chat({"subject": "kimyo"}, fallback_provider=None) is None
    assert ai_router.get_metrics()["reviewed_fallbacks"] == 1
