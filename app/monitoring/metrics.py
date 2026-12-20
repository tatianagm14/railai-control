from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

REQUESTS = Counter("railai_api_requests_total", "Peticiones HTTP", ["method", "endpoint"])
ERRORS = Counter("railai_api_errors_total", "Errores HTTP")
LATENCY = Histogram("railai_api_latency_seconds", "Latencia HTTP")
LLM_TOKENS = Counter("railai_llm_tokens_total", "Tokens comunicados por el proveedor", ["kind"])
RAG_QUERIES = Counter("railai_rag_queries_total", "Consultas RAG")
ACTIVE_TRAINS = Gauge("railai_active_trains_total", "Trenes procesados en el último snapshot")
ACTIVE_INCIDENTS = Gauge("railai_active_incidents_total", "Incidencias fuente en el último snapshot")

def metrics_response():
    return generate_latest(), CONTENT_TYPE_LATEST
