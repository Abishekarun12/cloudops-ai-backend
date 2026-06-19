"""
=========================================================
CloudOps AI

Gemini Provider

Responsibilities
----------------
- Connect to Gemini API
- Send prompt
- Return raw Gemini response

NOTE:
This provider NEVER executes tools.
Tool execution is handled by AgentService.
=========================================================
"""

import asyncio
import os

from google import genai
from google.genai.types import GenerateContentConfig


class GeminiProvider:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing.")

        self.client = genai.Client(
            api_key=api_key,
        )

    async def chat(
        self,
        message: str,
        model: str,
        system_prompt: str | None = None,
        tools=None,
        contents=None,
    ):
        """
        Send request to Gemini.

        Returns the RAW Gemini response.

        Tool execution is NOT handled here.
        """

        config = GenerateContentConfig(
            system_instruction=system_prompt,
            tools=tools,
        )

        response = await asyncio.to_thread(
            self.client.models.generate_content,
            model=model,
            contents=contents or message,
            config=config,
        )

        return response

    async def stream_chat(self, *args, **kwargs):
        raise NotImplementedError()

    def available_models(self):

        return [
            "gemini-2.5-flash",
            "gemini-2.5-pro",
        ]