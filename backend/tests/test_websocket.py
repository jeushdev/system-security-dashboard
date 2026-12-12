import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from main import app

client = TestClient(app)
GOOD = {"origin": "http://localhost:8080"}


@pytest.mark.parametrize("headers", [{}, {"origin": "https://evil.example"}])
def test_unknown_origin_rejected(headers):
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect("/ws", headers=headers) as ws:
            ws.receive_json()


def test_known_origin_streams_stats(monkeypatch):
    monkeypatch.delenv("DASHBOARD_TOKEN", raising=False)
    with client.websocket_connect("/ws", headers=GOOD) as ws:
        assert "cpu_percent" in ws.receive_json()


def test_token_required_when_set(monkeypatch):
    monkeypatch.setenv("DASHBOARD_TOKEN", "test-only")
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect("/ws", headers=GOOD) as ws:
            ws.send_text("wrong")
            ws.receive_json()
    with client.websocket_connect("/ws", headers=GOOD) as ws:
        ws.send_text("test-only")
        assert "cpu_percent" in ws.receive_json()
