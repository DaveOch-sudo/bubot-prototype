
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


class NVIDIAEmbeddingProvider:

    def __init__(self):
        api_key = os.getenv("NVIDIA_API_KEY")

        if not api_key:
            raise RuntimeError("NVIDIA_API_KEY was not found.")

        self.model = os.getenv(
            "NVIDIA_EMBEDDING_MODEL",
            "nvidia/nemotron-3.5-embed-1b",
        )

        self.client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=api_key,
        )

    def embed(self, text: str, input_type: str = "passage") -> list[float]:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        if input_type not in ("passage", "query"):
            raise ValueError("input_type must be 'passage' or 'query'.")

        response = self.client.embeddings.create(
            model=self.model,
            input=text,
            extra_body={
                "input_type": input_type,
                "encoding_format": "float",
                "dimensions": 2048,
            },
        )

        return response.data[0].embedding


    def embed_batch(
        self,
        texts: list[str],
        input_type: str = "passage",
    ) -> list[list[float]]:

        if not texts:
            return []

        if any(not text or not text.strip() for text in texts):
            raise ValueError("All texts must be non-empty.")

        if input_type not in ("passage", "query"):
            raise ValueError("input_type must be 'passage' or 'query'.")

        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
            extra_body={
                "input_type": input_type,
                "encoding_format": "float",
                "dimensions" : 2048,
            },
        )

        # The API may return embeddings in a different order.
        ordered = sorted(response.data, key=lambda item: item.index)

        return [item.embedding for item in ordered]
