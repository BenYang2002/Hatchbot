from answering.retriever import Retriever
from answering.llm import ChatOpenAIClient

DEFAULT_MODELS: dict[str, ChatOpenAIClient] = {
    "free": ChatOpenAIClient("gpt-4o-mini"),
    "premium": ChatOpenAIClient("gpt-4o"),
}

class Genarator:
    def __init__(self, retriever: Retriever, models: dict[str, ChatOpenAIClient] = DEFAULT_MODELS):
        self._retriever = retriever
        self._models = models

    def generate(self, question: str, k: int = 5, user_tier: str = "free") -> str:
        _query_metadatas = self._retriever.query(question, k, user_tier)
        _context = [metadata["text"] for metadata in _query_metadatas]
        _prompt = f"User question: {question}\nContext: {', '.join(_context)}\n"
        if user_tier not in self._models:
            user_tier = "free"
        return self._models[user_tier].generate(_prompt)