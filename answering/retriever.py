from indexing.embeddings.base import BaseEmbedder
from indexing.vector_store.base import BaseVectorStore
from indexing.embeddings.collection import EmbeddingCollection

class Retriever:
    def __init__(self, embedders: EmbeddingCollection, vector_store: BaseVectorStore):
        self._vector_store = vector_store
        self._embedders : dict[str, BaseEmbedder] = {
            "free": EmbeddingCollection().get_embedder()[0],
            "premium": EmbeddingCollection().get_embedder()[1],
        }

    def query(self, question: str, k: int = 5, user_tier: str = "free") -> list[dict]:
        if user_tier not in self._embedders:
            user_tier = "free"
        return self._vector_store.query(self._embedders[user_tier], question, k)

