from typing import Optional
from common.settings import BaseAIArchSettings


class Settings(BaseAIArchSettings):
    """Application settings loaded from environment variables."""

    # Vector Database
    chroma_persist_dir: str = "./data/chroma"

    model_config = {"env_file": "config/.env", "env_file_encoding": "utf-8"}


settings = Settings()
