from fastapi import FastAPI
from app.api.context import router as context_router
from app.api.health import router as health_router
from app.api.metadata import router as metadata_router
from app.api.reply import router as reply_router
from app.api.tick import router as tick_router
app = FastAPI(
    title="Vera AI Message Engine",
    version="1.0.0",
    description="Deterministic AI Message Engine for magicpin"
)

app.include_router(health_router, prefix="/v1")
app.include_router(metadata_router, prefix="/v1")
app.include_router(
    context_router,
    prefix="/v1"
)
app.include_router(
    reply_router,
    prefix="/v1"
)
app.include_router(
    tick_router,
    prefix="/v1"
)
@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Welcome to Vera AI Message Engine"
    }