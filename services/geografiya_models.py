"""Geografiya tables, separate from every other subject's tables.

Created only by migration 0021. Keeping them apart means importing or
withdrawing Geografiya can never change another subject's reviewed rows,
and the reviewed-release coverage check stays per subject.
"""

from sqlalchemy import JSON, Column, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import declarative_base

from services.models import StudySession, User

GeografiyaBase = declarative_base()


class GeografiyaLesson(GeografiyaBase):
    __tablename__ = "geografiya_lessons"
    key = Column(String(96), primary_key=True)
    subject = Column(String(40), nullable=False)
    grade = Column(Integer, nullable=False)
    sequence = Column(Integer, nullable=False)
    revision = Column(Integer, nullable=False)
    topic_id = Column(String(96), nullable=False, unique=True)
    content_sha256 = Column(String(64), nullable=False)
    title = Column(Text, nullable=False)
    content = Column(JSON, nullable=False)
    __table_args__ = (UniqueConstraint("subject", "grade", "sequence", name="uq_geografiya_lesson_sequence"),)


class GeografiyaAssessment(GeografiyaBase):
    __tablename__ = "geografiya_assessments"
    key = Column(String(140), primary_key=True)
    lesson_key = Column(String(96), ForeignKey(GeografiyaLesson.key), nullable=False, index=True)
    order_index = Column(Integer, nullable=False)
    response_kind = Column(String(32), nullable=False)
    public_prompt = Column(JSON, nullable=False)
    grading_spec = Column(JSON, nullable=False)
    source_refs = Column(JSON, nullable=False)
    __table_args__ = (UniqueConstraint("lesson_key", "order_index", name="uq_geografiya_assessment_order"),)


class GeografiyaProgress(GeografiyaBase):
    __tablename__ = "geografiya_progress"
    user_id = Column(Integer, ForeignKey(User.id), primary_key=True)
    lesson_key = Column(String(96), ForeignKey(GeografiyaLesson.key), primary_key=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    best_score_pct = Column(Float, nullable=False, default=0)
    attempts = Column(Integer, nullable=False, default=0)
    xp_earned = Column(Integer, nullable=False, default=0)


class GeografiyaAnswer(GeografiyaBase):
    __tablename__ = "geografiya_answers"
    session_id = Column(String(96), ForeignKey(StudySession.id), primary_key=True)
    assessment_key = Column(String(140), ForeignKey(GeografiyaAssessment.key), primary_key=True)
    fingerprint = Column(String(64), nullable=False)
    response = Column(JSON, nullable=False)
