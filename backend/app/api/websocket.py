from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
from app.collectors.health import HealthCollector
from app.collectors.ports import PortsCollector
from app.collectors.processes import ProcessesCollector

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    ports_collector = PortsCollector()
    process_collector = ProcessesCollector()
    health = HealthCollector()
    try:
        while True:
            health_stats = health.collect()
            ports_stats = ports_collector.collect()
            proc_stats = process_collector.collect()
            await websocket.send_json(health_stats | ports_stats | proc_stats)
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        pass