from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from prometheus_client import CONTENT_TYPE_LATEST
from app.data.service import get_snapshot
from app.monitoring.metrics import (REQUESTS, ERRORS, LATENCY, ACTIVE_TRAINS,
                                    ACTIVE_INCIDENTS, metrics_response)
from app.agents.orchestrator import answer_question

app = FastAPI(title="RailAI Control API", version="1.0.0",
              description="Monitorización ferroviaria informativa asistida por IA. No apta para operación o seguridad.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:8501"], allow_methods=["*"], allow_headers=["*"])

class ChatRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1500)

@app.middleware("http")
async def observe_requests(request, call_next):
    import time
    start = time.perf_counter()
    try:
        response = await call_next(request)
        REQUESTS.labels(request.method, request.url.path).inc()
        if response.status_code >= 500:
            ERRORS.inc()
        return response
    except Exception:
        ERRORS.inc()
        raise
    finally:
        LATENCY.observe(time.perf_counter() - start)

@app.get("/health")
def health():
    return {"status": "ok", "service": "railai-control"}

@app.get("/api/network")
def network(refresh: bool = False):
    try:
        snapshot = get_snapshot(force_refresh=refresh)
        ACTIVE_TRAINS.set(len(snapshot["trains"]))
        ACTIVE_INCIDENTS.set(len(snapshot["incidents"]))
        return {
            "source": snapshot["source"], "attribution": snapshot["attribution"],
            "warning": snapshot["warning"], "updated_at": snapshot["updated_at"],
            "trains": [t.model_dump() for t in snapshot["trains"]],
            "incidents": [i.model_dump() for i in snapshot["incidents"]],
            "alerts": snapshot["alerts"]
        }
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"No se pudieron obtener los datos: {exc}")

@app.get("/api/alerts")
def alerts():
    return network()["alerts"]

@app.post("/api/chat")
def chat(payload: ChatRequest):
    try:
        snapshot = get_snapshot()
        return answer_question(payload.question, snapshot)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Error al generar respuesta: {exc}")

@app.get("/metrics")
def metrics():
    body, content_type = metrics_response()
    from fastapi.responses import Response
    return Response(content=body, media_type=content_type)
