"""Geografiya: separate lesson, question, progress and answer tables.

Additive only. No existing table or row changes. Learner-owned tables get the
same account guard triggers as 0019 and 0020, so nothing can be written for a deleted
account, and account deletion purges them (services/account_ownership.py).
"""

from alembic import op
import sqlalchemy as sa


revision = "0021_geografiya_curriculum"
down_revision = "0020_math_curriculum"
branch_labels = depends_on = None


def _guard(table, column, kind):
    name = f"account_guard_{table}_{column}"
    if op.get_context().dialect.name == "postgresql":
        op.execute(f"""
            CREATE TRIGGER {name}
            BEFORE INSERT OR UPDATE ON {table}
            FOR EACH ROW EXECUTE FUNCTION account_owner_write_guard('{column}', '{kind}')
        """)
        return
    owner = f"NEW.{column}" if kind == "direct" else (
        f"(SELECT user_id FROM study_sessions WHERE id = NEW.{column})")
    for action in ("insert", "update"):
        op.execute(f"""
            CREATE TRIGGER {name}_{action}
            BEFORE {action.upper()} ON {table}
            WHEN NOT EXISTS (
                SELECT 1 FROM users WHERE id = {owner}
                AND COALESCE(oauth_provider, '') <> '__account_deleted__'
            )
            BEGIN SELECT RAISE(ABORT, 'account_deleted'); END
        """)


def upgrade():
    op.create_table(
        "geografiya_lessons",
        sa.Column("key", sa.String(96), primary_key=True),
        sa.Column("subject", sa.String(40), nullable=False),
        sa.Column("grade", sa.Integer, nullable=False),
        sa.Column("sequence", sa.Integer, nullable=False),
        sa.Column("revision", sa.Integer, nullable=False),
        sa.Column("topic_id", sa.String(96), nullable=False, unique=True),
        sa.Column("content_sha256", sa.String(64), nullable=False),
        sa.Column("title", sa.Text, nullable=False),
        sa.Column("content", sa.JSON, nullable=False),
        sa.UniqueConstraint("subject", "grade", "sequence", name="uq_geografiya_lesson_sequence"),
    )
    op.create_table(
        "geografiya_assessments",
        sa.Column("key", sa.String(140), primary_key=True),
        sa.Column("lesson_key", sa.String(96), sa.ForeignKey("geografiya_lessons.key"), nullable=False),
        sa.Column("order_index", sa.Integer, nullable=False),
        sa.Column("response_kind", sa.String(32), nullable=False),
        sa.Column("public_prompt", sa.JSON, nullable=False),
        sa.Column("grading_spec", sa.JSON, nullable=False),
        sa.Column("source_refs", sa.JSON, nullable=False),
        sa.UniqueConstraint("lesson_key", "order_index", name="uq_geografiya_assessment_order"),
    )
    op.create_index("ix_geografiya_assessments_lesson_key", "geografiya_assessments", ["lesson_key"])
    op.create_table(
        "geografiya_progress",
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id"), primary_key=True),
        sa.Column("lesson_key", sa.String(96), sa.ForeignKey("geografiya_lessons.key"), primary_key=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("best_score_pct", sa.Float, nullable=False),
        sa.Column("attempts", sa.Integer, nullable=False),
        sa.Column("xp_earned", sa.Integer, nullable=False),
    )
    op.create_table(
        "geografiya_answers",
        sa.Column("session_id", sa.String(96), sa.ForeignKey("study_sessions.id"), primary_key=True),
        sa.Column("assessment_key", sa.String(140), sa.ForeignKey("geografiya_assessments.key"), primary_key=True),
        sa.Column("fingerprint", sa.String(64), nullable=False),
        sa.Column("response", sa.JSON, nullable=False),
    )
    _guard("geografiya_progress", "user_id", "direct")
    _guard("geografiya_answers", "session_id", "session")


def downgrade():
    raise RuntimeError("geografiya_tables_hold_learner_progress_drop_requires_review")
