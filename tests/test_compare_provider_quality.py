"""Offline checks for scripts/compare_provider_quality.py context building.

No provider, database or network is contacted; payload builders are pure.
"""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _module():
    spec = importlib.util.spec_from_file_location(
        "compare_provider_quality", ROOT / "scripts" / "compare_provider_quality.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cpq = _module()


@pytest.mark.parametrize("subject,src_dir,pattern", cpq.SUBJECT_SOURCES)
def test_five_real_lessons_per_subject(subject, src_dir, pattern):
    lessons = cpq.load_subject(subject, src_dir, pattern)
    assert len(lessons) == cpq.LESSONS_PER_SUBJECT
    for lesson in lessons:
        assert lesson["evidence"] and lesson["questions"]
        assert all(item.get("source_refs") for item in lesson["evidence"])


@pytest.mark.parametrize("subject,src_dir,pattern", cpq.SUBJECT_SOURCES)
def test_contexts_match_provider_payload_contracts(subject, src_dir, pattern):
    from services.nvidia_explanations import reviewed_payload
    from services.study_help_provider import SelectorUnavailable
    from services.subject_tutor import provider_payload

    contexts = cpq.build_contexts(subject, cpq.load_subject(subject, src_dir, pattern))
    assert [c["kind"] for c in contexts] == ["chat"] * 4 + ["explain"]
    for context in contexts:
        try:
            if context["kind"] == "chat":
                provider_payload(context)
            else:
                reviewed_payload(context)
        except SelectorUnavailable:
            pytest.fail(f"{subject} {context['kind']} context rejected by payload builder")
