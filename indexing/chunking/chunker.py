from __future__ import annotations

import hashlib
import uuid
from datetime import datetime, timezone

from langchain_experimental.text_splitter import SemanticChunker

from indexing.embeddings.base import BaseEmbedder
from preprocessing.models import ChunkDocument, ProcessedDocument


class Chunker:
    def __init__(self, embedder: BaseEmbedder):
        self.embedder = embedder
        self.text_splitter = SemanticChunker(
            embedder.as_langchain(),
            breakpoint_threshold_type="percentile",
        )

    def chunk(self, md_doc: ProcessedDocument) -> list[ChunkDocument]:
        chunks_content = self.text_splitter.split_text(md_doc.markdown_content)
        chunks = []
        for i, chunk_content in enumerate(chunks_content):
            chunks.append(ChunkDocument(
                id=str(uuid.uuid4()),
                processed_document_id=md_doc.id,
                raw_document_id=md_doc.raw_document_id,
                text=chunk_content,
                chunk_index=i,
                chunking_strategy="semantic",
                chunk_size=len(chunk_content),
                chunk_overlap=None,
                embedding_model=self.embedder.name,
                source_name=md_doc.source_name,
                source_url=md_doc.source_url,
                title=md_doc.title,
                start_char=None,
                end_char=None,
                created_at=datetime.now(tz=timezone.utc),
                content_hash=_sha256(chunk_content),
            ))
        return chunks

    def add_vector(self, chunk: ChunkDocument, vector: list[float], model_name: str):
        if chunk.embeddings is None:
            chunk.embeddings = {}
        chunk.embeddings[model_name] = vector
def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
