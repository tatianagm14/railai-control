from app.data.schemas import Train, Incident

def _first(d, *keys, default=None):
    for key in keys:
        value = d.get(key) if isinstance(d, dict) else None
        if value is not None:
            return value
    return default

def _items(payload, keys):
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in keys:
            value = payload.get(key)
            if isinstance(value, list):
                return value
    return []

def normalize_train(item):
    pos = item.get("position") or {}
    lat = _first(item, "latitude", "lat", default=_first(pos, "latitude", "lat"))
    lon = _first(item, "longitude", "lon", "lng", default=_first(pos, "longitude", "lon", "lng"))
    try:
        lat = float(lat) if lat is not None else None
        lon = float(lon) if lon is not None else None
    except (TypeError, ValueError):
        lat, lon = None, None
    delay = _first(item, "delayMinutes", "delay_minutes", "delay", "delayMin", default=0)
    try:
        delay = int(float(delay or 0))
    except (TypeError, ValueError):
        delay = 0
    return Train(
        id=str(_first(item, "id", "trainId", "trainCode", "code", default="unknown")),
        code=str(_first(item, "trainCode", "code", "number", default="")),
        product=str(_first(item, "productName", "product", "type", "group", default="Tren")),
        operator=str(_first(item, "operator", "company", "agency", default="Desconocido")),
        origin=str(_first(item, "originName", "origin", "from", default="Origen no disponible")),
        destination=str(_first(item, "destinationName", "destination", "to", default="Destino no disponible")),
        next_station=str(_first(item, "nextStationName", "nextStation", "next_station", default="")),
        latitude=lat, longitude=lon, delay_minutes=delay,
        observed_at=str(_first(item, "timestamp", "updatedAt", "observedAt", default="")),
        estimated=bool(item.get("estimated", False))
    )

def normalize_incident(item, index=0):
    return Incident(
        id=str(_first(item, "id", "code", default=f"INC-{index+1}")),
        title=str(_first(item, "title", "name", "type", default="Incidencia sin título")),
        description=str(_first(item, "description", "message", "text", default="")),
        location=str(_first(item, "location", "station", "line", "route", default="Ubicación no disponible")),
        severity=str(_first(item, "severity", "level", default="unknown")),
        source=str(_first(item, "source", "agency", default="API"))
    )

def process_payload(raw):
    train_items = _items(raw.get("trains", {}), ("trains", "items", "results", "fleet"))
    incident_items = _items(raw.get("incidents", {}), ("alerts", "incidents", "items", "results"))
    trains = [normalize_train(x) for x in train_items if isinstance(x, dict)]
    incidents = [normalize_incident(x, i) for i, x in enumerate(incident_items) if isinstance(x, dict)]
    return {"source": raw.get("source", "unknown"), "attribution": raw.get("attribution", ""),
            "warning": raw.get("warning", ""), "trains": trains, "incidents": incidents,
            "updated_at": str(_first(raw.get("status", {}), "updatedAt", "timestamp", default=""))}
