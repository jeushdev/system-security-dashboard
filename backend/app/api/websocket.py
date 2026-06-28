from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.encoders import jsonable_encoder
import asyncio
from app.services.alert_service import AlertService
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