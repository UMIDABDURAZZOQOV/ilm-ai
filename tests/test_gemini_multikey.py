"""Synthetic multi-key rotation tests; never live Google inference."""
import json
import logging

import pytest

from services import study_help, subject_tutor as tutor
from services.gemini_explanations import (
    GEMINI_MODEL, GeminiExplanationProvider, from_reviewed_config,
)
from services.study_help_provider import SelectorUnavailable, load_provider
from tests.test_nvidia_explanations import context, explanation_transport  # noqa: F401
from tests.test_subject_tutor import request as chat_request

KEY1 = 'AQ.' + 'synthetic-key-one-' + 'a' * 20
KEY2 = 'AQ.' + 'synthetic-key-two-' + 'b' * 20
KEY3 = 'AQ.' + 'synthetic-key-three-' + 'c' * 20
KEY4 = 'AQ.' + 'synthetic-key-four-' + 'd' * 20


@pytest.fixture
def google_transport(explanation_transport):  # noqa: F811
    explanation_transport.envelope_change = {'model': GEMINI_MODEL}
    return explanation_transport


@pytest.fixture(autouse=True)
def isolated():
    tutor._conversations.clear()
    yield
    tutor._conversations.clear()


def base_config():
    return dict(provider='gemini_explanation', model=GEMINI_MODEL,
                usage='authorized_hosted_application', audience='adults_only',
                free_only=True,
                hosted_use_review_reference='synthetic review',
                audience_review_reference='synthetic review',
                data_processing_review_reference='synthetic review',
                free_plan_review_reference='synthetic review')


def authorizations(transport):
    return [call[1]['headers']['Authorization'] for call in transport.calls]


def test_429_cools_key_and_rotates_within_request(google_transport):
    google_transport.statuses = [429, 200]
    provider = GeminiExplanationProvider([KEY1, KEY2, KEY3])
    result = provider.explain(context())
    assert result['provider'] == 'gemini'
    assert authorizations(google_transport) == ['Bearer ' + KEY1, 'Bearer ' + KEY2]
    assert provider._key_states[0]['cooldown_until'] > provider._clock()
    assert provider._key_states[1]['cooldown_until'] == 0.0


def test_cooled_key_returns_after_cooldown(google_transport):
    now = [1000.0]
    provider = GeminiExplanationProvider([KEY1, KEY2], clock=lambda: now[0])
    google_transport.statuses = [429, 200, 200, 200]
    provider.explain(context())
    assert provider._key_states[0]['cooldown_until'] == now[0] + 3600
    provider.explain(context())
    assert authorizations(google_transport)[-1] == 'Bearer ' + KEY2
    now[0] += 3601
    provider.explain(context())
    assert authorizations(google_transport)[-1] == 'Bearer ' + KEY1


def test_401_disables_key_for_the_session(google_transport):
    google_transport.statuses = [401, 200, 200, 200]
    provider = GeminiExplanationProvider([KEY1, KEY2])
    provider.explain(context())
    assert provider._key_states[0]['disabled'] is True
    provider.explain(context())
    provider.explain(context())
    auths = authorizations(google_transport)
    assert auths[0] == 'Bearer ' + KEY1
    assert set(auths[1:]) == {'Bearer ' + KEY2}


def test_all_keys_cooling_probes_earliest_recovery(google_transport):
    now = [1000.0]
    provider = GeminiExplanationProvider([KEY1, KEY2], clock=lambda: now[0])
    google_transport.statuses = [429, 429, 200]
    with pytest.raises(SelectorUnavailable):
        provider.explain(context())
    assert len(google_transport.calls) == 2
    result = provider.explain(context())
    assert result['provider'] == 'gemini'
    assert authorizations(google_transport)[-1] == 'Bearer ' + KEY1


def test_key_attempt_limit_bounds_rotation_per_request(google_transport):
    google_transport.statuses = [429] * 10
    provider = GeminiExplanationProvider([KEY1, KEY2, KEY3, KEY4])
    with pytest.raises(SelectorUnavailable):
        provider.explain(context())
    # One transport attempt tries at most 3 keys; a 429 is not a model
    # fallback trigger, so the second attempt never runs.
    assert len(google_transport.calls) == 3


def test_5xx_moves_to_next_key_without_cooldown(google_transport):
    google_transport.statuses = [503, 200]
    provider = GeminiExplanationProvider([KEY1, KEY2])
    result = provider.explain(context())
    assert result['provider'] == 'gemini'
    assert authorizations(google_transport) == ['Bearer ' + KEY1, 'Bearer ' + KEY2]
    assert provider._key_states[0]['cooldown_until'] == 0.0
    assert not provider._key_states[0]['disabled']


