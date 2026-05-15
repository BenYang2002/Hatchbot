from __future__ import annotations

from preprocessing.fetcher import fetch
from preprocessing.models import ProcessedDocument
from preprocessing.router import get_extractor
from storage.local import LocalStorage
from indexing.chunking import Chunker
from indexing import EmbeddingCollection
from indexing.vector_store import PineconeVectorStore
_default_storage = LocalStorage()

from pinecone import Pinecone, ServerlessSpec

def ingest(url: str, pinecone_store: PineconeVectorStore, storage: LocalStorage | None = None) -> ProcessedDocument:
    store = storage or _default_storage

    raw_doc = fetch(url)
    store.save_raw(raw_doc)

    extractor = get_extractor(raw_doc.content_type)
    processed_doc = extractor.extract(raw_doc)
    store.save_processed(processed_doc)

    model_collection = EmbeddingCollection()
    chunker = Chunker(model_collection.get_embedder()[0])
    chunks = chunker.chunk(processed_doc)

    chunks_text = [];
    for chunk in chunks:
        chunks_text.append(chunk.text)
    for model in model_collection.get_embedder():
        embed_data = model.embed_documents(chunks_text)
        model_name = model.name
        for i,vec in enumerate(embed_data):
            chunker.add_vector(chunks[i], vec, model_name)
    store.save_chunks(chunks)

    for model in model_collection.get_embedder():
        pinecone_store.setup(model)
    pinecone_store.upsert(chunks)
    return processed_doc
