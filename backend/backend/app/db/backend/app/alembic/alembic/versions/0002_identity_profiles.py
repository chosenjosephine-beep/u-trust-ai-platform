from alembic import op
import sqlalchemy as sa


# Migration identification
revision = "0002_identity_profiles"
down_revision = "0001_initial_tables"
branch_labels = None
depends_on = None


def upgrade():

    op.create_table(
        "identity_profiles",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True
        ),

        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=False,
            unique=True
        ),

        sa.Column(
            "phone_number",
            sa.String(30),
            nullable=True
        ),

        sa.Column(
            "country",
            sa.String(100),
            nullable=True
        ),

        sa.Column(
            "verification_status",
            sa.String(50),
            nullable=False,
            server_default="not_started"
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP")
        )
    )


def downgrade():

    op.drop_table("identity_profiles")