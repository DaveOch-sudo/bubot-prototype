from pypdf import PdfReader
from pathlib import Path

PDF_DIRECTORY = Path("documents/raw")

for pdf_path in PDF_DIRECTORY.glob("*.pdf"):
    print(f"\n{'=' * 60}")
    print(f"FILE: {pdf_path.name}")

    reader = PdfReader(pdf_path)

    print(f"Pages: {len(reader.pages)}")
    print(f"File size: {pdf_path.stat().st_size / (1024 * 1024):.2f} MB")

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        print(f"\nPage {page_number}:")
        print(f"Extracted characters: {len(text)}")
        print(f"Text preview: {text[:100]!r}")