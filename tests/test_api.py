from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_is_public_and_sanitized():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_provider_status_never_returns_secret():
    response = client.get("/v1/providers")
    assert response.status_code == 200
    data = response.json()
    assert data["api_key_exposed"] is False
    assert "api_key" not in data

def test_task_demo_or_live_has_trace_id():
    response = client.post("/v1/tasks", json={"task": "Organize estes passos"})
    assert response.status_code == 200
    data = response.json()
    assert data["request_id"]
    assert data["mode"] in ("demo", "live")
    assert data["output"]
