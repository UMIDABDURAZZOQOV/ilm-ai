import asyncio
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from services import llm_provider

SUBJECTS = ["biologiya", "fizika", "kimyo", "geografiya", "tarix"]
QUESTIONS = {
    "biologiya": {"q": "Hujayra nima?", "correct": "Tirik organizmning asosiy birligi", "wrong": "Atom turi"},
    "fizika": {"q": "Nyutonning ikkinchi qonuni nima?", "correct": "F=ma", "wrong": "E=mc2"},
    "kimyo": {"q": "Suv formulasi nima?", "correct": "H2O", "wrong": "CO2"},
    "geografiya": {"q": "O'zbekiston poytaxti qaysi?", "correct": "Toshkent", "wrong": "Samarqand"},
    "tarix": {"q": "Amir Temur qachon tug'ilgan?", "correct": "1336-yil", "wrong": "1500-yil"},
}


async def run_comparison():
    results = {}
    for subj in SUBJECTS:
        qdata = QUESTIONS[subj]
        results[subj] = {}

        llm_provider._reset_cb()

        orig_primary = llm_provider.LLM_PRIMARY

        for provider_name in ["gemini", "xkiro"]:
            llm_provider._reset_cb()
            llm_provider._metrics.update({k: 0 for k in llm_provider._metrics})
            object.__setattr__(llm_provider, "LLM_PRIMARY", provider_name)

            text = await llm_provider.generate_explanation(
                question_text=qdata["q"],
                correct_answer=qdata["correct"],
                student_answer=qdata["wrong"],
                subject=subj,
            )
            m = llm_provider.get_metrics()
            status = "ok" if text else "fail"
            off_subj = llm_provider._is_off_subject(text) if text else False
            results[subj][provider_name] = {
                "status": status,
                "off_subject_rejected": off_subj,
                "primary_successes": m["primary_successes"],
                "fallback_successes": m["fallback_successes"],
                "reviewed_fallbacks": m["reviewed_fallbacks"],
                "text_preview": (text or "")[:120],
            }

        object.__setattr__(llm_provider, "LLM_PRIMARY", orig_primary)

    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(run_comparison())

</value#423027db>