from __future__ import annotations

from preprocessing.fetcher import fetch
from preprocessing.models import ProcessedDocument
from preprocessing.router import get_extractor
from storage.local import LocalStorage
from preprocessing.chunking import Chunker
_default_storage = LocalStorage()


def ingest(url: str, storage: LocalStorage | None = None) -> ProcessedDocument:
    store = storage or _default_storage

    raw_doc = fetch(url)
    store.save_raw(raw_doc)

    extractor = get_extractor(raw_doc.content_type)
    processed_doc = extractor.extract(raw_doc)
    store.save_processed(processed_doc)

    chunker = Chunker()
    chunks = chunker.chunk(processed_doc)
    store.save_chunks(chunks)
    
    return processed_doc
