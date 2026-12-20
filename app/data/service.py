from functools import lru_cache
from app.data.connectors import load_raw_data
from app.data.processor import process_payload
from app.data.anomaly_detector import detect_anomalies

@lru_cache(maxsize=1)
def _cached_snapshot():
    raw = load_raw_data()
    data = process_payload(raw)
    data["alerts"] = detect_anomalies(data["trains"])
    data["raw_status"] = raw.get("status", {})
    return data

def get_snapshot(force_refresh=False):
    if force_refresh:
        _cached_snapshot.cache_clear()
    return _cached_snapshot()

def clear_snapshot_cache():
    _cached_snapshot.cache_clear()
