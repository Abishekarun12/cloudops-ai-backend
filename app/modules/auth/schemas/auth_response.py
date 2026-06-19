"""
Authentication response schemas.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class UserResponse(BaseModel):

    id: str

    name: str

    email: EmailStr

    is_active: bool

    is_verified: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


class LoginResponse(BaseModel):

    access_token: str

    token_type: str = "Bearer"