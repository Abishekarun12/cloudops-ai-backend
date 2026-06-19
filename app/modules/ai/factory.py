"""
AI Provider Factory
"""

from app.modules.ai.providers.openai.provider import OpenAIProvider
from app.modules.ai.providers.gemini.provider import GeminiProvider
from app.modules.ai.providers.anthropic.provider import AnthropicProvider


class AIProviderFactory:
    @staticmethod
    def get_provider(provider: str):
        if provider == "openai":
            return OpenAIProvider()
        if provider == "anthropic":
            return AnthropicProvider()
        if provider == "gemini":
            return GeminiProvider()

        raise ValueError(f"Unsupported provider: {provider}")