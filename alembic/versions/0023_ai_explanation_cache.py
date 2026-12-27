"""Shared cache for non-personalized reviewed-lesson AI explanations.

Additive only: a regenerable derived-data table, no learner rows. The cache
key binds provider, model, lesson, normalized question and evidence
fingerprint; raw_response is re-validated by the provider on every read.
"""

from alembic import op
import sqlalchemy as sa


revision = "0023_ai_explanation_cache"
down_revision = "0022_ona_tili_curriculum"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "ai_explanation_cache",
        sa.Column("cache_key", sa.String(64), primary_key=True),
        sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("model", sa.String(120), nullable=False),
        sa.Column("raw_response", sa.Text, nullable=False),
        sa.Column("hits", sa.Integer, nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now(), nullable=False),
        sa.Column("last_hit_at", sa.DateTime(timezone=True), nullable=True),
    )


def downgrade():
    # Derived cache data only; dropping it loses nothing but saved calls.
    op.drop_table("ai_explanation_cache")
