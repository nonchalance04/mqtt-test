from contextlib import asynccontextmanager

from fastapi import FastAPI 

from app.modules.mqtt.client import (
    connect_mqtt,
    disconnect_mqtt 
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("[APP] Starting application")

    connect_mqtt()

    try:
        yield
    finally:
        disconnect_mqtt()
        print("[APP] Application stopped")