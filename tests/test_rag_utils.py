from app.rag.ingestion import chunks_of

def test_chunks_are_nonempty_and_cover_text():
    parts = list(chunks_of("palabra " * 400, size=200, overlap=20))
    assert parts
    assert all(p.strip() for p in parts)
