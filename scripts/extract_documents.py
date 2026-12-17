import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from pathlib import Path

from ai.ingestion.pdf_extractor import PDFExtractor
from ai.ingestion.serializer import DocumentSerializer


RAW_DIR = Path("documents/raw")
PROCESSED_DIR = Path("documents/processed")


def main():
    extractor = PDFExtractor()
    serializer = DocumentSerializer()

    pdf_files = sorted(RAW_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF documents found.")
        return

    for pdf_file in pdf_files:
        print(f"\nProcessing: {pdf_file.name}")

        document = extractor.extract_document(pdf_file)

        output_file = serializer.save_json(
            document,
            PROCESSED_DIR,
        )

        print(f"Pages extracted: {len(document.pages)}")
        print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()