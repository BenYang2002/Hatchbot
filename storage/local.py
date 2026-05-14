from __future__ import annotations

import json
from pathlib import Path

from preprocessing.models import ChunkDocument, ProcessedDocument, RawDocument


class LocalStorage:
    def __init__(self, base_dir: str | Path = "data"):
        self.base = Path(base_dir)
        self._raw_dir = self.base / "raw"
        self._processed_dir = self.base / "processed"
        self._chunks_dir = self.base / "chunks"
        self._embeddings_dir = self.base / "embeddings"

        for d in (self._raw_dir, self._processed_dir, self._chunks_dir, self._embeddings_dir):
            d.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Raw
    # ------------------------------------------------------------------

    def save_raw(self, doc: RawDocument) -> Path:
        data = doc.model_dump()

        if isinstance(doc.raw_content, bytes):
            bin_path = self._raw_dir / f"{doc.id}.bin"
            bin_path.write_bytes(doc.raw_content)
            data["raw_content"] = f"<binary:{bin_path.name}>"

        meta_path = self._raw_dir / f"{doc.id}.json"
        meta_path.write_text(json.dumps(data, default=str), encoding="utf-8")
        return meta_path

    # ------------------------------------------------------------------
    # Processed
    # ------------------------------------------------------------------

    def save_processed(self, doc: ProcessedDocument) -> Path:
        md_path = self._processed_dir / f"{doc.id}.md"
        md_path.write_text(doc.markdown_content, encoding="utf-8")

        data = doc.model_dump()
        data.pop("markdown_content")
        data["markdown_file"] = md_path.name

        meta_path = self._processed_dir / f"{doc.id}.json"
        meta_path.write_text(json.dumps(data, default=str), encoding="utf-8")
        return meta_path

    # ------------------------------------------------------------------
    # Chunks
    # ------------------------------------------------------------------

    def save_chunks(self, chunks: list[ChunkDocument]) -> Path:
        if not chunks:
            raise ValueError("chunks list is empty")

        processed_doc_id = chunks[0].processed_document_id
        path = self._chunks_dir / f"{processed_doc_id}.jsonl"
        path.write_text(
            "\n".join(chunk.model_dump_json() for chunk in chunks),
            encoding="utf-8",
        )
        return path

    # ------------------------------------------------------------------
    # Embeddings
    # ------------------------------------------------------------------

    def save_embeddings(self, processed_doc_id: str, embeddings: dict[str, list[float]]) -> Path:
        """Save chunk embeddings as {chunk_id: vector} JSON."""
        path = self._embeddings_dir / f"{processed_doc_id}.json"
        path.write_text(json.dumps(embeddings), encoding="utf-8")
        return path
