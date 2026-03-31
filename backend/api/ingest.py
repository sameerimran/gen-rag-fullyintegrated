from fastapi import APIRouter
from schemas.ingest_schema import IngestResponse

from services.loader import read_multiple_pdfs
from services.chunking import chunk_text
from services.embeddings import embed_texts
from services.vectorstore import create_and_save_index
from app.config import DATA_PATH

router = APIRouter(prefix="/ingest", tags=["Ingest"])

@router.post("/")
def ingest():
    text, files = read_multiple_pdfs(DATA_PATH)

    if not text.strip():
        return {"message": "No valid text found in PDFs"}

    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
    create_and_save_index(embeddings, chunks)

    return {
        "message": "Ingestion completed",
        "files_loaded": files
    }