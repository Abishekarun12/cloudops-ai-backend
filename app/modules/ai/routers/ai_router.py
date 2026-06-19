from fastapi import APIRouter

from app.modules.ai.controllers.ai_controller import AIController
from app.modules.ai.schemas.ai_request import ChatRequest
from app.modules.ai.schemas.ai_response import ChatResponse

router = APIRouter(
    prefix="/api/v1/ai",
    tags=["AI"],
)

controller = AIController()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(request: ChatRequest):

    return await controller.chat(request)