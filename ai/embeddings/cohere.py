
import os
from pathlib import Path

import cohere
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


class CohereEmbeddingProvider:
    def __init__(self):
        api_key = os.getenv("COHERE_API_KEY")

        if not api_key:
            raise RuntimeError("COHERE_API_KEY was not found.")

        self.model = os.getenv(
            "COHERE_EMBEDDING_MODEL",
            "embed-v5.0-fast",
        )

        self.client = cohere.ClientV2(api_key=api_key)

    def embed(self, text: str, input_type: str = "passage") -> list[float]:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        if input_type not in ("passage", "query"):
            raise ValueError("input_type must be 'passage' or 'query'.")

        cohere_input_type = (
            "search_document" if input_type == "passage"
            else "search_query"
        )

        response = self.client.embed(
            model=self.model,
            texts=[text],
            input_type=cohere_input_type,
            embedding_types=["float"],
            output_dimension=2048,
        )

        return response.embeddings.float[0]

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

        cohere_input_type = (
            "search_document" if input_type == "passage"
            else "search_query"
        )

        response = self.client.embed(
            model=self.model,
            texts=texts,
            input_type=cohere_input_type,
            embedding_types=["float"],
            output_dimension=2048,
        )

        return response.embeddings.float
