def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_document_chunks(document: dict):

    all_chunks = []

    chunk_id = 0

    for page_data in document["extracted_pages"]:

        page_number = page_data["page"]
        page_text = page_data["text"]

        chunks = chunk_text(page_text)

        for chunk_index, chunk in enumerate(chunks):

            all_chunks.append({
                "chunk_id": chunk_id,
                "chunk_index": chunk_index,
                "source": document["filename"],
                "page": page_number,
                "text": chunk,
                "character_count": len(chunk)
            })

            chunk_id += 1

    total_chunks = len(all_chunks)

    for chunk in all_chunks:
        chunk["total_chunks"] = total_chunks

    return all_chunks