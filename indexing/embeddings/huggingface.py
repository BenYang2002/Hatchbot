from __future__ import annotations

from indexing.embeddings.base import BaseEmbedder


class HuggingFaceEmbedder(BaseEmbedder):
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        from langchain_huggingface import HuggingFaceEmbeddings
        self.name = model_name
        self._lc = HuggingFaceEmbeddings(model_name=model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._lc.embed_documents(texts)

    def embed_query(self, text: str) -> list[float]:
        return self._lc.embed_query(text)

    def as_langchain(self):
        return self._lc