def test_transient_failures_rotate_without_cooldown():
    provider = GeminiExplanationProvider([KEY1, KEY2])
    assert provider._key_rotate(0, 'timeout') is True
    assert provider._key_rotate(0, 'connection') is True
    assert provider._key_rotate(0, 503) is True
    assert provider._key_rotate(0, 429) is True
    assert provider._key_rotate(0, 400) is False
    provider._key_http_result(0, 503, None)
    assert provider._key_states[0]['cooldown_until'] == 0.0


def test_single_api_key_config_stays_backward_compatible():
    provider = from_reviewed_config(dict(base_config(), api_key=KEY1))
    assert provider._keys == (KEY1,)
    assert len(provider._key_states) == 1


def test_api_keys_pool_loads_from_reviewed_config():
    provider = from_reviewed_config(dict(base_config(), api_keys=[KEY1, KEY2]))
    assert provider._keys == (KEY1, KEY2)


def test_private_config_file_loads_key_pool(tmp_path):
    path = tmp_path / 'gemini.private.json'
    path.write_text(json.dumps(dict(base_config(), api_keys=[KEY1, KEY2])),
                    encoding='utf-8')
    provider = load_provider(path)
    assert isinstance(provider, GeminiExplanationProvider)
    assert provider._keys == (KEY1, KEY2)


@pytest.mark.parametrize('keys', [
    [], [KEY1, KEY1], [KEY1] * 9, 'not-a-list', [KEY1, 'bad key!'],
    [KEY1, 123],
])
def test_api_keys_validation_rejects_bad_pools(keys):
    with pytest.raises(ValueError):
        from_reviewed_config(dict(base_config(), api_keys=keys))


def test_api_key_and_api_keys_together_rejected():
    with pytest.raises(ValueError):
        from_reviewed_config(dict(base_config(), api_key=KEY1, api_keys=[KEY2]))


def test_key_material_never_reaches_logs(google_transport, caplog):
    google_transport.statuses = [429, 200]
    provider = GeminiExplanationProvider([KEY1, KEY2])
    with caplog.at_level(logging.INFO):
        provider.explain(context())
    assert KEY1 not in caplog.text and KEY2 not in caplog.text
    assert 'Bearer' not in caplog.text
    # Only the failed credential index is logged, never key material.
    assert 'key#1' in caplog.text


def test_subject_chat_status_log_covered_statuses(monkeypatch, caplog):
    class Provider:
        def chat(self, ctx):
            return {'status': 'answered',
                    'paragraphs': [{'text': 'Moddalar turli xossalarga ega.'}]}

    monkeypatch.setattr(study_help, '_provider', Provider())
    data = chat_request()
    row, _ = tutor.begin(1, data)
    chat_context = dict(subject='kimyo', grade=7, message=data.message,
                        question='Modda nima?', history=[],
                        external_ai_eligible=True,
                        evidence=[dict(id='e1', title='Test',
                                       text='Moddalar turli xossalarga ega.',
                                       source_refs=[{'page': 1}])])
    with caplog.at_level(logging.INFO):
        reply = tutor.respond(row, data, chat_context)
    assert reply['status'] == 'answered'
    assert 'subject_chat status=answered reason=-' in caplog.text


def test_subject_chat_unavailable_reason_logged(monkeypatch, caplog):
    class Provider:
        def chat(self, ctx):
            try:
                tutor.validate_reply('{"status":"answered","paragraphs":[]}', ctx)
            except SelectorUnavailable:
                pass
            return None

    monkeypatch.setattr(study_help, '_provider', Provider())
    data = chat_request()
    row, _ = tutor.begin(1, data)
    chat_context = dict(subject='kimyo', grade=7, message=data.message,
                        question='Modda nima?', history=[],
                        external_ai_eligible=True,
                        evidence=[dict(id='e1', title='Test',
                                       text='Moddalar turli xossalarga ega.',
                                       source_refs=[{'page': 1}])])
    with caplog.at_level(logging.INFO):
        reply = tutor.respond(row, data, chat_context)
    assert reply['status'] == 'unavailable'
    assert 'subject_chat status=unavailable reason=rejected:' in caplog.text


def test_study_help_status_log_unavailable(monkeypatch, caplog):
    class Provider:
        def explain(self, ctx):
            return None

    monkeypatch.setattr(study_help, '_provider', Provider())
    data = study_help.HelpRequest(subject='kimyo', grade=7, attempt_id='a',
                                  question_key='q')
    ctx = dict(source_refs=[{'page': 1}],
               evidence=[dict(id='e1', kind='cards',
                              text='Tekshirilgan dalil matni.',
                              source_refs=[{'page': 1}])],
               message='Savol', answered=True, is_correct=True,
               external_ai_eligible=True)
    with caplog.at_level(logging.INFO):
        study_help.respond(ctx, data, allow_generation=True)
    assert 'study_help status=unavailable reason=router_none' in caplog.text
