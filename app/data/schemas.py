from pydantic import BaseModel, Field
from typing import Optional

class Train(BaseModel):
    id: str
    code: str = ""
    product: str = "Tren"
    operator: str = "Desconocido"
    origin: str = "Origen no disponible"
    destination: str = "Destino no disponible"
    next_station: str = ""
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    delay_minutes: int = 0
    observed_at: str = ""
    estimated: bool = False

class Incident(BaseModel):
    id: str
    title: str
    description: str = ""
    location: str = "Ubicación no disponible"
    severity: str = "unknown"
    source: str = "desconocida"
