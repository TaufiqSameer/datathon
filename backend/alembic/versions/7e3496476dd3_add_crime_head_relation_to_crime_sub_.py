"""add crime head relation to crime sub head

Revision ID: 7e3496476dd3
Revises: 5a134e4c6a29
Create Date: 2026-08-08 20:05:08.864033

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7e3496476dd3'
down_revision: Union[str, Sequence[str], None] = '5a134e4c6a29'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("crime_sub_head") as batch_op:

        batch_op.add_column(
            sa.Column(
                "crime_head_id",
                sa.Integer(),
                nullable=True
            )
        )

        batch_op.create_foreign_key(
            "fk_crime_sub_head_crime_head",
            "crime_head",
            ["crime_head_id"],
            ["id"]
        )


def downgrade():
    with op.batch_alter_table("crime_sub_head") as batch_op:
        batch_op.drop_constraint(
            "fk_crime_sub_head_crime_head",
            type_="foreignkey"
        )

        batch_op.drop_column("crime_head_id")