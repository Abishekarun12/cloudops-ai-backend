"""
Authentication request schemas.
"""

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    """
    User registration request.
    """

    name: str = Field(
        min_length=3,
        max_length=100,
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=100,
    )

    model_config = ConfigDict(
        from_attributes=True
    )


class LoginRequest(BaseModel):
    """
    Login request.
    """

    email: EmailStr

    password: str

    model_config = ConfigDict(
        from_attributes=True
    )