"""
===========================================================

CloudOps AI

File:
    config.py

Description:
    Loads all application configuration from environment
    variables using Pydantic Settings.

Responsibilities

- Read .env

- Validate settings

- Provide singleton configuration

Author:
    Abishek Arunachalam (Ravana)
===========================================================
"""

from functools import lru_cache
from sqlalchemy.engine import URL
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    """
    Centralized application settings.
    """

    # --------------------------------------------------
    # Application
    # --------------------------------------------------
    APP_NAME: str = "CloudOps AI"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"

    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    SECRET_KEY: str

    # --------------------------------------------------
    # Database
    # --------------------------------------------------
    MYSQL_HOST: str
    MYSQL_PORT: int
    MYSQL_DATABASE: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str

    # --------------------------------------------------
    # Redis
    # --------------------------------------------------
    REDIS_HOST: str
    REDIS_PORT: int

    # --------------------------------------------------
    # SMTP
    # --------------------------------------------------
    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USERNAME: str
    SMTP_PASSWORD: str
    SMTP_FROM_NAME: str
    SMTP_FROM_EMAIL: str

    # --------------------------------------------------
    # AI Providers
    # --------------------------------------------------
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    GEMINI_API_KEY: str = "AQ.Ab8RN6K1ZK_zNgx0bqFszQ6bQBQxfZ61mu01w2lrQcyP3dM6rQ"
    DEFAULT_AI_PROVIDER: str = "openai"
    DEFAULT_MODEL: str = "gpt-4.1-mini"

    # --------------------------------------------------
    # AWS
    # --------------------------------------------------
    AWS_DEFAULT_REGION: str = "ap-south-1"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


    @property
    def database_url(self):
        return URL.create(
            drivername="mysql+pymysql",
            username=self.MYSQL_USER,
            password=self.MYSQL_PASSWORD,
            host=self.MYSQL_HOST,
            port=self.MYSQL_PORT,
            database=self.MYSQL_DATABASE,
        )

@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()