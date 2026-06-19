from app.modules.ai.providers.base_provider import BaseAIProvider


class AnthropicProvider(BaseAIProvider):

    async def chat(self, *args, **kwargs):
        raise NotImplementedError("Anthropic provider is not implemented yet.")

    async def stream_chat(self, *args, **kwargs):
        raise NotImplementedError

    def available_models(self):
        return []