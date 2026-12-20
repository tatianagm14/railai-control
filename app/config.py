import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Proveedor local recomendado: ollama. OpenAI es opcional.
    llm_provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    openai_api_key = os.getenv("OPENAI_API_KEY", "")
    openai_model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")
    ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2")
    data_mode = os.getenv("DATA_MODE", "auto").lower()
    trenalia_base_url = os.getenv("TRENALIA_BASE_URL", "https://trenalia.org/api/v1").rstrip("/")
    radar_base_url = os.getenv("RADAR_BASE_URL", "https://radardetrenes.com/api/v1").rstrip("/")
    request_timeout = float(os.getenv("REQUEST_TIMEOUT", "12"))
    llm_timeout = float(os.getenv("LLM_TIMEOUT", "180"))
    refresh_seconds = int(os.getenv("REFRESH_SECONDS", "60"))
    rag_persist_dir = os.getenv("RAG_PERSIST_DIR", "./storage/chroma")
    embedding_model = os.getenv("EMBEDDING_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

settings = Settings()
