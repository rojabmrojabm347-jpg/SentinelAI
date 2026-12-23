from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_urgent_credential_message():
    response = client.post(
        "/analyze",
        json={"message": "Your account will be blocked. Verify your password immediately."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["risk_level"] in {"High", "Medium", "Low"}
    assert isinstance(body["indicators"], list)
    assert body["limitations"]


def test_reject_too_short_message():
    response = client.post("/analyze", json={"message": "a"})
    assert response.status_code == 422
