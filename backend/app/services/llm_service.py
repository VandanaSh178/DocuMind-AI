from groq import Groq
from app.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

MODEL_NAME = "openai/gpt-oss-120b"


def generate_answer(query: str, context_chunks: list):

    if not context_chunks:
        return {
            "answer": "I couldn't find this information in the uploaded documents.",
            "sources": [],
            "model": MODEL_NAME,
            "usage": {
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "total_tokens": 0
            }
        }

    # Chunks from the same page share a number, so citations
    # still match the deduplicated source list
    source_ids = {}

    for chunk in context_chunks:
        key = (chunk["source"], chunk["page"])
        source_ids.setdefault(key, len(source_ids) + 1)

    # Prepare document context
    context = ""

    for chunk in context_chunks:
        source_id = source_ids[(chunk["source"], chunk["page"])]

        context += f"""
        [Source {source_id}]
        Filename: {chunk['source']}
        Page: {chunk['page']}
        Content: {chunk['text']}
        """

    system_prompt = """
    You are DocuMind AI, an intelligent document assistant.

    Answer the user's question using ONLY the provided document context.

    Follow these rules:
    1. Do not use outside knowledge.
    2. Do not invent facts or information.
    3. If the answer is not present in the context, clearly say:
       "I couldn't find this information in the uploaded documents."
    4. Keep answers clear, accurate and easy to understand.
    5. Include inline citations such as [Source 1, Page 2].
    6. If multiple sources support the answer, cite all relevant sources.
    """

    user_prompt = f"""
    Document Context:
    {context}

    User Question:
    {query}

    Provide a clear answer with citations.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.1,
        max_tokens=800
    )

    answer = response.choices[0].message.content
    
    no_answer_message = (
        "I couldn't find this information in the uploaded documents."
    )

    if no_answer_message.lower() in answer.lower():
        answer = no_answer_message
        return {
            "answer": answer,
            "sources": [],
            "model": MODEL_NAME,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }

    # Keep the first entry for each page (the highest ranked one)
      # and include a short text preview.
    unique_sources = {}

    for chunk in context_chunks:
        key = (chunk["source"], chunk["page"])

        if key not in unique_sources:
            snippet = " ".join(chunk["text"].split())

            if len(snippet) > 300:
                snippet = snippet[:300] + "..."

            unique_sources[key] = {
                "source": chunk["source"],
                "page": chunk["page"],
                "rerank_score": chunk.get("rerank_score"),
                "snippet": snippet
            }

    sources = list(unique_sources.values())

    return {
        "answer": answer,
        "sources": sources,
        "model": MODEL_NAME,
        "usage": {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        }
    }


def calculate_cost(usage):

    # Groq list prices for gpt-oss-120b, USD per million tokens.
    # This is an estimate; the free plan is not billed.
    INPUT_COST_PER_MILLION = 0.15
    OUTPUT_COST_PER_MILLION = 0.60

    input_cost = (
        usage["prompt_tokens"] / 1_000_000
    ) * INPUT_COST_PER_MILLION

    output_cost = (
        usage["completion_tokens"] / 1_000_000
    ) * OUTPUT_COST_PER_MILLION

    return round(input_cost + output_cost, 8)