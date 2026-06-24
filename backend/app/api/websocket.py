from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
from app.collectors.health import HealthCollector
from app.collectors.ports import PortsCollector
from app.collectors.processes import ProcessesCollector
from app.collectors.connections import ConnectionsCollector
from app.collectors.auth import AuthCollector

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    health_collector = HealthCollector()
    ports_collector = PortsCollector()
    process_collector = ProcessesCollector()
    connections_collector = ConnectionsCollector()
    auth_collector = AuthCollector()
    try:
        while True:
            health_stats = health_collector.collect()
            ports_stats = ports_collector.collect()
            proc_stats = process_collector.collect()
            conn_stats = connections_collector.collect()
            auth_stats = auth_collector.collect()
            await websocket.send_json(health_stats | ports_stats | proc_stats | conn_stats | auth_stats)
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        pass