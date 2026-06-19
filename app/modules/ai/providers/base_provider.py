"""
=========================================================
CloudOps AI

Base AI Provider

Every AI provider must implement this interface.

=========================================================
"""

from abc import ABC, abstractmethod


class BaseAIProvider(ABC):

    @abstractmethod
    async def chat(
        self,
        message: str,
        system_prompt: str | None = None,
    ):
        """
        Generate AI response.
        """
        pass

    @abstractmethod
    async def stream_chat(
        self,
        message: str,
        system_prompt: str | None = None,
    ):
        """
        Streaming response.
        """
        pass

    @abstractmethod
    def available_models(self):
        """
        Return supported models.
        """
        pass