from app.services.retrieval_service import retrieve_chunks
from app.services.reranker_service import rerank_chunks

query = "What is the compensation offered?"

# Retrieve top 10 chunks from Qdrant
retrieved = retrieve_chunks(query, top_k=10)

# Rerank and select best 5
reranked = rerank_chunks(query, retrieved, top_k=5)

print("\nReranked Results:\n")

for i, result in enumerate(reranked, start=1):

    print(f"Result {i}")
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Rerank Score:", result["rerank_score"])
    print("Text:", result["text"][:300])
    print("-" * 60)