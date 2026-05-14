from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class ContentType(str, Enum):
    html = "html"
    pdf = "pdf"
    markdown = "markdown"
    txt = "txt"


class RawDocument(BaseModel):
    id: str
    source_name: str
    source_url: str | None = None
    content_type: ContentType
    raw_content: str | bytes
    fetched_at: datetime
    content_hash: str
    license_status: str | None = None


class ProcessedDocument(BaseModel):
    id: str
    raw_document_id: str

    title: str | None = None
    markdown_content: str

    extractor_name: str
    extractor_version: str | None = None
    processed_at: datetime
    processed_hash: str

    source_name: str
    source_url: str | None = None
    content_type: ContentType

    author: str | None = None
    published_at: datetime | None = None
    language: str | None = None


class ChunkDocument(BaseModel):
    id: str
    processed_document_id: str
    raw_document_id: str

    text: str
    embeddings: dict[str, list[float]] | None = None
    chunk_index: int

    chunking_strategy: str
    chunk_size: int | None = None
    chunk_overlap: int | None = None
    embedding_model: str | None = None  # identifies which vector collection this chunk belongs to

    source_name: str
    source_url: str | None = None
    title: str | None = None

    start_char: int | None = None
    end_char: int | None = None

    created_at: datetime
    content_hash: str