from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
from app.collectors.health import HealthCollector

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            health = HealthCollector()
            health_stats = health.collect()
            await websocket.send_json(health_stats)
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        pass