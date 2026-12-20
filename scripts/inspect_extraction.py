import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "documents" / "processed"


def load_documents():
    documents = []

    for file_path in sorted(PROCESSED_DIR.glob("*.json")):
        with file_path.open("r", encoding="utf-8") as file:
            document = json.load(file)

        documents.append(document)

    return documents

def inspect_page_text(documents):
    for document in documents:
        print(f"\nDOCUMENT: {document['source_file']}")

        for page in document["pages"]:
            character_count = len(page["text"])

            if character_count == 0:
                status = "EMPTY"
            elif character_count < 100:
                status = "LOW TEXT"
            else:
                status = "OK"

            print(
                f"Page {page['page_number']}: "
                f"{character_count} characters - {status}"
            )

def inspect_ocr_confidence(documents):
    for document in documents:
        print(f"\nDOCUMENT: {document['source_file']}")

        for page in document["pages"]:
            if page["method"] != "rapidocr":
                continue

            blocks = page["blocks"]

            if not blocks:
                print(f"Page {page['page_number']}: No OCR blocks")
                continue

            low_confidence = [
                block for block in blocks
                if block["confidence"] < 0.80
            ]

            print(
                f"Page {page['page_number']}: "
                f"{len(blocks)} blocks, "
                f"{len(low_confidence)} low-confidence blocks"
            )

def show_low_confidence_blocks(documents):
    for document in documents:
        for page in document["pages"]:
            if page["method"] != "rapidocr":
                continue

            low_confidence = [
                block for block in page["blocks"]
                if block["confidence"] < 0.80
            ]

            if not low_confidence:
                continue

            print(
                f"\n{document['source_file']} "
                f"- Page {page['page_number']}"
            )

            for block in low_confidence:
                print(
                    f"  Confidence: {block['confidence']:.3f}"
                    f" | Text: {block['text']}"
                )

if __name__ == "__main__":
    documents = load_documents()

    print("DOCUMENTS LOADED:", len(documents))

    inspect_page_text(documents)
    inspect_ocr_confidence(documents)
    show_low_confidence_blocks(documents)