import sys
from pathlib import Path

# Ensure the common package is importable when running from the sample-app directory
_REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from typing import Optional
from common.settings import BaseAIArchSettings


class Settings(BaseAIArchSettings):
    """Application settings loaded from environment variables."""

    # Vector Database
    chroma_persist_dir: str = "./data/chroma"

    model_config = {"env_file": "config/.env", "env_file_encoding": "utf-8"}


settings = Settings()
