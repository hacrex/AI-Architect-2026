"""Async model gateway with provider fallback and cost tracking."""

import logging
from typing import AsyncGenerator, Optional
from openai import AsyncOpenAI
from pydantic import BaseModel

from config.settings import settings

logger = logging.getLogger(__name__)


class LLMResponse(BaseModel):
    """LLM response model."""

    content: str
    model_used: str
    tokens_used: int
    finish_reason: str


class ModelGateway:
    """Model gateway with async provider fallback and cost tracking."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        default_model: Optional[str] = None,
        fallback_model: Optional[str] = None,
    ):
        api_key = api_key or settings.openai_api_key
        self.primary_client = AsyncOpenAI(api_key=api_key)
        self.fallback_client = AsyncOpenAI(api_key=api_key)
        self.default_model = default_model or settings.default_model
        self.fallback_model = fallback_model or settings.fallback_model
        self.token_usage = {"primary": 0, "fallback": 0}
        logger.info("Async Model Gateway initialized")

    async def generate(
        self,
        query: str,
        context: str,
        model: Optional[str] = None,
    ) -> LLMResponse:
        model = model or self.default_model

        system_prompt = """You are a helpful enterprise knowledge assistant.
Answer questions based ONLY on the provided context.
If the context doesn't contain the answer, say "I don't have enough information to answer this question."
Always cite the source document when providing an answer."""

        user_message = f"""Context:
{context}

Question: {query}

Answer based on the context above:"""

        try:
            response = await self.primary_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                max_tokens=settings.max_tokens_per_request,
                temperature=0.1,
            )

            self.token_usage["primary"] += response.usage.total_tokens or 0

            return LLMResponse(
                content=response.choices[0].message.content or "",
                model_used=model,
                tokens_used=response.usage.total_tokens or 0,
                finish_reason=response.choices[0].finish_reason or "completed",
            )

        except Exception as e:
            logger.warning(f"Primary model failed: {e}, attempting fallback")
            return await self._fallback_generate(query, context)

    async def _fallback_generate(
        self,
        query: str,
        context: str,
    ) -> LLMResponse:
        model = self.fallback_model

        system_prompt = """You are a helpful enterprise knowledge assistant.
Answer questions based ONLY on the provided context.
If the context doesn't contain the answer, say "I don't have enough information to answer this question."""

        user_message = f"""Context:
{context}

Question: {query}

Answer based on the context above:"""

        response = await self.fallback_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            max_tokens=settings.max_tokens_per_request,
            temperature=0.1,
        )

        self.token_usage["fallback"] += response.usage.total_tokens or 0

        return LLMResponse(
            content=response.choices[0].message.content or "",
            model_used=model,
            tokens_used=response.usage.total_tokens or 0,
            finish_reason=response.choices[0].finish_reason or "completed",
        )

    async def generate_stream(
        self,
        query: str,
        context: str,
        model: Optional[str] = None,
    ) -> AsyncGenerator[str, None]:
        model = model or self.default_model

        system_prompt = """You are a helpful enterprise knowledge assistant.
Answer questions based ONLY on the provided context."""

        user_message = f"""Context:
{context}

Question: {query}

Answer based on the context above:"""

        stream = await self.primary_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            max_tokens=settings.max_tokens_per_request,
            temperature=0.1,
            stream=True,
        )

        async for chunk in stream:
            if chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    def health_check(self) -> dict:
        """Check health of model gateway and provider clients."""
        primary_ok = self.primary_client is not None and bool(self.primary_client.api_key)
        fallback_ok = self.fallback_client is not None and bool(self.fallback_client.api_key)

        status = "healthy" if (primary_ok and fallback_ok) else "degraded"

        return {
            "status": status,
            "token_usage": self.token_usage,
            "primary_model": self.default_model,
            "fallback_model": self.fallback_model,
            "dependencies": {
                "primary_client": "ok" if primary_ok else "missing",
                "fallback_client": "ok" if fallback_ok else "missing",
            },
        }
