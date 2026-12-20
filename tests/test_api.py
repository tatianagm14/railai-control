from fastapi.testclient import TestClient
from app.backend.api import app
import app.backend.api as api_module

def test_health():
    client = TestClient(app)
    assert client.get("/health").json()["status"] == "ok"

def test_network(monkeypatch):
    from app.data.demo import demo_raw_data
    from app.data.processor import process_payload
    from app.data.anomaly_detector import detect_anomalies
    def fake_snapshot(force_refresh=False):
        data = process_payload(demo_raw_data())
        data["alerts"] = detect_anomalies(data["trains"])
        return data
    monkeypatch.setattr(api_module, "get_snapshot", fake_snapshot)
    client = TestClient(app)
    response = client.get("/api/network")
    assert response.status_code == 200
    assert response.json()["source"] == "DEMO"
