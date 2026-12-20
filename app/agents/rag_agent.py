from app.rag.retriever import retrieve_context

def retrieve_procedures(question: str):
    return retrieve_context(question)
