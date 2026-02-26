"""Basic API tests for demo CI validation."""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_shelters_endpoint_has_data():
    response = client.get("/shelters")
    body = response.json()
    assert response.status_code == 200
    assert body["count"] >= 1


def test_request_help_creates_sms_log():
    payload = {"name": "Asha", "pincode": "560100"}
    response = client.post("/request-help", json=payload)
    assert response.status_code == 200
    assert response.json()["sms_status"] == "simulated"

    logs_response = client.get("/sms-logs")
    assert logs_response.status_code == 200
    assert logs_response.json()["count"] >= 1
