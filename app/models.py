"""
Import all SQLAlchemy models here.

Alembic imports this file so that Base.metadata
contains every model in the application.
"""

from app.modules.auth.models.user import User

# Future
# from app.modules.aws.models.aws_account import AwsAccount
# from app.modules.chat.models.chat_session import ChatSession