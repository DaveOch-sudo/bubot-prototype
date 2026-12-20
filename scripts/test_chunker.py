
import json
from pathlib import Path

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ai.ingestion.chunker import DocumentChunker


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "documents" / "processed"


def main():
    chunker = DocumentChunker()

    for file_path in sorted(PROCESSED_DIR.glob("*.json")):
        with file_path.open("r", encoding="utf-8") as file:
            document = json.load(file)

        chunks = chunker.chunk_document(document)

        print(f"\nDOCUMENT: {document['source_file']}")
        print(f"TOTAL PAGES: {len(document['pages'])}")
        print(f"TOTAL CHUNKS: {len(chunks)}")

        for chunk in chunks[:2]:
            print("\n--- SAMPLE CHUNK ---")
            print(f"Page: {chunk.page_number}")
            print(f"Chunk: {chunk.chunk_number}")
            print(f"Characters: {len(chunk.text)}")
            print(chunk.text[:300])


if __name__ == "__main__":
    main()
