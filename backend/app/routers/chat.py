import time

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.retrieval_service import retrieve_chunks
from app.services.reranker_service import rerank_chunks
from app.services.llm_service import generate_answer
from app.services.llm_service import calculate_cost

router = APIRouter(prefix="/api/chat", tags=["Chat"])

MIN_RERANK_SCORE = 0.15


class ChatRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_question(request: ChatRequest):

    start_time = time.perf_counter()

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Step 1: Retrieve top 10 chunks
    retrieved = retrieve_chunks(question, top_k=10)

    # Step 2: Rerank and select top 5
    reranked = rerank_chunks(
        question,
        retrieved,
        top_k=5
    )

    # Step 3: Filter irrelevant results
    relevant_chunks = [
        chunk for chunk in reranked
        if chunk["rerank_score"] >= MIN_RERANK_SCORE
    ]

    # Step 4: Generate grounded answer
    result = generate_answer(
        question,
        relevant_chunks
    )
    
    estimated_cost = calculate_cost(result["usage"])

    # Step 5: Calculate response time
    response_time = round(
        time.perf_counter() - start_time, 3
    )

    return {
        "success": True,
        "question": question,
        "answer": result["answer"],
        "sources": result["sources"],
        "usage": result["usage"],
        "model": result["model"],
        "response_time_seconds": response_time,
        "retrieved_chunks": len(retrieved),
        "relevant_chunks": len(relevant_chunks),
        "debug_reranked_chunks": [
            {
                "source": chunk["source"],
                "page": chunk["page"],
                "rerank_score": chunk["rerank_score"]
            }
            for chunk in reranked
        ],
        "estimated_cost_usd": estimated_cost
    }