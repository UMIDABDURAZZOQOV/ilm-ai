"""Compare xKiro and Gemini on identical reviewed lesson contexts.

Sends the same tutor-chat and post-answer explain contexts through each
provider's real chat()/explain() entry points and its real grounding
validators. Prints only counters, reason codes, latency and token counts —
never prompts, answers, keys or learner data.

Usage:
    python scripts/compare_provider_quality.py --xkiro-env C:\\path\\xkiro.env \
        [--gemini-config C:\\path\\gemini-hosted.private.json] [--subjects kimyo,...]

xKiro key file may contain `XKIRO_API_KEY=...` or a bare key line.
The Gemini config is the same private JSON consumed by
services.gemini_explanations.from_reviewed_config.
"""
import argparse
import glob
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

SUBJECT_SOURCES = [
    ("biologiya", "scripts/curriculum", "biology_*_paragraph_*.json"),
    ("fizika", "scripts/curriculum/physics", "grade7_batch*.json"),
    ("kimyo", "scripts/curriculum/chemistry", "grade10_paragraph*.json"),
    ("jahon_tarixi", "scripts/curriculum/world_history", "grade10_paragraph*.json"),
    ("ozbekiston_tarixi", "scripts/curriculum/uzbekistan_history", "grade7_batch*.json"),
]
LESSONS_PER_SUBJECT = 5  # 4 chat + 1 explain
SECTION_KIND = {"cards": "cards", "formulas": "formulas", "examples": "examples",
                "reflections": "cards", "theory": "cards"}
TEXT_KEYS = ("title", "body", "text", "expression")


def _load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def _refs(*candidates):
    for refs in candidates:
        if isinstance(refs, dict):
            refs = [refs]
        if isinstance(refs, list) and refs:
            return refs
    return []


def _card_text(card):
    return "\n".join(str(card[k]) for k in TEXT_KEYS if card.get(k)).strip()


def _evidence(lesson_sections, title, fallback_refs, limit=8):
    items = []
    for section, cards in lesson_sections:
        for card in cards or []:
            if not isinstance(card, dict):
                continue
            text = _card_text(card)
            refs = _refs(card.get("source_refs"), fallback_refs)
            if text and refs:
                items.append(dict(id=f"e{len(items) + 1}",
                                  kind=SECTION_KIND.get(section, "cards"),
                                  text=text, title=title, source_refs=refs))
            if len(items) >= limit:
                return items
    return items


def _questions(assessments):
    prompts = []
    for item in assessments or []:
        public = item.get("public") if isinstance(item, dict) else None
        prompt = public.get("prompt") if isinstance(public, dict) else None
        if isinstance(prompt, str) and prompt.strip():
            prompts.append(prompt.strip())
    return prompts


def _lesson_from_sections(subject, grade, key, title, sections, assessments, refs):
    return dict(subject=subject, grade=grade, key=key, title=title,
                evidence=_evidence(sections, title, refs),
                questions=_questions(assessments))


def _batch_lesson(subject, grade, lesson):
    sections = [(name, lesson.get(name)) for name in
                ("cards", "formulas", "examples", "reflections")]
    return _lesson_from_sections(subject, grade, lesson.get("key"),
                                 lesson.get("title"), sections,
                                 lesson.get("assessments"), lesson.get("source_refs"))


def _single_lesson(subject, doc):
    content = doc.get("content") or {}
    sections = [(name, content.get(name)) for name in
                ("cards", "formulas", "examples", "reflections")]
    return _lesson_from_sections(subject, doc.get("grade"), doc.get("key"),
                                 doc.get("title"), sections,
                                 doc.get("assessments"),
                                 _refs(doc.get("source_refs"), content.get("source_refs")))


def _biology_lesson(subject, path, doc):
    match = re.search(r"biology_(\d+)_", os.path.basename(path))
    grade = int(match.group(1)) if match else None
    facts = doc.get("facts") or {}
    sections = []
    for card in doc.get("theory") or []:
        refs = [facts[fid]["source"] for fid in card.get("fact_ids") or []
                if isinstance(facts.get(fid), dict) and facts[fid].get("source")]
        sections.append(("theory", [dict(card, source_refs=refs)] if refs else []))
    questions = [q.get("question_text") for q in doc.get("questions") or []
                 if isinstance(q, dict) and isinstance(q.get("question_text"), str)]
    lesson = _lesson_from_sections(subject, grade, doc.get("key"), doc.get("title"),
                                   sections, [], doc.get("source_refs"))
    lesson["questions"] = [q.strip() for q in questions if q and q.strip()]
    return lesson


