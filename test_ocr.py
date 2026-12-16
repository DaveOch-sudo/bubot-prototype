import pypdfium2 as pdfium
from rapidocr import RapidOCR

PDF_PATH = (
    "documents/raw/"
    "busitema-university-fhs-newsletter-28-09-2026-f.pdf"
)

# Render the first PDF page.
pdf = pdfium.PdfDocument(PDF_PATH)
page = pdf[0]
image = page.render(scale=1.5).to_numpy()
pdf.close()

# Initialise OCR using CPU execution.
ocr = RapidOCR()

# Recognise text.
result = ocr(image)

print("\n===== RECOGNISED TEXT =====\n")

for text, confidence in zip(result.txts, result.scores):
    status = "REVIEW" if confidence < 0.80 else "OK"

    print(f"[{status}] ({confidence:.3f}) {text}")