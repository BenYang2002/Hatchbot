from .base import BaseEmbedder
from .huggingface import HuggingFaceEmbedder
from .openai import OpenAIEmbedder


class EmbeddingCollection:
    def __init__(self):
        self.embedders: list[BaseEmbedder] = []
        self.embedders.append(HuggingFaceEmbedder())
        self.embedders.append(OpenAIEmbedder())

    def get_embedder(self) -> list[BaseEmbedder]:
        return self.embedders
