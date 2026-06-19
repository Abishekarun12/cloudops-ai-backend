from pydantic import BaseModel


class ChatRequest(BaseModel):

    provider: str

    model: str

    message: str

    system_prompt: str | None = None