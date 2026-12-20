from app.data.anomaly_detector import classify_delay, detect_anomalies
from app.data.schemas import Train

def test_delay_thresholds():
    assert classify_delay(0) == "normal"
    assert classify_delay(5) == "attention"
    assert classify_delay(15) == "high"
    assert classify_delay(30) == "critical"

def test_detect_anomalies_only_non_normal():
    trains = [Train(id="A", delay_minutes=2), Train(id="B", delay_minutes=18)]
    alerts = detect_anomalies(trains)
    assert len(alerts) == 1
    assert alerts[0]["train_id"] == "B"
