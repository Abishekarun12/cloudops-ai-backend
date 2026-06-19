"""
==========================================================
CloudOps AI

User Repository

Handles all database operations related to users.

==========================================================
"""

from typing import Optional

from sqlalchemy.orm import Session

from app.modules.auth.models.user import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        """
        Create a new user.
        """
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_by_email(self, email: str) -> Optional[User]:
        """
        Find user by email.
        """
        return (
            self.db.query(User)
            .filter(User.email == email)
            .first()
        )

    def get_by_id(self, user_id: str) -> Optional[User]:
        """
        Find user by id.
        """
        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def update(self, user: User) -> User:
        """
        Update user.
        """
        self.db.commit()
        self.db.refresh(user)
        return user

    def delete(self, user: User):
        """
        Delete user.
        """
        self.db.delete(user)
        self.db.commit()