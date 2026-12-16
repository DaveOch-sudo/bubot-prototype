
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
