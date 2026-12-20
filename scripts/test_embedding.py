
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ai.embeddings.nvidia import CohereEmbeddingProvider


def main():
    provider = CohereEmbeddingProvider()

    texts = [
        "Nagongera Campus is located along Tororo-Busolwe access road.",
        "Busitema University has several campuses across Uganda.",
        "The Faculty of Health Sciences is located at Kabwangasi Campus.",
    ]

    embeddings = provider.embed_batch(texts, input_type="passage")

    print("MODEL:", provider.model)
    print("INPUT COUNT:", len(texts))
    print("EMBEDDING COUNT:", len(embeddings))

    for index, embedding in enumerate(embeddings, start=1):
        print(f"Embedding {index}: {len(embedding)} dimensions")


if __name__ == "__main__":
    main()
