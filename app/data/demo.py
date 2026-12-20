from datetime import datetime, timezone

def demo_raw_data():
    now = datetime.now(timezone.utc).isoformat()
    trains = [
        {"id":"AVE-03082","trainCode":"03082","productName":"AVE","operator":"Renfe","originName":"Madrid-Puerta de Atocha","destinationName":"Barcelona-Sants","nextStationName":"Zaragoza-Delicias","latitude":40.42,"longitude":-3.70,"delayMinutes":4,"timestamp":now},
        {"id":"ALV-04123","trainCode":"04123","productName":"Alvia","operator":"Renfe","originName":"Madrid-Chamartín","destinationName":"A Coruña","nextStationName":"Valladolid","latitude":41.65,"longitude":-4.72,"delayMinutes":18,"timestamp":now},
        {"id":"AV-05173","trainCode":"05173","productName":"AVE","operator":"Renfe","originName":"Barcelona-Sants","destinationName":"Sevilla-Santa Justa","nextStationName":"Zaragoza","latitude":41.39,"longitude":2.17,"delayMinutes":34,"timestamp":now},
        {"id":"MD-18021","trainCode":"18021","productName":"Media Distancia","operator":"Renfe","originName":"Valencia","destinationName":"Alicante","nextStationName":"Xàtiva","latitude":39.47,"longitude":-0.38,"delayMinutes":9,"timestamp":now},
        {"id":"IRY-06012","trainCode":"06012","productName":"Iryo","operator":"Iryo","originName":"Madrid","destinationName":"Málaga","nextStationName":"Córdoba","latitude":37.89,"longitude":-4.78,"delayMinutes":2,"timestamp":now},
        {"id":"OU-07044","trainCode":"07044","productName":"Ouigo","operator":"Ouigo","originName":"Madrid","destinationName":"Valencia","nextStationName":"Cuenca","latitude":39.86,"longitude":-4.02,"delayMinutes":27,"timestamp":now}
    ]
    incidents = [
        {"id":"DEMO-INC-01","title":"Limitación temporal de velocidad (DEMO)","description":"Incidencia de demostración para validar el panel; no corresponde a un aviso real.","location":"Corredor Valladolid–Burgos","severity":"medium","source":"DEMO"},
        {"id":"DEMO-INC-02","title":"Aviso de infraestructura (DEMO)","description":"Evento ficticio sin efecto operativo real.","location":"Entorno de Zaragoza","severity":"low","source":"DEMO"}
    ]
    return {"source":"DEMO","status":{"updatedAt":now},"trains":{"trains":trains,"count":len(trains)},
            "incidents":{"alerts":incidents},"attribution":"Datos sintéticos de demostración. No representan el estado real de la red.",
            "warning":"Modo DEMO: datos sintéticos, no utilizar para decisiones reales."}
