"""
===========================================================

CloudOps AI

File:
    database.py

Description:
    Database and Cache maintaining

Responsibilities:

 - SQLAlchemy engine
 - session
 - dependency injection

Author:
    Abishek Arunachalam (Ravana)
===========================================================
"""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, create_engine, String
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker,
)

from app.core.config import settings


engine = create_engine(
    settings.database_url,
    echo=False,
    future=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    __abstract__ = True


class BaseModel(Base):
    """
    Base model inherited by every table.
    """

    __abstract__ = True


    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()