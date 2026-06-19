"""
===========================================================

CloudOps AI

File:
    constants.py

Description:
   Instead of raise Exception(...) maintain proper error response

Responsibilities:

    - ValidationException

    - PermissionException

    - AWSException

    - AIException

    - ToolException

Author:
    Abishek Arunachalam (Ravana)
===========================================================
"""

import traceback

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.logger import logger


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request,
        exc: Exception,
    ):

        logger.error(
            "\n%s",
            traceback.format_exc(),
        )

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": str(exc),
            },
        )