"""Public AI key health: secret-free, cached, and honest when unconfigured."""
import requests

from services import study_help
from services.gemini_explanations import GeminiExplanationProvider


class Response:
    def __init__(self, status):
        self.status_code = status


def test_unconfigured_provider_reports_not_configured(monkeypatch):
    monkeypatch.setattr(study_help, '_provider', None)
    study_help._key_status.update(at=None, value=None)
    assert study_help.ai_key_status(now=0) == {'configured': False, 'provider': None, 'key_ok': None}


def test_gemini_key_is_checked_once_per_ttl_and_never_returned(monkeypatch):
    provider = GeminiExplanationProvider('AIza' + 'k' * 35)
    monkeypatch.setattr(study_help, '_provider', provider)
    study_help._key_status.update(at=None, value=None)
    calls = []

    def fake_get(url, params=None, timeout=None, headers=None):
        calls.append(headers['x-goog-api-key'])
        return Response(200 if len(calls) == 1 else 401)

    monkeypatch.setattr(requests, 'get', fake_get)
    first = study_help.ai_key_status(now=100)
    assert first == {'configured': True, 'provider': 'gemini', 'key_ok': True}
    assert 'AIza' not in str(first)
    assert study_help.ai_key_status(now=100 + 599) == first  # cached
    assert len(calls) == 1
    assert study_help.ai_key_status(now=100 + 601)['key_ok'] is False  # re-checked
    assert len(calls) == 2


def test_network_error_counts_as_key_not_ok(monkeypatch):
    monkeypatch.setattr(study_help, '_provider', GeminiExplanationProvider('AIza' + 'k' * 35))
    study_help._key_status.update(at=None, value=None)

    def boom(*args, **kwargs):
        raise requests.ConnectionError('down')

    monkeypatch.setattr(requests, 'get', boom)
    assert study_help.ai_key_status(now=0)['key_ok'] is False
