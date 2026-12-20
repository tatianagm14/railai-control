# RailAI Control

Centro de control ferroviario asistido por IA para monitorización informativa de la red española. Proyecto académico: no es un sistema de seguridad ni debe utilizarse para decisiones operativas reales.

## Características
- Conectores para Trenalia y RadarDeTrenes.
- Normalización de datos y modo demo offline.
- Detección explicable de retrasos.
- API FastAPI y dashboard Streamlit con mapa, indicadores, incidencias y chat.
- Agentes especializados coordinados: tráfico, incidencias, documentación y supervisor.
- RAG local con ChromaDB y embeddings Sentence Transformers; citas por documento y página/chunk.
- Proveedor LLM local Ollama (Llama 3.2), sin clave de OpenAI. OpenAI queda como alternativa opcional.
- Métricas Prometheus y pruebas Pytest.

## Requisitos
- Python 3.11 o 3.12.
- Visual Studio Code.
- Ollama instalado para respuestas generativas locales.
- Internet para descargar el modelo Llama 3.2, consultar APIs y descargar embeddings.

## Inicio rápido en VS Code (Windows PowerShell)

## Inicio rápido en VS Code (macOS con Apple Silicon)

Abre el proyecto en Visual Studio Code y crea una terminal desde **Terminal → New Terminal**.

Crea y activa el entorno virtual:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Instala las dependencias:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m pip check
```

Crea el archivo `.env` a partir de `.env.example` y configura:

```env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
DATA_MODE=demo
OPENAI_API_KEY=
```

Instala Ollama para macOS desde https://ollama.com/download.

Descarga el modelo:

```bash
ollama pull llama3.2
ollama run llama3.2
```

Para salir de la conversación interactiva escribe `/bye`. Ollama debe permanecer ejecutándose en segundo plano para que RailAI pueda utilizarlo.

**Terminal 1 — iniciar la API:**

```bash
uvicorn app.backend.api:app --reload
```

**Terminal 2 — iniciar el dashboard:**

```bash
streamlit run app/frontend/dashboard.py
```

Abre en el navegador:

- Dashboard: http://localhost:8501
- API: http://localhost:8000/docs
- Métricas: http://localhost:8000/metrics

**Nota:** `DATA_MODE=demo` utiliza datos sintéticos de demostración. No representa necesariamente el estado real de la red ferroviaria.

## Modo sin Ollama
Puedes visualizar el dashboard y probar la detección con datos DEMO aunque Ollama no esté instalado. Para ello deja el proveedor `LLM_PROVIDER=ollama`, pero el chat generativo no estará disponible hasta iniciar Ollama y descargar el modelo.

## RAG
Añade documentos PDF, TXT o MD con permiso de uso a `knowledge/documents/` y ejecuta:
```powershell
python -m app.rag.ingestion
```
Los embeddings se generan localmente con Sentence Transformers. El primer uso puede descargar el modelo. Si no hay documentos indexados, el asistente debe indicarlo y no inventar procedimientos.

## Pruebas
```powershell
pytest -q
```

## API
- `GET /health`
- `GET /api/network`
- `GET /api/alerts`
- `POST /api/chat` con `{"question":"..."}`

## Docker
El Dockerfile/Compose incluido es una base de empaquetado. Para utilizar Ollama desde el contenedor, configura `OLLAMA_BASE_URL` con una dirección alcanzable desde el contenedor (en Docker Desktop suele ser `http://host.docker.internal:11434`) y asegúrate de que Ollama está ejecutándose en el host.

## Arquitectura
`data/` conecta y normaliza fuentes; `agents/` razona y coordina; `rag/` ingiere y recupera documentación; `backend/` expone API; `frontend/` presenta resultados; `monitoring/` expone métricas.

## Fuentes y atribución
- Trenalia: https://trenalia.org/api
- RadarDeTrenes: https://radardetrenes.com/docs
- Renfe Data: https://data.renfe.com/

Respeta las condiciones de uso y atribución vigentes de cada proveedor. Los datos pueden sufrir retrasos o errores y son solo informativos.

## Seguridad y límites
Los agentes solo leen y resumen información; no controlan trenes, señales ni sistemas de circulación. Las alertas son indicadores de monitorización, no emergencias confirmadas. Las recomendaciones requieren validación humana.
