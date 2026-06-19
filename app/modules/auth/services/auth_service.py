"""
Authentication Service
"""

from datetime import datetime

from sqlalchemy.orm import Session

from app.modules.auth.models.user import User
from app.modules.auth.repositories.user_repository import UserRepository
from app.modules.auth.schemas.auth_request import (
    RegisterRequest,
    LoginRequest,
)
from app.modules.auth.utils.password import (
    hash_password,
    verify_password,
)
from app.modules.auth.services.jwt_service import JWTService


class AuthService:

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def register(self, request: RegisterRequest):

        user = self.repository.get_by_email(request.email)

        if user:
            raise ValueError("Email already exists.")

        user = User(
            name=request.name,
            email=request.email,
            password=hash_password(request.password),
        )

        return self.repository.create(user)

    def login(self, request: LoginRequest):

        user = self.repository.get_by_email(request.email)

        if not user:
            raise ValueError("Invalid credentials.")

        if not verify_password(
            request.password,
            user.password,
        ):
            raise ValueError("Invalid credentials.")

        user.last_login_at = datetime.utcnow()

        self.repository.update(user)

        token = JWTService.create_access_token(user.id)

        return {
            "access_token": token,
            "token_type": "Bearer",
        }