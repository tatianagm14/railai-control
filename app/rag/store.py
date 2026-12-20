from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from app.config import settings

_client = None
_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.embedding_model)
    return _model

def get_collection():
    global _client
    if _client is None:
        Path(settings.rag_persist_dir).mkdir(parents=True, exist_ok=True)
        _client = chromadb.PersistentClient(path=settings.rag_persist_dir)
    return _client.get_or_create_collection("railai_knowledge")

def add_documents(chunks: list[str], metadatas: list[dict], ids: list[str]):
    if not chunks:
        return 0
    embeddings = get_model().encode(chunks).tolist()
    get_collection().upsert(ids=ids, documents=chunks, metadatas=metadatas, embeddings=embeddings)
    return len(chunks)
