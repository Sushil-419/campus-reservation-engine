"""Add priority column to booking_requests

Revision ID: 004
Revises: 003
Create Date: 2026-11-20

Priority levels:
  1 = Normal       (default – general use)
  2 = Academic     (exams, lectures, seminars)
  3 = Emergency    (urgent / institute-mandated events)
  4 = Placement    (placement drives, company visits, interviews) ★ HIGHEST

Placement gets the highest priority because classrooms/labs needed for
placement activities must be allocated before anything else.

Higher number = higher priority.
Admins/HODs see the queue sorted by priority DESC, then created_at ASC so
Placement requests always bubble to the very top of the review queue.
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '004'
down_revision: Union[str, None] = '003'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add priority column with default 1 (Normal), constrained 1-4
    op.add_column(
        'booking_requests',
        sa.Column(
            'priority',
            sa.Integer(),
            nullable=False,
            server_default='1',
        )
    )
    op.create_check_constraint(
        'ck_booking_requests_priority',
        'booking_requests',
        'priority BETWEEN 1 AND 4',
    )
    # Index to speed up ORDER BY priority DESC, created_at ASC queries
    op.create_index(
        'ix_booking_requests_priority',
        'booking_requests',
        ['priority'],
    )


def downgrade() -> None:
    op.drop_index('ix_booking_requests_priority', table_name='booking_requests')
    op.drop_constraint('ck_booking_requests_priority', 'booking_requests', type_='check')
    op.drop_column('booking_requests', 'priority')
