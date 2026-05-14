from __future__ import annotations

import hashlib
import uuid
from datetime import datetime, timezone

import fitz  # PyMuPDF
import pymupdf4llm

from preprocessing.models import ContentType, ProcessedDocument, RawDocument
from .base import BaseExtractor


class PyMuPDFExtractor(BaseExtractor):

    def extract(self, raw_doc: RawDocument) -> ProcessedDocument:
        if raw_doc.content_type != ContentType.pdf:
            raise TypeError(f"PyMuPDFExtractor expects pdf, got {raw_doc.content_type}")

        if isinstance(raw_doc.raw_content, str):
            raise TypeError(f"PDF raw_content must be bytes for document {raw_doc.id}")

        doc = fitz.open(stream=raw_doc.raw_content, filetype="pdf")
        meta = doc.metadata or {}

        markdown = pymupdf4llm.to_markdown(doc)

        title = meta.get("title") or None
        author = meta.get("author") or None

        return ProcessedDocument(
            id=str(uuid.uuid4()),
            raw_document_id=raw_doc.id,
            title=title,
            markdown_content=markdown,
            extractor_name="pymupdf4llm",
            extractor_version=fitz.__version__,
            processed_at=datetime.now(tz=timezone.utc),
            processed_hash=_sha256(markdown),
            source_name=raw_doc.source_name,
            source_url=raw_doc.source_url,
            content_type=raw_doc.content_type,
            author=author,
            published_at=None,
            language=None,
        )


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
