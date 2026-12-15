from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "Enterprise IT  Agentic RAG "
    app_env: str = "development"

    # LLM, Search & Vector API Keys
    groq_api_key: str = ""
    gemini_api_key: str = ""
    tavily_api_key: str = ""
    pinecone_api_key: str = ""

    # Models
    groq_model: str = "openai/gpt-oss-20b"
    gemini_model: str = "gemini-3.5-flash-lite"
    embedding_model: str = "models/gemini-embedding-2"
    embedding_dimension: int = 3072

    # Pinecone & RAG Settings
    pinecone_index_name: str = "fde-it-support-rag"
    pinecone_namespace: str = "company-it-kb"
    top_k: int = 4
    max_retries: int = 1

    # Security & Paths
    admin_api_key: str = "change-me"
    audit_db_path: str = str(BASE_DIR / "data" / "audit.db")
    upload_dir: str = str(BASE_DIR / "uploads")
    sample_kb_dir: str = str(BASE_DIR / "data" / "sample_kb")

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()