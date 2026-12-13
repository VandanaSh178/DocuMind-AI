from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "DocuMind AI"

    FRONTEND_URL: str = "http://localhost:5173"

    QDRANT_URL: str = ""
    QDRANT_API_KEY: str = ""

    GROQ_API_KEY: str = ""

    COHERE_API_KEY: str = ""

    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    COLLECTION_NAME: str = "documind_documents"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()