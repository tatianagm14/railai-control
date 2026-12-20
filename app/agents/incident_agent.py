def analyze_incidents(snapshot):
    source_incidents = [i.model_dump() for i in snapshot["incidents"]]
    alerts = snapshot["alerts"]
    return {"incidents": source_incidents, "delay_alerts": alerts,
            "potential_multi_service": [a for a in alerts if a["delay_minutes"] >= 15]}
