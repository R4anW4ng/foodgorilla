"""Smoke tests — gives the Jenkins 'Unit Tests' stage something real to run
from day one. Each member adds their feature's tests under backend/tests/.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_reports_running():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"
