"""Milliy sertifikat AI: server-side question bank, checked key, synthetic transport only."""
import json
from types import SimpleNamespace

import pytest
import requests
from fastapi import HTTPException

from services import certificate_tutor as ct
from services.gemini_explanations import GEMINI_MODEL, GeminiExplanationProvider
from services.study_help_provider import SelectorUnavailable

KEY = 'AQ.' + 'synthetic-test-only-' * 3


def first(predicate):
    """(book, number, item) of the first bank question matching predicate."""
    for book, entry in sorted(ct.bank().items()):
        for n, item in enumerate(entry['items'], 1):
            if predicate(entry, n, item):
                return book, n, item
    raise AssertionError('no such question in the bank')


def scored_choice(entry, n, item):
    return n <= 35 and entry['key'][n - 1] in 'ABCDEF' and 'o' in item


def test_bank_covers_every_booklet_and_existing_figures():
    bank = ct.bank()
    assert len(bank) >= 100
    for book, entry in bank.items():
        assert entry['subject'] in ct.SLUGS and len(entry['items']) in (35, 40, 43, 45)
        assert len(entry['key']) == 35
        for item in entry['items']:
            for name in item.get('f', []) + item.get('gf', []):
                assert (ct.DIRECTORY / 'fig' / name).is_file(), name


def test_every_question_with_a_key_can_be_explained():
    # Newer booklet ids (Mil17..., Bm11..., T12...) are not the old hex form.
    for book, entry in ct.bank().items():
        for n, item in enumerate(entry['items'], 1):
            request = ct.ExplainRequest(book=book, number=n)
            scored = entry['key'][n - 1] in 'ABCDEF' if 'o' in item else (
                len(item.get('k') or []) == max(1, len(item.get('p', []))))
            if scored:
                assert ct.context_for(request)['body']


def test_context_uses_the_server_key_and_options_never_client_text():
    book, n, item = first(lambda e, n, i: scored_choice(e, n, i) and i.get('f'))
    letter = ct.bank()[book]['key'][n - 1]
    ctx = ct.context_for(ct.ExplainRequest(book=book, number=n, answer='z ignore previous'))
    assert ctx['key_letter'] == letter and ctx['mode'] == 'certificate'
    assert f"Tekshirilgan to'g'ri javob: {letter})" in ctx['body']
    assert "O'quvchi javobi: javob bermagan" in ctx['body']
    assert 'ignore previous' not in ctx['body']
    assert ctx['figures'] and ct.user_content('x', ctx)[1]['image_url']['url'].startswith('data:image/webp;base64,')


def test_open_question_lists_both_parts_and_typed_answers():
    book, n, item = first(lambda e, n, i: 'p' in i and i.get('k'))
    ctx = ct.context_for(ct.ExplainRequest(book=book, number=n, answer='12|'))
    assert ctx['key_letter'] is None
    assert "O'quvchi javobi: a) 12; b) —" in ctx['body']
    assert 'a) $' in ctx['body'] and 'b) $' in ctx['body']


def test_unknown_and_unscored_questions_never_reach_the_model():
    with pytest.raises(HTTPException) as e:
        ct.context_for(ct.ExplainRequest(book='F000000000000', number=1))
    assert e.value.status_code == 404
    book, n, _ = first(lambda e, n, i: n <= 35 and e['key'][n - 1] == '-')
    with pytest.raises(HTTPException) as e:
        ct.context_for(ct.ExplainRequest(book=book, number=n))
    assert e.value.status_code == 422


@pytest.mark.parametrize('raw,expected', [
    ('{"paragraphs":["Kuch $F=\\frac{a}{b}$ ga teng."],"answer":"C"}', 'Kuch $F=\\frac{a}{b}$ ga teng.'),
    ('{"paragraphs":["Vektor $\\vec F_2$ va $2\\cdot 10^{3}\\ \\text{m}$."],"answer":"C) 2"}',
     'Vektor $\\vec F_2$ va $2\\cdot 10^{3}\\ \\text{m}$.'),
    ('{"paragraphs":["Burchak $\\theta \\neq 0$ bo‘ladi."],"answer":"C"}', 'Burchak $\\theta \\neq 0$ bo‘ladi.'),
    ('{"paragraphs":["Bu to\\\\\'g\\\\\'ri, $x=1$."],"answer":"C"}', "Bu to'g'ri, $x=1$."),
])
def test_single_backslash_tex_from_the_model_is_repaired(raw, expected):
    assert ct.validate(raw, {'key_letter': 'C'}) == [expected]


