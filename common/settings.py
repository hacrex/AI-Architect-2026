"""Base application settings with required env var validation."""

from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import field_validator, Field


class BaseAIArchSettings(BaseSettings):
    """Base settings loaded from environment variables with validation."""

    # LLM Providers
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    default_model: str = "gpt-4"
    fallback_model: str = "gpt-3.5-turbo"

    # Application
    app_env: str = "development"
    log_level: str = "INFO"
    debug: bool = False

    # Rate Limiting
    rate_limit_requests_per_minute: int = 60

    # Cost Control
    max_tokens_per_request: int = 2000
    daily_token_budget: int = 1_000_000

    # Timeouts
    llm_timeout_seconds: int = 30
    retrieval_timeout_seconds: int = 5

    # CORS allowed origins (comma-separated in env, e.g. "https://app.example.com,https://admin.example.com")
    cors_allowed_origins: str = ""

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}

    @field_validator("openai_api_key")
    @classmethod
    def _validate_openai_key(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            raise ValueError("OPENAI_API_KEY is required but not set")
        return v

    @field_validator("cors_allowed_origins")
    @classmethod
    def _parse_cors_origins(cls, v: str) -> list[str]:
        if not v:
            return []
        return [origin.strip() for origin in v.split(",") if origin.strip()]

    @property
    def cors_origins(self) -> list[str]:
        return _parse_cors_origins(self.cors_allowed_origins)

    def get_required_env(self, key: str) -> str:
        """Get a required env var, raising if missing."""
        import os
        value = os.getenv(key)
        if not value:
            raise ValueError(f"Required environment variable {key} is not set")
        return value


def _parse_cors_origins(v: str) -> list[str]:
    if not v:
        return []
    return [origin.strip() for origin in v.split(",") if origin.strip()]
