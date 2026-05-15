from langchain_openai import ChatOpenAI


class ChatOpenAIClient:
    def __init__(self, model_name: str, temperature: float = 0.2):
        self._model_name = model_name
        self._temperature = temperature
        self._llm = ChatOpenAI(model_name=model_name, temperature=temperature)

    def generate(self, prompt: str) -> str:
        return self._llm.invoke(prompt).content
