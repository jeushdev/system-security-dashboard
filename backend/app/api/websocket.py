from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.encoders import jsonable_encoder
import asyncio
import hmac
import os
from app.services.alert_service import AlertService
from app.collectors.health import HealthCollector
from app.collectors.ports import PortsCollector
from app.collectors.processes import ProcessesCollector
from app.collectors.connections import ConnectionsCollector
from app.collectors.auth import AuthCollector

router = APIRouter()

DEFAULT_ORIGINS = "http://localhost:8080,http://127.0.0.1:8080,http://localhost:5500,http://127.0.0.1:5500"


def allowed_origins() -> set[str]:
    raw = os.getenv("ALLOWED_ORIGINS", DEFAULT_ORIGINS)
    return {origin.strip() for origin in raw.split(",") if origin.strip()}


async def authorized(websocket: WebSocket) -> bool:
    """Accept the socket only for a known page and, if configured, a valid token."""
    # CORS does not apply to WebSockets, so the Origin must be checked here.
    if websocket.headers.get("origin") not in allowed_origins():
        await websocket.close(code=1008)
        return False
    await websocket.accept()
    token = os.getenv("DASHBOARD_TOKEN")
    if not token:
        return True
    try:
        sent = await asyncio.wait_for(websocket.receive_text(), timeout=5)
    except (asyncio.TimeoutError, WebSocketDisconnect, KeyError):
        sent = ""
    if hmac.compare_digest(sent.encode(), token.encode()):
        return True
    await websocket.close(code=1008)
    return False

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    if not await authorized(websocket):
        return
    health_collector = HealthCollector()
    ports_collector = PortsCollector()
    process_collector = ProcessesCollector()
    connections_collector = ConnectionsCollector()
    auth_collector = AuthCollector()
    alert_engine = AlertService()
    try:
        while True:
            health_stats = health_collector.collect()
            ports_stats = ports_collector.collect()
            proc_stats = process_collector.collect()
            conn_stats = connections_collector.collect()
            auth_stats = auth_collector.collect()
            all_stats = health_stats | ports_stats | proc_stats | conn_stats | auth_stats
            new_alerts = alert_engine.check(all_stats)
            all_stats["alerts"] = jsonable_encoder([alert for alert in new_alerts])
            all_stats["alert_history"] = jsonable_encoder([alert for alert in alert_engine.history])
            await websocket.send_json(all_stats)    
            await asyncio.sleep(2)

    except WebSocketDisconnect:
        pass