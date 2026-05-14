from __future__ import annotations

import hashlib
import uuid
from datetime import datetime, timezone
from urllib.parse import urlparse

import requests

from preprocessing.models import ContentType, RawDocument


def fetch(url: str) -> RawDocument:
    response = requests.get(url, timeout=30, allow_redirects=True)
    response.raise_for_status()

    content_type = _detect_content_type(response)

    if content_type == ContentType.pdf:
        raw_content: str | bytes = response.content
        content_hash = hashlib.sha256(raw_content).hexdigest()
    else:
        raw_content = response.text
        content_hash = hashlib.sha256(raw_content.encode("utf-8")).hexdigest()

    source_name = urlparse(str(response.url)).netloc

    return RawDocument(
        id=str(uuid.uuid4()),
        source_name=source_name,
        source_url=url,
        content_type=content_type,
        raw_content=raw_content,
        fetched_at=datetime.now(tz=timezone.utc),
        content_hash=content_hash,
    )


def _detect_content_type(response: requests.Response) -> ContentType:
    ct = response.headers.get("Content-Type", "")
    if "application/pdf" in ct:
        return ContentType.pdf
    # fallback: final URL may end with .pdf after redirects
    if str(response.url).lower().split("?")[0].endswith(".pdf"):
        return ContentType.pdf
    return ContentType.html