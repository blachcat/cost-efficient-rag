from .client import GeminiClient


class Generator:

    def __init__(self):

        self.client = GeminiClient()
        self.model = self.client.model

    def generate(
        self,
        prompt: str,
    ) -> str:

        return self.client.generate(prompt)