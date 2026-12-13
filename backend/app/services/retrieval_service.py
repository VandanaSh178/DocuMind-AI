from app.services.embedding_service import generate_embedding
from app.services.vector_store import client, COLLECTION_NAME


def retrieve_chunks(query: str, top_k: int = 5):

    # Convert user question into an embedding
    query_embedding = generate_embedding(query)

    # Search Qdrant for similar vectors
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    ).points

    retrieved_chunks = []

    for result in results:

        retrieved_chunks.append({
            "text": result.payload["text"],
            "source": result.payload["source"],
            "page": result.payload["page"],
            "score": round(result.score, 4)
        })

    return retrieved_chunks