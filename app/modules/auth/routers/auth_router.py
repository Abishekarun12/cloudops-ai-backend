"""
Authentication Router
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.auth.controllers.auth_controller import (
    AuthController,
)

from app.modules.auth.schemas.auth_request import (
    LoginRequest,
    RegisterRequest,
)

router = APIRouter()


@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):

    return AuthController.register(
        db,
        request,
    )


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):

    return AuthController.login(
        db,
        request,
    )