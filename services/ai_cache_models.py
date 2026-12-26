"""AI explanation cache table, kept out of the protected models module."""
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func

from services.db import Base


class AIExplanationCache(Base):
    """Shared answers for non-personalized reviewed-lesson explanations.

    cache_key already binds provider, model, lesson, normalized question and
    the evidence fingerprint; raw_response is re-validated on every read.
    """
    __tablename__ = "ai_explanation_cache"
    cache_key = Column(String(64), primary_key=True)
    provider = Column(String(40), nullable=False)
    model = Column(String(120), nullable=False)
    raw_response = Column(Text, nullable=False)
    hits = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_hit_at = Column(DateTime(timezone=True), nullable=True)
