
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ai.ingestion.pipeline import IngestionPipeline


def main():
    processed_dir = PROJECT_ROOT / "documents" / "processed"

    pipeline = IngestionPipeline(batch_size=16)

    records = pipeline.process_directory(processed_dir)

    print("\n========== PIPELINE RESULTS ==========")
    print("TOTAL RECORDS:", len(records))

    if records:
        first = records[0]

        print("\nFIRST RECORD:")
        print("SOURCE:", first["source_file"])
        print("PAGE:", first["page_number"])
        print("CHUNK:", first["chunk_number"])
        print("TEXT LENGTH:", len(first["text"]))
        print("EMBEDDING DIMENSIONS:", len(first["embedding"]))


if __name__ == "__main__":
    main()
