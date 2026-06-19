from pydantic import BaseModel

class ChatResponse(BaseModel):
    provider: str
    model: str
    response: str