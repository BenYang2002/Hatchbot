from __future__ import annotations

from indexing.embeddings.base import BaseEmbedder


class OpenAIEmbedder(BaseEmbedder):
    def __init__(self, model_name: str = "text-embedding-3-small"):
        from langchain_openai import OpenAIEmbeddings
        self.name = model_name
        self._lc = OpenAIEmbeddings(model=model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._lc.embed_documents(texts)

    def embed_query(self, text: str) -> list[float]:
        return self._lc.embed_query(text)

    def as_langchain(self):
        return self._lc
