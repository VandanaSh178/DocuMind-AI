from app.services.retrieval_service import retrieve_chunks
from app.services.reranker_service import rerank_chunks
from app.services.llm_service import generate_answer


query = "What is the compensation offered?"


# Step 1: Retrieve relevant chunks
retrieved = retrieve_chunks(query, top_k=10)


# Step 2: Rerank retrieved chunks
reranked = rerank_chunks(query, retrieved, top_k=5)


# Step 3: Generate grounded answer
result = generate_answer(query, reranked)


print("\nGenerated Answer:\n")
print(result["answer"])

print("\nSources:\n")

for source in result["sources"]:
    print(source)

print("\nToken Usage:")
print(result["usage"])