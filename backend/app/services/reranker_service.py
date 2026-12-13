import cohere
from app.config import settings

co = cohere.ClientV2(api_key=settings.COHERE_API_KEY)


def rerank_chunks(query: str, chunks: list, top_k: int = 5):

    if not chunks:
        return []

    documents = [chunk["text"] for chunk in chunks]

    response = co.rerank(
        model="rerank-v3.5",
        query=query,
        documents=documents,
        top_n=min(top_k, len(documents))
    )

    reranked_chunks = []

    for result in response.results:

        chunk = chunks[result.index].copy()
        chunk["rerank_score"] = round(result.relevance_score, 4)

        reranked_chunks.append(chunk)

    return reranked_chunks