"""Synthetic cache-boundary tests only; no database or provider is contacted."""
import json

import pytest

from services import ai_cache
from services.nvidia_explanations import NvidiaExplanationProvider


KEY = "nvapi-" + "synthetic-test-only-" * 3


def context(**overrides):
    base = dict(subject="kimyo", grade=7, lesson_key="kimyo-7-1",
                title="Sintetik test mavzusi", question="Sintetik test savoli",
                answered=True, is_correct=False, external_ai_eligible=True,
                evidence=[dict(id="e1", kind="cards",
                               text="Tekshirilgan sintetik dalil matni.")])
    base.update(overrides)
    return base


def raw_answer(ctx):
    quote = ctx["evidence"][0]["text"].strip()
    plan = dict(language="uz", is_correct=ctx["is_correct"], paragraphs=[
        dict(text="Bu sintetik javob. Dalil: " + quote,
             quotes=[dict(evidence_id="e1", text=quote)])])
    return json.dumps(plan, ensure_ascii=False)


@pytest.fixture
def provider():
    return NvidiaExplanationProvider(KEY)


class TestMakeKey:
    def test_disabled_by_default(self, monkeypatch):
        monkeypatch.delenv("AI_CACHE_ENABLED", raising=False)
        assert ai_cache.make_key(context(), "gemini", "m") is None

    def test_stable_and_sensitive(self, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        key = ai_cache.make_key(context(), "gemini", "model-a")
        assert key == ai_cache.make_key(context(), "gemini", "model-a")
        assert key != ai_cache.make_key(context(question="Boshqa savol"), "gemini", "model-a")
        assert key != ai_cache.make_key(context(), "secondary", "model-a")
        assert key != ai_cache.make_key(context(), "gemini", "model-b")
        changed = context()
        changed["evidence"] = [dict(id="e1", kind="cards", text="O'zgargan dalil.")]
        assert key != ai_cache.make_key(changed, "gemini", "model-a")

    def test_question_normalization(self, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        a = ai_cache.make_key(context(question="  Savol   Bitta  "), "gemini", "m")
        b = ai_cache.make_key(context(question="savol bitta"), "gemini", "m")
        assert a == b


class TestProviderCacheRead:
    def test_hit_returns_validated_result(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        ctx = context()
        raw = raw_answer(ctx)
        monkeypatch.setattr(ai_cache, "get",
                            lambda key: {"raw": raw, "model": "model-a", "provider": "nvidia"})
        result = provider._cache_read(ctx, "body")
        assert result["provider"] == "nvidia"
        assert result["model"] == "model-a"
        assert result["http_status"] == 200
        assert result["paragraphs"]

    def test_miss_returns_none(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        monkeypatch.setattr(ai_cache, "get", lambda key: None)
        assert provider._cache_read(context(), "body") is None

    def test_invalid_cached_raw_is_deleted_and_missed(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        ctx = context()
        deleted = []
        monkeypatch.setattr(ai_cache, "get",
                            lambda key: {"raw": "{\"bad\": true}", "model": "m", "provider": "nvidia"})
        monkeypatch.setattr(ai_cache, "delete", lambda key: deleted.append(key))
        assert provider._cache_read(ctx, "body") is None
        assert len(deleted) == 1

    def test_chat_and_certificate_never_read_cache(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        calls = []
        monkeypatch.setattr(ai_cache, "get", lambda key: calls.append(key) or None)
        assert provider._cache_read(context(mode="subject_chat"), "body") is None
        assert provider._cache_read(context(mode="certificate"), "body") is None
        assert provider._cache_read(dict(context(), essay={"x": 1}), "body") is None
        assert calls == []


class TestProviderCacheWrite:
    def test_eligible_context_stores_raw(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        stored = []
        monkeypatch.setattr(ai_cache, "put",
                            lambda key, p, m, raw: stored.append((p, m, raw)) or True)
        ctx = context()
        provider._cache_write(ctx, raw_answer(ctx), "model-a")
        assert len(stored) == 1
        assert stored[0][0] == "nvidia"
        assert stored[0][1] == "model-a"

    def test_chat_never_stores(self, provider, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        stored = []
        monkeypatch.setattr(ai_cache, "put",
                            lambda *args: stored.append(args) or True)
        provider._cache_write(context(mode="subject_chat"), "{}", "m")
        provider._cache_write(dict(context(), essay={"x": 1}), "{}", "m")
        assert stored == []

    def test_disabled_flag_skips_store(self, provider, monkeypatch):
        monkeypatch.delenv("AI_CACHE_ENABLED", raising=False)
        stored = []
        monkeypatch.setattr(ai_cache, "put",
                            lambda *args: stored.append(args) or True)
        provider._cache_write(context(), "{}", "m")
        assert stored == []


class TestCacheStore:
    @pytest.fixture
    def store(self, tmp_path, monkeypatch):
        from sqlalchemy import create_engine
        from sqlalchemy.orm import sessionmaker
        from services import db as db_module
        from services import ai_cache_models  # noqa: F401 - registers tables on Base
        from services.db import Base
        engine = create_engine(f"sqlite:///{tmp_path / 'cache.db'}")
        Base.metadata.create_all(engine)
        factory = sessionmaker(bind=engine)
        monkeypatch.setattr(db_module, "SessionLocal", factory)
        yield factory
        engine.dispose()

    def test_put_get_delete_roundtrip(self, store, monkeypatch):
        monkeypatch.setenv("AI_CACHE_ENABLED", "true")
        key = "a" * 64
        assert ai_cache.put(key, "gemini", "model-a", '{"raw": true}') is True
        row = ai_cache.get(key)
        assert row == {"raw": '{"raw": true}', "model": "model-a", "provider": "gemini"}
        ai_cache.get(key)
        db = store()
        try:
            from services.ai_cache_models import AIExplanationCache
            assert db.get(AIExplanationCache, key).hits == 2
        finally:
            db.close()
        ai_cache.delete(key)
        assert ai_cache.get(key) is None

    def test_disabled_store_never_touches_db(self, store, monkeypatch):
        monkeypatch.delenv("AI_CACHE_ENABLED", raising=False)
        assert ai_cache.put("b" * 64, "gemini", "m", "{}") is False
        assert ai_cache.get("b" * 64) is None
