"""Compare xKiro and Gemini on the same five-subject tutor matrix.

Runs the real provider stack (services.ai_router) with reviewed evidence, so
the grounding validators behave exactly as they do for a learner. Keys come
from the environment only; nothing is written to disk or to the log.

    LLM_PRIMARY=xkiro XKIRO_BASE_URL=... XKIRO_API_KEY=... \
        python -X utf8 scripts/compare_providers.py

Prints a per-subject table: provider, status, grounding outcome and the
quote/ratio share. No prompt, evidence or key is printed.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from services import ai_router
from services.study_help_provider import SelectorUnavailable

SUBJECTS = ["biologiya", "fizika", "kimyo", "ozbekiston_tarixi", "jahon_tarixi"]

EVIDENCE = {
    "biologiya": {
        "text": "Hujayra tirik organizmning asosiy birligi. U o'simlik va hayvon "
                "organizmlarida ham, bakteriyalarda ham mavjud. Hujayra ichida "
                "sitoplazma, yadro va membranalar bor.",
        "title": "Hujayra",
    },
    "fizika": {
        "text": "Nyutonning ikkinchi qononi: kuch har bir massaga tezlanish "
                "ko'rsatgan holda ta'sir qiladi, F = m * a. Kuch qarama-qarshiga "
                "yo'nalgan.",
        "title": "Nyuton qonunlari",
    },
    "kimyo": {
        "text": "Suv kimyoviy formulasi H2O. Ikki atom vodorod va bitta atom "
                "kislorod birlashib suv hosil qiladi. Suv oddiy modda.",
        "title": "Suv",
    },
    "ozbekiston_tarixi": {
        "text": "Amir Temur 1336-yilda Xorazmda tug'ilgan. U o'rta asrlarda "
                "Markaziy Osiyoni birlashtirdi va Samarqandni poytaxt qildi.",
        "title": "Amir Temur",
    },
    "jahon_tarixi": {
        "text": "Ikkinchi jahon urushi 1939-yilda Yevropada boshladi va 1945-yilda "
                " tugadi. Urush natijalarida Yevropa chegaralari o'zgardi.",
        "title": "Ikkinchi jahon urushi",
    },
}

QUESTION = "Bu mavzu haqida qischa tushuntirib bering va darslikdagi matndan aniq iqtibos qo‘shing."


def _context_for(subject):
    base = EVIDENCE[subject]
    return {
        "subject": subject,
        "grade": 7,
        "message": QUESTION,
        "question": QUESTION,
        "history": [],
        "external_ai_eligible": True,
        "evidence": [dict(base, id="e1", kind="cards")],
    }


def _explain_context_for(subject):
    base = EVIDENCE[subject]
    return {
        "subject": subject,
        "grade": 7,
        "question": QUESTION,
        "is_correct": True,
        "external_ai_eligible": True,
        "evidence": [dict(base, id="e1", kind="cards", source_refs=[{"pdf_pages": [1]}])],
    }


def _run_one(provider_name, method, context):
    """Route through ai_router with one forced primary; return a result dict."""
    ai_router.reset_state()
    original = ai_router.LLM_PRIMARY
    try:
        ai_router.LLM_PRIMARY = provider_name
        if method == "chat":
            result = ai_router.route_chat(context, fallback_provider=None)
        else:
            result = ai_router.route_explain(context, fallback_provider=None)
        metrics = ai_router.get_metrics()
    finally:
        ai_router.LLM_PRIMARY = original
        ai_router.reset_state()
    if result is None:
        return {"provider": provider_name, "mode": method, "status": "reviewed_fallback",
                "grounding": "n/a", "quotes": 0, "metrics": metrics}
    status = result.get("status", "generated")
    paragraphs = result.get("paragraphs") or []
    quotes = sum(len(p.get("quotes") or []) for p in paragraphs)
    return {"provider": provider_name, "mode": method, "status": status,
            "grounding": "accepted", "quotes": quotes,
            "paragraphs": len(paragraphs), "metrics": metrics}


def main():
    if not os.environ.get("XKIRO_BASE_URL") or not os.environ.get("XKIRO_API_KEY"):
        print("XKIRO_BASE_URL and XKIRO_API_KEY must be set in the environment.")
        return 1
    rows = []
    for subject in SUBJECTS:
        for method, builder in (("chat", _context_for), ("explain", _explain_context_for)):
            for provider_name in ("xkiro", "gemini"):
                try:
                    row = _run_one(provider_name, method, builder(subject))
                except SelectorUnavailable:
                    row = {"provider": provider_name, "mode": method,
                           "status": "reviewed_fallback", "grounding": "n/a",
                           "quotes": 0}
                except Exception as exc:
                    row = {"provider": provider_name, "mode": method,
                           "status": "error:" + type(exc).__name__,
                           "grounding": "n/a", "quotes": 0}
                row["subject"] = subject
                rows.append(row)
                print(json.dumps(row, ensure_ascii=False))
    accepted = [r for r in rows if r["grounding"] == "accepted"]
    print("\n=== summary ===")
    for provider_name in ("xkiro", "gemini"):
        subset = [r for r in rows if r["provider"] == provider_name]
        good = [r for r in subset if r["grounding"] == "accepted"]
        print(f"{provider_name}: accepted {len(good)}/{len(subset)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
