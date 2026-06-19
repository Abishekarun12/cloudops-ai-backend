"""
JWT Service
"""

from datetime import datetime, timedelta, UTC

from jose import jwt

from app.core.config import settings

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24


class JWTService:

    @staticmethod
    def create_access_token(user_id: str):

        expire = datetime.now(UTC) + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

        payload = {
            "sub": user_id,
            "exp": expire,
        }

        return jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=ALGORITHM,
        )

    @staticmethod
    def decode_token(token: str):

        return jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[ALGORITHM],
        )