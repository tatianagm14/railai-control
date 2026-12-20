from app.data.schemas import Train

def classify_delay(minutes: int) -> str:
    if minutes >= 30: return "critical"
    if minutes >= 15: return "high"
    if minutes >= 5: return "attention"
    return "normal"

def detect_anomalies(trains: list[Train]) -> list[dict]:
    alerts = []
    for train in trains:
        level = classify_delay(train.delay_minutes)
        if level != "normal":
            alerts.append({
                "id": f"DELAY-{train.id}", "type": "delay", "level": level,
                "title": f"Retraso de {train.delay_minutes} min en {train.id}",
                "description": f"{train.product}: {train.origin} → {train.destination}.",
                "train_id": train.id, "delay_minutes": train.delay_minutes,
                "location": train.next_station or train.origin,
                "estimated": train.estimated,
                "recommendation": "Comprobar la información del operador y el procedimiento aplicable; requiere validación humana."
            })
    return sorted(alerts, key=lambda x: x["delay_minutes"], reverse=True)
