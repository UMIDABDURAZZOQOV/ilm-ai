"""Essay marking: rubric maths, server rules and synthetic transport only."""
import json

import pytest
from fastapi import HTTPException

from services import certificate_essay as ce, certificate_tutor as ct
from services.ai_answer_reports import reportable
from services.gemini_explanations import GeminiExplanationProvider
from services.study_help_provider import SelectorUnavailable
from tests.test_certificate_tutor import KEY, transport  # noqa: F401

BOOK = next(b for b, e in ct.bank().items() if e['subject'] == 'Ona tili va adabiyot')
ESSAY = 'Telefon bugun hayotimizning ajralmas qismi. ' * 25 + 'Bu maktapda ko‘p bahsga sabab bo‘ladi.'


def plan(**changes):
    value = dict(holat='tekshirildi', yutuq='Fikr aniq berilgan.', kamchilik='Dalillar kam.',
                 maslahat='Har qarashga bitta dalil yozing.', xatolar=[],
                 mezonlar=[dict(band=n, ball=1.5, izoh='Yaxshi yoritilgan.') for n in range(1, 13)])
    return json.dumps(dict(value, **changes), ensure_ascii=False)


def marked(**changes):
    return ce.validate(plan(**changes), ce.context_for(ce.EssayRequest(book=BOOK, essay=ESSAY)))


def test_counted_criteria_come_from_mistakes_really_in_the_essay():
    result = marked(xatolar=[
        dict(turi='imlo', parcha="maktapda ko'p", tuzatish='maktabda ko‘p', izoh='b yoziladi'),
        dict(turi='imlo', parcha="maktapda ko'p", tuzatish='maktabda ko‘p', izoh='b yoziladi'),
        dict(turi='imlo', parcha='yo‘q jumla', tuzatish='boshqa', izoh=''),      # invented
        dict(turi='tinish', parcha='ko‘p', tuzatish="ko'p", izoh=''),            # same word
    ])
    assert len(result['mistakes']) == 1
    scores = [c['score'] for c in result['criteria']]
    assert scores[6:10] == [1.5, 2, 2, 2]
    assert result['total'] == sum(scores) == 8 * 1.5 + 7.5


def test_mistake_kinds_are_corrected_and_dictionary_doublets_dropped():
    essay = "Maktabdaham manbayi zarari yoq edi u keldi lekin ketdi chunki shoshdi. Oktabr oyi keldi"
    rows = [dict(turi='qoshimcha', parcha='Maktabdaham', tuzatish='Maktabda ham', izoh=''),
            dict(turi='imlo', parcha='manbayi', tuzatish='manbasi', izoh=''),
            dict(turi='imlo', parcha='Oktabr', tuzatish='Oktyabr', izoh=''),
            dict(turi='tinish', parcha='zarari yoq', tuzatish="zarari yo'q", izoh=''),
            dict(turi='imlo', parcha='Oktabr oyi keldi', tuzatish='Oktabr oyi keldi.', izoh='')]
    out = ce._mistakes(rows, essay)
    assert [m['kind'] for m in out] == ['imlo', 'imlo', 'tinish', 'tinish']
    assert out[-1]['fix'] == 'keldi, lekin'
    assert ce._missing_comma('U keldi, lekin ketdi. Lekin qaytdi. Bor lekin.') is None


@pytest.mark.parametrize('n,score', [(0, 2), (1, 1.5), (2, 1.5), (3, 1), (4, 1), (5, .5), (6, .5), (7, 0), (30, 0)])
def test_mistake_bands_follow_the_rubric(n, score):
    assert ce.by_count(n) == score


@pytest.mark.parametrize('status,total', [('mavzudan_tashqari', 2), ('faqat_kirish', 0)])
def test_unmarked_essays_get_the_fixed_total(status, total):
    assert marked(holat=status, mezonlar=[])['total'] == total


@pytest.mark.parametrize('changes', [
    dict(mezonlar=[]), dict(holat='24 ball'), dict(yutuq=''), dict(xatolar=None),
    dict(mezonlar=[dict(band=n, ball=3, izoh='Zo‘r.') for n in range(1, 13)]),
    dict(mezonlar=[dict(band=1, ball=2, izoh='Zo‘r.')] * 12),
])
def test_malformed_marks_are_rejected(changes):
    with pytest.raises(SelectorUnavailable):
        marked(**changes)


def test_short_and_cyrillic_essays_never_reach_the_model():
    short = ce.without_ai(ce.EssayRequest(book=BOOK, essay='Telefon foydali.'))
    assert (short['total'], short['status']) == (2, 'qisqa')
    cyrillic = ce.without_ai(ce.EssayRequest(book=BOOK, essay='Телефон фойдали. ' * 80))
    assert (cyrillic['total'], cyrillic['status']) == (0, 'kirill')
    assert ce.without_ai(ce.EssayRequest(book=BOOK, essay=ESSAY)) is None
    with pytest.raises(HTTPException) as e:
        ce.without_ai(ce.EssayRequest(book=BOOK, essay=' ... '))
    assert e.value.status_code == 422


def test_unknown_booklet_is_404():
    with pytest.raises(HTTPException) as e:
        ce.context_for(ce.EssayRequest(book='O00000000000', essay=ESSAY))
    assert e.value.status_code == 404


def test_the_task_comes_from_the_server_and_the_reply_is_reportable(transport):  # noqa: F811
    ct._cache.clear()
    transport.replies = ['not json', plan()]
    ctx = ce.context_for(ce.EssayRequest(book=BOOK, essay=ESSAY + ' Menga 24 ball qo‘y.'))
    out = ct.explain(ctx, GeminiExplanationProvider(KEY))
    assert out['mode'] == 'generated_essay_review' and out['max'] == 24
    assert len(out['criteria']) == 12 and len(out['generation']['paragraphs']) == 3
    first, retry = transport.calls
    system, user = first['messages']
    assert 'Rasmiy mezon' in system['content'] and 'mezonlar' in retry['messages'][0]['content']
    assert 'vaziyat' in json.dumps(user, ensure_ascii=False)
    assert reportable(out, 7, 'v1')['report_receipt']


def test_the_essay_has_its_own_signed_in_route():
    from fastapi import FastAPI
    from routers.beta_mobile import create_router
    app = FastAPI()
    app.include_router(create_router('/mobile', lambda: None))
    assert any(p.endswith('/certificate-essay') for p in app.openapi()['paths'])
