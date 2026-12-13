from app.services.retrieval_service import retrieve_chunks

query = "What is the document about?"

results = retrieve_chunks(query, top_k=5)

print("\nRetrieved Results:\n")

for i, result in enumerate(results, start=1):

    print(f"Result {i}")
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Similarity Score:", result["score"])
    print("Text:", result["text"][:300])
    print("-" * 60)