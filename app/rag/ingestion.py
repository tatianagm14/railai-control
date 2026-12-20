from pathlib import Path
from pypdf import PdfReader
from app.rag.store import add_documents

DOCS_DIR = Path("knowledge/documents")

def read_file(path: Path):
    if path.suffix.lower() == ".pdf":
        reader = PdfReader(str(path))
        for page_no, page in enumerate(reader.pages, 1):
            text = page.extract_text() or ""
            if text.strip():
                yield text, page_no
    elif path.suffix.lower() in (".txt", ".md"):
        yield path.read_text(encoding="utf-8", errors="ignore"), None

def chunks_of(text, size=1100, overlap=150):
    text = " ".join(text.split())
    start = 0
    while start < len(text):
        part = text[start:start+size]
        if part.strip():
            yield part
        start += size-overlap

def ingest_directory(directory=DOCS_DIR):
    chunks, metadata, ids = [], [], []
    for path in Path(directory).glob("**/*"):
        if not path.is_file() or path.suffix.lower() not in (".pdf", ".txt", ".md"):
            continue
        for text, page in read_file(path):
            for idx, chunk in enumerate(chunks_of(text)):
                chunks.append(chunk)
                metadata.append({"source": path.name, "page": page or 0, "chunk": idx})
                ids.append(f"{path.stem}-{page or 0}-{idx}")
    return add_documents(chunks, metadata, ids)

if __name__ == "__main__":
    print(f"Fragmentos indexados: {ingest_directory()}")
