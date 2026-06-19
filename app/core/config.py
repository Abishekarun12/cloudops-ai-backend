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

from app.core.config import settings

print(settings.APP_NAME)
print(settings.MYSQL_DATABASE)