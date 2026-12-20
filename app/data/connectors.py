import requests
from app.config import settings

class SourceError(RuntimeError):
    pass

def _get(url, params=None):
    response = requests.get(url, params=params, timeout=settings.request_timeout,
                            headers={"User-Agent": "RailAI-Control/1.0 (academic project)"})
    response.raise_for_status()
    return response.json()

def fetch_trenalia():
    status = _get(f"{settings.trenalia_base_url}/status", {"lang": "es"})
    trains_payload = _get(f"{settings.trenalia_base_url}/trains", {"limit": 500, "lang": "es"})
    alerts_payload = _get(f"{settings.trenalia_base_url}/alerts", {})
    return {"source": "Trenalia", "status": status, "trains": trains_payload,
            "incidents": alerts_payload, "attribution": _attribution(status, trains_payload, alerts_payload)}

def fetch_radar():
    payload = _get(f"{settings.radar_base_url}/fleet", {"type": "all"})
    return {"source": "RadarDeTrenes", "status": {}, "trains": payload,
            "incidents": {}, "attribution": "Datos de RadarDeTrenes (radardetrenes.com)."}

def _attribution(*payloads):
    for item in payloads:
        if isinstance(item, dict) and item.get("attribution"):
            return item["attribution"]
    return "Trenalia (trenalia.org), based on public data from Renfe and ADIF."

def load_raw_data():
    mode = settings.data_mode
    errors = []
    if mode in ("auto", "trenalia"):
        try:
            return fetch_trenalia()
        except Exception as exc:
            errors.append(f"Trenalia: {exc}")
            if mode == "trenalia":
                raise SourceError("; ".join(errors))
    if mode in ("auto", "radar"):
        try:
            return fetch_radar()
        except Exception as exc:
            errors.append(f"RadarDeTrenes: {exc}")
            if mode == "radar":
                raise SourceError("; ".join(errors))
    if mode == "demo":
        from app.data.demo import demo_raw_data
        return demo_raw_data()
    from app.data.demo import demo_raw_data
    data = demo_raw_data()
    data["warning"] = "No se pudo consultar una fuente externa. Se muestran datos DEMO. " + " | ".join(errors)
    return data
