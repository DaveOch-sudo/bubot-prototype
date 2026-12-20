

from dataclasses import dataclass


@dataclass
class TextChunk:
    source_file: str
    page_number: int
    chunk_number: int
    text: str


class DocumentChunker:

    def __init__(self, chunk_size=1000, overlap=150):
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be non-negative and smaller than chunk size."
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    
    def chunk_page(self, document, page):
        text = page["text"].strip()

        if not text:
            return []

        chunks = []
        start = 0
        chunk_number = 1

        while start < len(text):
            end = min(start + self.chunk_size, len(text))

            if end < len(text):
                # Find the last word boundary before the limit.
                boundary = text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary
                else:
                    boundary = text.find(" ", end)
                    if boundary != -1:
                        end = boundary

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append(
                    TextChunk(
                        source_file=document["source_file"],
                        page_number=page["page_number"],
                        chunk_number=chunk_number,
                        text=chunk_text,
                    )
                )

                chunk_number += 1

            if end >= len(text):
                break

            # Calculate the next starting position.
            next_start = max(start + 1, end - self.overlap)

            # Move forward to the next word boundary.
            boundary = text.find(" ", next_start)

            if boundary != -1:
                next_start = boundary + 1

            start = next_start

        return chunks


    def chunk_document(self, document):
        all_chunks = []

        for page in document["pages"]:
            page_chunks = self.chunk_page(document, page)
            all_chunks.extend(page_chunks)

        return all_chunks
