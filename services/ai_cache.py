"""Shared cache for non-personalized reviewed-lesson AI explanations.

Only the post-answer lesson explanation (services.study_help via
services.ai_router.route_explain) is eligible: its inputs are reviewed lesson
content and the issued question, identical for every learner. Chat history,
certificates and essay marking never reach this cache.

Rows live in Postgres so they survive Render restarts. Every read re-runs the
provider's grounding validator before the stored raw answer is reused; a row
that no longer validates is deleted and regenerated. All database problems
fail open to a normal provider call — the cache must never break AI help.

Enabled only when AI_CACHE_ENABLED=true; default off preserves current
behavior. No prompts, answers, keys or learner identifiers are logged.
"""
import hashlib
import json
import os
import unicodedata
from datetime import datetime, timezone


def enabled():
    return os.environ.get("AI_CACHE_ENABLED", "false").strip().lower() == "true"


def _norm(text):
    text = unicodedata.normalize("NFKC", str(text or "")).casefold()
    return " ".join(text.split())


def make_key(context, provider_name, model, any_model=False):
    """Stable key: lesson + normalized question + language + provider/model.

    The evidence fingerprint pins the reviewed source text, so a corrected
    lesson never serves an explanation written for older content.
    """
    if not enabled():
        return None
    evidence = []
    for item in context.get("evidence") or []:
        if isinstance(item, dict):
            evidence.append((_norm(item.get("id")), _norm(item.get("text"))))
    evidence.sort()
    fingerprint = hashlib.sha256(json.dumps(
        evidence, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()
    payload = {
        "subject": context.get("subject"),
        "grade": context.get("grade"),
        "lesson_key": context.get("lesson_key"),
        "question": _norm(context.get("question")),
        "is_correct": context.get("is_correct"),
        "language": context.get("language") or "uz",
        "any_model": bool(any_model),
        "provider": provider_name,
        "model": model,
        "evidence": fingerprint,
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False,
                     separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def get(key):
    """Return {'raw','model','provider'} for a cache key, or None."""
    if not enabled() or not key:
        return None
    try:
        from services.db import SessionLocal
        from services.ai_cache_models import AIExplanationCache
        db = SessionLocal()
        try:
            row = db.get(AIExplanationCache, key)
            if row is None:
                return None
            row.hits = (row.hits or 0) + 1
            row.last_hit_at = datetime.now(timezone.utc)
            db.commit()
            return {"raw": row.raw_response, "model": row.model,
                    "provider": row.provider}
        finally:
            db.close()
    except Exception:
        return None


def put(key, provider, model, raw):
    if not enabled() or not key or not isinstance(raw, str) or not raw:
        return False
    try:
        from services.db import SessionLocal
        from services.ai_cache_models import AIExplanationCache
        db = SessionLocal()
        try:
            row = db.get(AIExplanationCache, key)
            if row is None:
                row = AIExplanationCache(cache_key=key)
                db.add(row)
            row.provider = provider
            row.model = model
            row.raw_response = raw
            db.commit()
            return True
        finally:
            db.close()
    except Exception:
        return False


def delete(key):
    if not enabled() or not key:
        return
    try:
        from services.db import SessionLocal
        from services.ai_cache_models import AIExplanationCache
        db = SessionLocal()
        try:
            row = db.get(AIExplanationCache, key)
            if row is not None:
                db.delete(row)
                db.commit()
        finally:
            db.close()
    except Exception:
        pass
