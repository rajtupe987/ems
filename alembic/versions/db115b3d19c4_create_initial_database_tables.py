
"""create initial database tables

Revision ID: db115b3d19c4
Revises:
Create Date: 2027-01-01 23:30:01.868663
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "db115b3d19c4"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create all seven database tables."""

    # 1. Departments
    op.create_table(
        "departments",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )

    # 2. Designations
    op.create_table(
        "designations",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )

    # 3. Employment types
    op.create_table(
        "employment_types",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(50), nullable=False),
        sa.Column("description", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )

    # 4. Employment statuses
    op.create_table(
        "employment_statuses",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(50), nullable=False),
        sa.Column("description", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )

    # 5. User roles
    op.create_table(
        "user_roles",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(50), nullable=False),
        sa.Column("description", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    # 6. Employees
    # User-related foreign keys are added after users is created.
    op.create_table(
        "employees",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("first_name", sa.String(100), nullable=False),
        sa.Column("last_name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("phone", sa.String(20), nullable=True),
        sa.Column("date_of_birth", sa.Date(), nullable=True),
        sa.Column("gender", sa.String(30), nullable=True),
        sa.Column("address", sa.Text(), nullable=True),
        sa.Column("department_id", sa.BigInteger(), nullable=False),
        sa.Column("designation_id", sa.BigInteger(), nullable=False),
        sa.Column("employment_type_id", sa.BigInteger(), nullable=False),
        sa.Column("employment_status_id", sa.BigInteger(), nullable=False),
        sa.Column("date_of_joining", sa.Date(), nullable=False),
        sa.Column("created_by", sa.BigInteger(), nullable=True),
        sa.Column("updated_by", sa.BigInteger(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["department_id"], ["departments.id"]
        ),
        sa.ForeignKeyConstraint(
            ["designation_id"], ["designations.id"]
        ),
        sa.ForeignKeyConstraint(
            ["employment_type_id"], ["employment_types.id"]
        ),
        sa.ForeignKeyConstraint(
            ["employment_status_id"], ["employment_statuses.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )

    # 7. Users
    # employees already exists, so employee_id can reference it.
    op.create_table(
        "users",
        sa.Column("id", sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column("employee_id", sa.BigInteger(), nullable=True),
        sa.Column("role_id", sa.BigInteger(), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column(
            "account_status",
            sa.Enum(
                "ACTIVE",
                "INACTIVE",
                "LOCKED",
                name="account_status_enum",
            ),
            nullable=False,
        ),
        sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["employee_id"], ["employees.id"]
        ),
        sa.ForeignKeyConstraint(
            ["role_id"], ["user_roles.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )

    # Add the remaining circular foreign keys now that both
    # employees and users tables exist.

    op.create_foreign_key(
        "fk_employees_created_by_users",
        "employees",
        "users",
        ["created_by"],
        ["id"],
    )

    op.create_foreign_key(
        "fk_employees_updated_by_users",
        "employees",
        "users",
        ["updated_by"],
        ["id"],
    )


def downgrade() -> None:
    """Drop all seven database tables."""

    # Remove circular foreign keys first.
    op.drop_constraint(
        "fk_employees_updated_by_users",
        "employees",
        type_="foreignkey",
    )

    op.drop_constraint(
        "fk_employees_created_by_users",
        "employees",
        type_="foreignkey",
    )

    # Drop tables in reverse dependency order.
    op.drop_table("users")
    op.drop_table("employees")
    op.drop_table("user_roles")
    op.drop_table("employment_statuses")
    op.drop_table("employment_types")
    op.drop_table("designations")
    op.drop_table("departments")
