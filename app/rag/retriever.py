from app.rag.store import get_collection, get_model

def retrieve_context(question: str, top_k=4):
    try:
        collection = get_collection()
        if collection.count() == 0:
            return []
        vector = get_model().encode([question]).tolist()
        result = collection.query(query_embeddings=vector, n_results=min(top_k, collection.count()))
        docs = result.get("documents", [[]])[0]
        metas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]
        return [{"text": doc, "source": meta.get("source", "documento"),
                 "reference": f"página {meta.get('page')}" if meta.get("page") else f"fragmento {meta.get('chunk')}",
                 "distance": round(float(dist), 4) if dist is not None else None}
                for doc, meta, dist in zip(docs, metas, distances)]
    except Exception:
        # El sistema debe seguir funcionando si Chroma o el modelo de embeddings no están disponibles.
        return []
