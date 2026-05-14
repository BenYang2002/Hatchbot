from abc import ABC, abstractmethod


class BaseEmbedder(ABC):
    name: str  # model identifier, stored on ChunkDocument for collection routing

    @abstractmethod
    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...

    @abstractmethod
    def embed_query(self, text: str) -> list[float]: ...

    @abstractmethod
    def as_langchain(self):
        """Return the underlying langchain Embeddings object for langchain-native components."""
        ...
