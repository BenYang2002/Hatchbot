from abc import ABC, abstractmethod

from indexing.embeddings.base import BaseEmbedder
from preprocessing.models import ChunkDocument


class BaseVectorStore(ABC):

    def __init__(self, cloud: str, region: str) -> None:
        self._indexes: dict[str, any] = {}
        self._cloud: str = cloud
        self._region: str = region

    @abstractmethod
    def setup(self, embedder: BaseEmbedder) -> None:
        """Create the index for this embedder if it doesn't exist, then connect to it."""
        ...

    @abstractmethod
    def upsert(self, chunks: list[ChunkDocument]) -> None:
        """Insert or update all chunks into their respective indexes."""
        ...

    @abstractmethod
    def query(self, embedder: BaseEmbedder, question: str, k: int = 5) -> list[dict]:
        """Embed the question and return top-k matching chunks as metadata dicts."""
        ...