def load_subject(subject, src_dir, pattern):
    """Up to LESSONS_PER_SUBJECT real reviewed lessons for one subject."""
    lessons = []
    for path in sorted(glob.glob(os.path.join(ROOT, src_dir, pattern))):
        if "_review" in path:
            continue
        doc = _load_json(path)
        if "lessons" in doc:
            for lesson in doc["lessons"]:
                lessons.append(_batch_lesson(subject, doc.get("grade"), lesson))
        elif "theory" in doc:
            lessons.append(_biology_lesson(subject, path, doc))
        else:
            lessons.append(_single_lesson(subject, doc))
        if len(lessons) >= LESSONS_PER_SUBJECT:
            break
    return [l for l in lessons[:LESSONS_PER_SUBJECT]
            if l["evidence"] and l["questions"]]


def _chat_context(subject, lesson, index):
    prompt = lesson["questions"][index % len(lesson["questions"])]
    return dict(kind="chat", subject=subject, grade=lesson["grade"],
                message=prompt, question=prompt, history=[],
                external_ai_eligible=True, evidence=lesson["evidence"],
                is_correct=index % 2 == 0)


def _explain_context(subject, lesson, index):
    return dict(kind="explain", subject=subject, grade=lesson["grade"],
                lesson_key=lesson["key"], title=lesson["title"],
                question=lesson["questions"][-1], answered=True,
                is_correct=index % 2 == 0, external_ai_eligible=True,
                evidence=lesson["evidence"])


def build_contexts(subject, lessons):
    """4 chat + 1 explain per subject; identical for every provider."""
    contexts = []
    for index in range(4):
        contexts.append(_chat_context(subject, lessons[index], index))
    contexts.append(_explain_context(subject, lessons[4], 4))
    return contexts


def classify(raw, context):
    """Map a rejected raw answer to a closed reason code; never returns text."""
    import json as _json_mod
    from services import subject_tutor
    from services.nvidia_explanations import _json
    try:
        plan = _json(raw)
    except Exception:
        return "invalid_json"
    if isinstance(plan, dict) and "status" not in plan and "paragraphs" in plan:
        plan = {"status": "answered", "paragraphs": plan["paragraphs"]}
        raw = _json_mod.dumps(plan, ensure_ascii=False)
    return subject_tutor.grounding_reason(raw, context)


def install_http_spy():
    """Record only HTTP status codes per request; bodies stay unread."""
    import requests
    log = []
    real_post = requests.Session.post

    def spy(self, url, **kwargs):
        response = real_post(self, url, **kwargs)
        log.append(response.status_code)
        return response

    requests.Session.post = spy
    return log


def token_delta(provider, before):
    totals = getattr(provider, "token_usage", None) or {}
    return (totals.get("prompt_tokens", 0) - before.get("prompt_tokens", 0),
            totals.get("completion_tokens", 0) - before.get("completion_tokens", 0))


def run_provider(name, provider, jobs, http_log):
    """jobs: list of (subject, context). Returns per-call record dicts."""
    from services.study_help_provider import SelectorUnavailable
    state = {"reason": None}
    original = provider.validate_content

    def wrapped(raw, context):
        try:
            return original(raw, context)
        except SelectorUnavailable:
            state["reason"] = classify(raw, context)
            raise

    provider.validate_content = wrapped
    records = []
    for subject, context in jobs:
        before_http = len(http_log)
        before = dict(getattr(provider, "token_usage", None) or {})
        start = time.monotonic()
        record = {"provider": name, "subject": subject, "kind": context["kind"],
                  "passed": False, "reason": None, "seconds": None,
                  "prompt_tokens": 0, "completion_tokens": 0}
        try:
            state["reason"] = None
            if context["kind"] == "chat":
                result = provider.chat(context)
            else:
                result = provider.explain(context)
            record["passed"] = result is not None
            if not record["passed"]:
                record["reason"] = "empty_result"
        except SelectorUnavailable:
            statuses = http_log[before_http:]
            bad = [s for s in statuses if s != 200]
            record["reason"] = (f"http_{bad[-1]}" if bad
                                else (state["reason"] or "selector_unavailable"))
        except Exception as exc:
            record["reason"] = f"error_{type(exc).__name__}"
        record["seconds"] = round(time.monotonic() - start, 2)
        prompt, completion = token_delta(provider, before)
        record["prompt_tokens"] = prompt
        record["completion_tokens"] = completion
        records.append(record)
        if any(s == 429 for s in http_log[before_http:]):
            print(f"provider={name} hit HTTP 429; stopping all remaining calls",
                  file=sys.stderr)
            return records, True
    return records, False


