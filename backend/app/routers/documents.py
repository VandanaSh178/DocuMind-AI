from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.pdf_processor import extract_text_from_pdf
from app.services.text_chunker import create_document_chunks
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import (
    store_chunks,
    get_all_documents,
    delete_document
)

router = APIRouter(prefix="/api/documents", tags=["Documents"])


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # Check before processing, so a duplicate costs no embedding calls
    existing_documents = get_all_documents()

    if any(
        doc["filename"] == file.filename
        for doc in existing_documents
    ):
        raise HTTPException(
            status_code=409,
            detail="This document has already been uploaded. "
                   "Delete the existing document before uploading again."
        )

    # Step 1: Extract text
    document = await extract_text_from_pdf(file)

    # Step 2: Create chunks
    chunks = create_document_chunks(document)

    # Step 3: Generate embeddings
    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    # Step 4: Store chunks and embeddings in Qdrant
    stored_count = store_chunks(chunks, embeddings)

    return {
        "success": True,
        "message": "Document uploaded and stored successfully",
        "document": {
            "filename": document["filename"],
            "total_pages": document["total_pages"],
            "total_characters": document["total_characters"]
        },
        "total_chunks": len(chunks),
        "stored_chunks": stored_count,
        "embedding_dimension": len(embeddings[0])
    }


@router.get("/")
def list_documents():
    documents = get_all_documents()

    return {
        "success": True,
        "total_documents": len(documents),
        "documents": documents
    }


@router.delete("/{filename}")
def remove_document(filename: str):
    documents = get_all_documents()

    exists = any(
        document["filename"] == filename
        for document in documents
    )

    if not exists:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    delete_document(filename)

    return {
        "success": True,
        "message": "Document deleted successfully.",
        "filename": filename
    }