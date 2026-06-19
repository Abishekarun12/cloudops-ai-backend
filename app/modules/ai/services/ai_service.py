"""
=========================================================
CloudOps AI

AI Service

=========================================================
"""

import traceback

from app.core.logger import logger
from app.modules.agent.services.agent_service import AgentService


class AIService:

    def __init__(self):
        self.agent = AgentService()

    async def chat(
        self,
        provider: str,
        model: str,
        message: str,
        system_prompt: str | None = None,
    ):

        logger.info("=" * 80)
        logger.info("ENTER AI SERVICE")

        try:

            response = await self.agent.chat(
                provider=provider,
                model=model,
                message=message,
                system_prompt=system_prompt,
            )

            logger.info("=" * 80)
            logger.info(f"AI SERVICE RETURN TYPE : {type(response)}")
            logger.info(f"AI SERVICE RETURN VALUE : {response}")
            logger.info("=" * 80)

            return response

        except Exception:
            logger.error(traceback.format_exc())
            raise