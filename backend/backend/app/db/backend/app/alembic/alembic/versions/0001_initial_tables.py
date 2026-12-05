
from alembic import op
import sqlalchemy as sa


# Migration identification
revision = "0001_initial_tables"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():

    # 1. User accounts
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("full_name", sa.String(150), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=True),
        sa.Column("is_verified", sa.Boolean(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP")
        ),
    )

    op.create_index(
        "ix_users_email",
        "users",
        ["email"],
        unique=True
    )

    # 2. Verification records
    op.create_table(
        "verification_records",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("verification_type", sa.String(100), nullable=False),
        sa.Column("status", sa.String(50), nullable=True),
        sa.Column("reference", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP")
        ),
    )

    op.create_index(
        "ix_verification_records_user_id",
        "verification_records",
        ["user_id"]
    )

    # 3. Intelligence records
    op.create_table(
        "intelligence_records",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("record_type", sa.String(100), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("status", sa.String(50), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP")
        ),
    )


def downgrade():

    op.drop_table("intelligence_records")

    op.drop_index(
        "ix_verification_records_user_id",
        table_name="verification_records"
    )
    op.drop_table("verification_records")

    op.drop_index(
        "ix_users_email",
        table_name="users"
    )
    op.drop_table("users")
