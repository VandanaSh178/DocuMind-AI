from fastembed import TextEmbedding
from app.config import settings

model = None


def get_model():
    global model

    if model is None:
        model = TextEmbedding(
            model_name="BAAI/bge-small-en-v1.5"
        )

    return model


def generate_embedding(text: str):
    embedding = list(get_model().embed([text]))[0]

    return embedding.tolist()


def generate_embeddings(texts: list[str]):
    embeddings = get_model().embed(texts)

    return [embedding.tolist() for embedding in embeddings]