"""
=========================================================
CloudOps AI

AI Controller

=========================================================
"""

import traceback

from app.core.logger import logger
from app.modules.ai.schemas.ai_request import ChatRequest
from app.modules.ai.schemas.ai_response import ChatResponse
from app.modules.ai.services.ai_service import AIService


class AIController:

    def __init__(self):
        self.service = AIService()

    async def chat(self, request: ChatRequest):

        logger.info("=" * 80)
        logger.info("AI CHAT REQUEST RECEIVED")
        logger.info(f"Provider : {request.provider}")
        logger.info(f"Model    : {request.model}")
        logger.info(f"Message  : {request.message}")
        logger.info("=" * 80)

        try:

            response = await self.service.chat(
                provider=request.provider,
                model=request.model,
                message=request.message,
                system_prompt=request.system_prompt,
            )

            logger.info("=" * 80)
            logger.info("AI RESPONSE")
            logger.info(type(response))
            logger.info(response)
            logger.info("=" * 80)

            return ChatResponse(
                provider=request.provider,
                model=request.model,
                response=response,
            )

        except Exception as e:

            logger.error("=" * 80)
            logger.error("AI CONTROLLER ERROR")
            logger.error(str(e))
            logger.error(traceback.format_exc())
            logger.error("=" * 80)

            raise