"""
Authentication Controller
"""

from sqlalchemy.orm import Session

from app.modules.auth.schemas.auth_request import (
    LoginRequest,
    RegisterRequest,
)
from app.modules.auth.services.auth_service import AuthService


class AuthController:

    @staticmethod
    def register(
        db: Session,
        request: RegisterRequest,
    ):
        service = AuthService(db)

        return service.register(request)

    @staticmethod
    def login(
        db: Session,
        request: LoginRequest,
    ):
        service = AuthService(db)

        return service.login(request)