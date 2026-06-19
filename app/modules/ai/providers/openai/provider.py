"""
=========================================================
CloudOps AI

OpenAI Provider

=========================================================
"""

from openai import AsyncOpenAI

from app.core.config import settings
from app.modules.ai.providers.base_provider import BaseAIProvider
from app.modules.ai.providers.openai.models import OPENAI_MODELS


class OpenAIProvider(BaseAIProvider):

    def __init__(self):

        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY
        )

    async def chat(
        self,
        message: str,
        system_prompt: str | None = None,
        model: str = "gpt-4.1-mini",
    ) -> str:

        messages = []

        if system_prompt:
            messages.append(
                {
                    "role": "system",
                    "content": system_prompt,
                }
            )

        messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

        response = await self.client.chat.completions.create(
            model=model,
            messages=messages,
        )

        return response.choices[0].message.content

    async def stream_chat(
        self,
        message: str,
        system_prompt: str | None = None,
    ):
        raise NotImplementedError

    def available_models(self):

        return OPENAI_MODELS