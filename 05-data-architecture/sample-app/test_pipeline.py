"""Unit tests for Data Architecture Pipeline (Day 05)."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestHealthEndpoint:
    def test_health_returns_healthy(self, client):
        response = client.get("/health")
        assert response.status_code == 200


class TestVectorStore:
    def test_vector_store_importable(self):
        from app.vectordb import VectorStore, MetadataStore, DocumentStore
        vs = VectorStore(dimensions=384)
        assert vs.count() == 0

    def test_vector_store_upsert_and_search(self):
        from app.vectordb import VectorStore
        vs = VectorStore(dimensions=3)
        vs.upsert("chunk-1", [0.1, 0.2, 0.3], {"source": "test"})
        assert vs.count() == 1
        results = vs.search([0.1, 0.2, 0.3], top_k=5)
        assert len(results) == 1
        assert results[0]["chunk_id"] == "chunk-1"

    def test_vector_store_delete(self):
        from app.vectordb import VectorStore
        vs = VectorStore(dimensions=3)
        vs.upsert("chunk-1", [0.1, 0.2, 0.3], {"source": "test"})
        assert vs.delete("chunk-1") is True
        assert vs.delete("nonexistent") is False
        assert vs.count() == 0


class TestChunker:
    def test_fixed_chunking(self):
        from app.chunker import fixed_chunking
        chunks = fixed_chunking("Hello world. This is a test.", chunk_size=10, overlap=2)
        assert len(chunks) > 0
        assert chunks[0]["strategy"] == "fixed"

    def test_semantic_chunking(self):
        from app.chunker import semantic_chunking
        chunks = semantic_chunking("Paragraph one.\n\nParagraph two.")
        assert len(chunks) > 0
        assert chunks[0]["strategy"] == "semantic"

    def test_structure_aware_chunking(self):
        from app.chunker import structure_aware_chunking
        text = "# Heading\nContent here."
        chunks = structure_aware_chunking(text)
        assert len(chunks) > 0

    def test_chunk_document_dispatcher(self):
        from app.chunker import chunk_document
        chunks = chunk_document("Hello world.", strategy="fixed")
        assert len(chunks) > 0

        with pytest.raises(ValueError):
            chunk_document("Hello world.", strategy="invalid")


class TestIngestionPipeline:
    def test_pipeline_importable(self):
        from app.ingestion import IngestionPipeline
        assert IngestionPipeline is not None
