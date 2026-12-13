from sentence_transformers import SentenceTransformer

from app.config import settings


# Load the embedding model once when the service is initialized
model = SentenceTransformer(settings.EMBEDDING_MODEL)


def generate_embedding(text: str):

    embedding = model.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding.tolist()


def generate_embeddings(texts: list[str]):

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    return embeddings.tolist()