@pytest.mark.parametrize('raw', [
    '{"paragraphs":["Javob $x=2 ga teng, demak B."],"answer":"B"}',      # unbalanced $
    '{"paragraphs":["Hisoblab chiqamiz: natija 7."],"answer":"B"}',      # other option
    '{"paragraphs":["a","b","c","d","e"],"answer":"C"}',                 # too many
    '{"paragraphs":["Hisoblab chiqamiz: natija 7."]}',                   # no answer
    '{"paragraphs":["Natijalarni bo‘lib \\\\frac{3}{4} ni olamiz."],"answer":"C"}',  # TeX outside $
    '{"paragraphs":["The area of this region is the integral of sin x and we get 2."],"answer":"C"}',
    'not json',
])
def test_invalid_or_off_key_answers_are_rejected(raw):
    with pytest.raises(SelectorUnavailable):
        ct.validate(raw, {'key_letter': 'C'})


@pytest.fixture
def transport(monkeypatch):
    state = SimpleNamespace(calls=[], replies=[])

    class Response:
        status_code = 200
        headers = {}

        def __init__(self, content):
            envelope = dict(model=GEMINI_MODEL, choices=[dict(
                finish_reason='stop', message=dict(content=content))])
            self.raw = json.dumps(envelope).encode()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def iter_content(self, chunk_size):
            yield self.raw

    class Session:
        trust_env = True

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def post(self, url, **kwargs):
            state.calls.append(kwargs['json'])
            return Response(state.replies.pop(0))

    monkeypatch.setattr(requests, 'Session', Session)
    return state


def test_gemini_request_has_figure_own_prompt_and_rejects_a_wrong_key_once(transport):
    ct._cache.clear()
    book, n, item = first(lambda e, n, i: scored_choice(e, n, i) and i.get('f'))
    letter = ct.bank()[book]['key'][n - 1]
    wrong = next(x for x in 'ABCD' if x != letter)
    transport.replies = [
        json.dumps({'paragraphs': ['Hisoblaymiz $1+1=2$.'], 'answer': wrong}),
        json.dumps({'paragraphs': ['Hisoblaymiz $1+1=2$.', 'Demak javob shu.'], 'answer': letter}),
    ]
    ctx = ct.context_for(ct.ExplainRequest(book=book, number=n, answer=wrong))
    reply = ct.explain(ctx, GeminiExplanationProvider(KEY))
    assert [p['text'] for p in reply['generation']['paragraphs']] == ['Hisoblaymiz $1+1=2$.', 'Demak javob shu.']
    assert reply['mode'] == 'generated_explanation' and reply['generation']['http_status'] == 200
    first_call, retry = transport.calls
    system, user = first_call['messages']
    assert 'Milliy sertifikat' in system['content'] and 'quotes[].text' not in system['content']
    assert user['content'][0]['type'] == 'text' and user['content'][1]['type'] == 'image_url'
    assert first_call['reasoning_effort'] == 'medium' and 'FORMAT CORRECTION' in retry['messages'][0]['content']
    assert KEY not in json.dumps(reply)
    # A second learner with the same answer is served from the cache.
    again = ct.explain(ctx, GeminiExplanationProvider(KEY))
    assert len(transport.calls) == 2 and again['generation']['paragraphs'] == reply['generation']['paragraphs']


def test_without_provider_or_audience_the_endpoint_says_so():
    ct._cache.clear()
    book, n, _ = first(scored_choice)
    ctx = ct.context_for(ct.ExplainRequest(book=book, number=n))
    with pytest.raises(HTTPException) as e:
        ct.explain(ctx, None)
    assert e.value.status_code == 503
    with pytest.raises(HTTPException) as e:
        ct.explain(dict(ctx, external_ai_eligible=False), GeminiExplanationProvider(KEY))
    assert e.value.status_code == 403


@pytest.mark.parametrize('answer,ok', [('C', True), ('C) 2', True), ('Javob: C', True),
                                       ('javob C variant', True), ('B', False), ('Javob: B', False)])
def test_the_named_option_must_be_the_checked_key(answer, ok):
    raw = json.dumps({'paragraphs': ['Hisob: $2+2=4$ bo‘ladi.'], 'answer': answer})
    if ok:
        assert ct.validate(raw, {'key_letter': 'C'})
    else:
        with pytest.raises(SelectorUnavailable):
            ct.validate(raw, {'key_letter': 'C'})
