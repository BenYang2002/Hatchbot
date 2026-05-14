from __future__ import annotations

import hashlib
import uuid
from datetime import datetime, timezone

import trafilatura
import trafilatura.metadata

from preprocessing.models import ContentType, ProcessedDocument, RawDocument
from .base import BaseExtractor


class TrafilaturaExtractor(BaseExtractor):

    def extract(self, raw_doc: RawDocument) -> ProcessedDocument:
        if raw_doc.content_type != ContentType.html:
            raise TypeError(f"TrafilaturaExtractor expects html, got {raw_doc.content_type}")

        html = raw_doc.raw_content if isinstance(raw_doc.raw_content, str) else raw_doc.raw_content.decode("utf-8")

        markdown = trafilatura.extract(
            html,
            output_format="markdown",
            include_comments=False,
            include_tables=True,
            favor_recall=True,
        )
        if markdown is None:
            raise ValueError(f"Trafilatura returned no content for document {raw_doc.id} — page may be boilerplate-only")

        meta = trafilatura.extract_metadata(html)

        title = meta.title if meta else None
        author = (meta.author[0] if isinstance(meta.author, list) else meta.author) if meta else None
        language = meta.language if meta else None
        published_at = _parse_date(meta.date) if (meta and meta.date) else None

        return ProcessedDocument(
            id=str(uuid.uuid4()),
            raw_document_id=raw_doc.id,
            title=title,
            markdown_content=markdown,
            extractor_name="trafilatura",
            extractor_version=trafilatura.__version__,
            processed_at=datetime.now(tz=timezone.utc),
            processed_hash=_sha256(markdown),
            source_name=raw_doc.source_name,
            source_url=raw_doc.source_url,
            content_type=raw_doc.content_type,
            author=author,
            published_at=published_at,
            language=language,
        )


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _parse_date(date_str: str) -> datetime | None:
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            return datetime.strptime(date_str, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None