def print_report(records):
    by_provider = defaultdict(list)
    for record in records:
        by_provider[record["provider"]].append(record)
    reasons = {name: Counter(r["reason"] for r in recs if not r["passed"])
               for name, recs in by_provider.items()}
    print("\n=== PER PROVIDER x SUBJECT ===")
    header = f"{'provider':<10} {'subject':<18} {'kind':<8} {'pass':>4} {'fail':>4} {'avg_s':>6}"
    print(header)
    for name in sorted(by_provider):
        for subject in sorted({r["subject"] for r in by_provider[name]}):
            for kind in ("chat", "explain"):
                group = [r for r in by_provider[name]
                         if r["subject"] == subject and r["kind"] == kind]
                if not group:
                    continue
                passed = sum(1 for r in group if r["passed"])
                avg = sum(r["seconds"] or 0 for r in group) / len(group)
                print(f"{name:<10} {subject:<18} {kind:<8} {passed:>4} "
                      f"{len(group) - passed:>4} {avg:>6.1f}")
    print("\n=== FAIL REASONS ===")
    for name in sorted(reasons):
        print(name, dict(reasons[name].most_common()))
    print("\n=== TOTALS ===")
    for name in sorted(by_provider):
        recs = by_provider[name]
        passed = sum(1 for r in recs if r["passed"])
        avg = sum(r["seconds"] or 0 for r in recs) / max(1, len(recs))
        tokens = sum(r["prompt_tokens"] + r["completion_tokens"] for r in recs)
        print(f"{name}: {passed}/{len(recs)} passed "
              f"({passed / max(1, len(recs)):.0%}), avg {avg:.1f}s, "
              f"{tokens} tokens")


def load_dotenv_key(path):
    values = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
        else:
            values.setdefault("XKIRO_API_KEY", line)
    return values


def _openai_compatible_provider(name):
    """Evaluation-only OpenAI-compatible provider built from env vars.

    This mirrors the retired ai_router factory so the benchmark can still
    compare a candidate endpoint against the hosted reviewed provider. It is
    never imported by production code.
    """
    prefix = name.upper()
    base_url = os.environ.get(f"{prefix}_BASE_URL", "").strip()
    api_key = os.environ.get(f"{prefix}_API_KEY", "").strip()
    if not base_url or not api_key:
        return None
    from services.gemini_explanations import GeminiExplanationProvider
    provider = GeminiExplanationProvider(api_key, usage="authorized_hosted_application")
    provider.provider_name = name
    provider.explanation_model = os.environ.get(f"{prefix}_MODEL", "").strip() or "qwen3.8-max"
    provider.fallback_models = (provider.explanation_model,)
    provider.open_fallback_models = ()
    provider.model_overrides = {}
    provider.busy_retry_delay = 1.5
    url = base_url.rstrip("/")
    if not url.endswith("/chat/completions"):
        url += "/chat/completions"
    provider.explanation_url = url
    try:
        provider.read_timeout_seconds = int(os.environ.get(f"{prefix}_TIMEOUT_SECONDS", "12"))
    except (TypeError, ValueError):
        pass
    provider.request_options = dict(
        reasoning_effort="none", max_tokens=2000, stream=False,
        response_format={"type": "json_object"})
    provider.minimum_age = 1
    provider.owner_accepted_mixed_audience = True
    return provider


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xkiro-env", required=True)
    parser.add_argument("--gemini-config", default=None)
    parser.add_argument("--subjects", default=None,
                        help="comma-separated subset of subject slugs")
    args = parser.parse_args()

    for key, value in load_dotenv_key(args.xkiro_env).items():
        os.environ.setdefault(key, value)
    os.environ.setdefault("AI_CACHE_ENABLED", "false")
    os.environ.setdefault("XKIRO_BASE_URL", "https://api.xkiro.com/v1")
    os.environ.setdefault("XKIRO_MODEL", "qwen/qwen3.8-max:free")
    if not os.environ.get("XKIRO_API_KEY"):
        sys.exit("XKIRO_API_KEY missing in --xkiro-env file")

    wanted = set(args.subjects.split(",")) if args.subjects else None
    jobs = []
    for subject, src_dir, pattern in SUBJECT_SOURCES:
        if wanted and subject not in wanted:
            continue
        lessons = load_subject(subject, src_dir, pattern)
        print(f"{subject}: {len(lessons)} lessons loaded", file=sys.stderr)
        for context in build_contexts(subject, lessons):
            jobs.append((subject, context))
    if not jobs:
        sys.exit("no reviewed lessons loaded")

    http_log = install_http_spy()
    records = []
    aborted = False

    xkiro = _openai_compatible_provider("xkiro")
    if xkiro is None:
        sys.exit("xKiro provider failed to initialize")
    recs, aborted = run_provider("xkiro", xkiro, jobs, http_log)
    records.extend(recs)

    if args.gemini_config and not aborted:
        from services.gemini_explanations import from_reviewed_config
        with open(args.gemini_config, encoding="utf-8") as handle:
            gemini = from_reviewed_config(json.load(handle))
        recs, aborted = run_provider("gemini", gemini, jobs, http_log)
        records.extend(recs)
    elif not args.gemini_config:
        print("gemini: skipped (no --gemini-config)", file=sys.stderr)

    out = os.environ.get("COMPARE_QUALITY_OUT")
    if out:
        with open(out, "w", encoding="utf-8") as handle:
            json.dump(records, handle, ensure_ascii=False, indent=1)
        print(f"records written to {out}", file=sys.stderr)
    print_report(records)


if __name__ == "__main__":
    main()
