
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "documents" / "processed"


document_name = "joining-instructions-for-2026-2027-academic-year_.json"
page_number = 1

file_path = PROCESSED_DIR / document_name

with file_path.open("r", encoding="utf-8") as file:
    document = json.load(file)

page = next(
    page for page in document["pages"]
    if page["page_number"] == page_number
)

print(f"DOCUMENT: {document['source_file']}")
print(f"PAGE: {page['page_number']}")
print(f"METHOD: {page['method']}")
print("=" * 60)
print(page["text"])
