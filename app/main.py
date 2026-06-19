from fastapi import FastAPI
import os
from dotenv import load_dotenv
from app.modules.auth.routers.auth_router import router as auth_router
from app.modules.ai.routers.ai_router import router as ai_router
from app.core.exceptions import register_exception_handlers


app = FastAPI()
register_exception_handlers(app)

load_dotenv()

print(os.getenv("GEMINI_API_KEY"))  # Debug

@app.get("/")
def home():
    return {"message": "CloudOps AI"}


app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Authentication"],
)
app.include_router(ai_router)