"""Add location and avatar_url to users

Revision ID: add_profile_fields
Revises: 
Create Date: 2025-11-15 04:45:00

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'add_profile_fields'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add location and avatar_url to users_consumer
    op.add_column('users_consumer', sa.Column('location', sa.String(), nullable=True))
    op.add_column('users_consumer', sa.Column('avatar_url', sa.String(), nullable=True))
    
    # Add location and avatar_url to users_business
    op.add_column('users_business', sa.Column('location', sa.String(), nullable=True))
    op.add_column('users_business', sa.Column('avatar_url', sa.String(), nullable=True))


def downgrade() -> None:
    # Remove location and avatar_url from users_consumer
    op.drop_column('users_consumer', 'avatar_url')
    op.drop_column('users_consumer', 'location')
    
    # Remove location and avatar_url from users_business
    op.drop_column('users_business', 'avatar_url')
    op.drop_column('users_business', 'location')
