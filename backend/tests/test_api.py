import sys
sys.path.insert(0, "backend")
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_command_explanation_does_not_execute():
    data = client.post("/api/explain", json={"command": "chmod -R 777"}).json()
    assert data["risk"] == "BLOCKED"
    assert "recursively" in data["meaning"]
