"""Added role enum to user

Revision ID: 213612038015
Revises: ce1e5b7d4e17
Create Date: 2025-08-26 19:03:58.863649

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '213612038015'
down_revision: Union[str, Sequence[str], None] = 'ce1e5b7d4e17'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
