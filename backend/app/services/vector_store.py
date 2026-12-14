import uuid

from qdrant_client import QdrantClient, models
from app.config import settings


client = QdrantClient(
    url=settings.QDRANT_URL,
    api_key=settings.QDRANT_API_KEY
)

COLLECTION_NAME = settings.COLLECTION_NAME
VECTOR_SIZE = 384


def create_collection():

    collections = client.get_collections().collections

    collection_exists = any(
        collection.name == COLLECTION_NAME
        for collection in collections
    )

    if not collection_exists:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        )

    # Needed to filter by filename when deleting a document.
    # Runs for existing collections too.
    client.create_payload_index(
        collection_name=COLLECTION_NAME,
        field_name="source",
        field_schema=models.PayloadSchemaType.KEYWORD,
        wait=True
    )

    return "Collection and source payload index are ready"


def store_chunks(chunks, embeddings):

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count do not match.")

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        points.append(
            models.PointStruct(
                id=str(uuid.uuid4()),

                vector=embedding,

                payload={
                    "chunk_id": chunk["chunk_id"],
                    "chunk_index": chunk["chunk_index"],
                    "total_chunks": chunk["total_chunks"],
                    "text": chunk["text"],
                    "source": chunk["source"],
                    "page": chunk["page"],
                    "character_count": chunk["character_count"]
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return len(points)


def get_all_documents():
    documents = {}
    offset = None

    # scroll returns one batch at a time, so keep going until the end
    while True:
        points, offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=1000,
            offset=offset,
            with_payload=["source", "page"],
            with_vectors=False
        )

        for point in points:
            payload = point.payload
            filename = payload["source"]

            if filename not in documents:
                documents[filename] = {
                    "filename": filename,
                    "total_chunks": 0,
                    "pages": set()
                }

            documents[filename]["total_chunks"] += 1
            documents[filename]["pages"].add(payload["page"])

        if offset is None:
            break

    result = []

    for document in documents.values():
        result.append({
            "filename": document["filename"],
            "total_chunks": document["total_chunks"],
            "total_pages": len(document["pages"])
        })

    return result


def delete_document(filename: str):
    document_filter = models.Filter(
        must=[
            models.FieldCondition(
                key="source",
                match=models.MatchValue(value=filename)
            )
        ]
    )

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=document_filter
        )
    )

    return True