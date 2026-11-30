from fastapi import FastAPI, APIRouter
from client import router as client_router
from config import settings

router = APIRouter()

app = FastAPI(
    title="Claude API Foundation",
    description="A FastAPI application that interacts with the Claude API.",
    version="1.0.0",
)



app.include_router(client_router,prefix="/api", tags=["API"])


app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/check-config")
async def check_config():
    return {
        "api_key_loaded": bool(settings.api_key),
        "model": settings.model,
        "base_url": settings.base_url,
        "max_tokens": settings.max_tokens

        
    }