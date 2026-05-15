from __future__ import annotations

from pinecone import Pinecone, ServerlessSpec

from indexing.embeddings.base import BaseEmbedder
from indexing.vector_store.base import BaseVectorStore
from preprocessing.models import ChunkDocument


class PineconeVectorStore(BaseVectorStore):
    def __init__(self, api_key: str, cloud: str = "aws", region: str = "us-east-1"):
        super().__init__(cloud=cloud, region=region)
        self._pc = Pinecone(api_key=api_key)

    def setup(self, embedder: BaseEmbedder) -> None:
        model_name = embedder.name
        index_name = _index_name(model_name)
        dimension = len(embedder.embed_query("test"))

        existing = {idx.name for idx in self._pc.list_indexes()}
        if index_name not in existing:
            self._pc.create_index(
                name=index_name,
                dimension=dimension,
                metric="cosine",
                spec=ServerlessSpec(cloud=self._cloud, region=self._region),
            )

        self._indexes[model_name] = self._pc.Index(index_name)

    def upsert(self, chunks: list[ChunkDocument]) -> None:
        by_model: dict[str, list] = {}
        for chunk in chunks:
            if not chunk.embeddings:
                continue
            for model_name, vector in chunk.embeddings.items():
                by_model.setdefault(model_name, []).append({
                    "id": chunk.id,
                    "values": vector,
                    "metadata": {
                        "text": chunk.text,
                        "source_url": chunk.source_url or "",
                        "title": chunk.title or "",
                        "chunk_index": chunk.chunk_index,
                        "processed_document_id": chunk.processed_document_id,
                    },
                })

        for model_name, records in by_model.items():
            if model_name not in self._indexes:
                raise RuntimeError(
                    f"Index for '{model_name}' not set up. Call setup(embedder) first."
                )
            self._indexes[model_name].upsert(vectors=records)

    def query(self, embedder: BaseEmbedder, question: str, k: int = 5) -> list[dict]:
        model_name = embedder.name
        if model_name not in self._indexes:
            raise RuntimeError(
                f"Index for '{model_name}' not set up. Call setup(embedder) first."
            )
        vector = embedder.embed_query(question)
        results = self._indexes[model_name].query(
            vector=vector,
            top_k=k,
            include_metadata=True,
        )
        return [match.metadata for match in results.matches]


def _index_name(model_name: str) -> str:
    # Pinecone index names: lowercase, alphanumeric + hyphens, max 45 chars
    name = model_name.lower().replace("_", "-").replace("/", "-").replace(".", "-")
    return f"hatchbot-{name}"[:45]