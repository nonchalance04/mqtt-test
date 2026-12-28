from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.core.lifespan import lifespan

app = FastAPI(
    title="MQTT Irrigation API",
    description="Backend API for MQTT-based irrigation monitoring",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(health_router)

@app.get("/")
async def root():
    return {
        "message": "MQTT Irrigation API is running"
    }