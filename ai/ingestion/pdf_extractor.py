
from pathlib import Path

import pypdfium2 as pdfium
from pypdf import PdfReader
from rapidocr import RapidOCR

from ai.ingestion.models import (
    TextBlock,
    ExtractedPage,
    ExtractedDocument,
)


class PDFExtractor:
    def __init__(self):
        self.ocr = RapidOCR()


    def extract_native_text(self, page):
        text = page.extract_text()

        if not text:
            return ""

        return text.strip()

    def extract_ocr_text(self, pdf_document, page_index):
        page = pdf_document[page_index]

        image = page.render(scale=1.5).to_numpy()

        result = self.ocr(image)

        blocks = []

        for text, confidence, coordinates in zip(
            result.txts,
            result.scores,
            result.boxes,
        ):
            blocks.append(
                TextBlock(
                    text=text,
                    confidence=float(confidence),
                    coordinates=coordinates.tolist(),
                )
            )

        combined_text = "\n".join(
            block.text for block in blocks
        )

        return combined_text, blocks


    def extract_page(self, pdf_page, pdf_document, page_index):
        native_text = self.extract_native_text(pdf_page)

        if len(native_text) >= 50:
            return ExtractedPage(
                page_number=page_index + 1,
                method="pypdf",
                text=native_text,
            )

        ocr_text, blocks = self.extract_ocr_text(
            pdf_document,
            page_index,
        )

        return ExtractedPage(
            page_number=page_index + 1,
            method="rapidocr",
            text=ocr_text,
            blocks=blocks,
        )


    def extract_document(self, file_path):
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {file_path}"
            )

        reader = PdfReader(str(file_path))
        pdf_document = pdfium.PdfDocument(str(file_path))

        pages = []

        try:
            for page_index, pdf_page in enumerate(reader.pages):
                extracted_page = self.extract_page(
                    pdf_page,
                    pdf_document,
                    page_index,
                )

                pages.append(extracted_page)

        finally:
            pdf_document.close()

        return ExtractedDocument(
            source_file=file_path.name,
            pages=pages,
        )
