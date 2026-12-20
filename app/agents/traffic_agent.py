def analyze_traffic(snapshot):
    trains = snapshot["trains"]
    delayed = sorted([t for t in trains if t.delay_minutes >= 5],
                     key=lambda t: t.delay_minutes, reverse=True)
    return {"total": len(trains), "delayed": len(delayed),
            "worst": [{"id": t.id, "delay": t.delay_minutes, "route": f"{t.origin} → {t.destination}"} for t in delayed[:10]]}
