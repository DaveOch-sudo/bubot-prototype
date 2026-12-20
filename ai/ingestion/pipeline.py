
from pathlib import Path

from ai.ingestion.chunker import DocumentChunker
from ai.embeddings.cohere import CohereEmbeddingProvider


class IngestionPipeline:

    def __init__(self, batch_size=16):
        if batch_size <= 0:
            raise ValueError("Batch size must be positive.")

        self.chunker = DocumentChunker()
        self.embedding_provider = CohereEmbeddingProvider()
        self.batch_size = batch_size

    def process_document(self, document):
        chunks = self.chunker.chunk_document(document)

        records = []

        for start in range(0, len(chunks), self.batch_size):
            batch = chunks[start:start + self.batch_size]

            texts = [chunk.text for chunk in batch]

            embeddings = self.embedding_provider.embed_batch(
                texts,
                input_type="passage",
            )

            for chunk, embedding in zip(batch, embeddings):
                records.append({
                    "source_file": chunk.source_file,
                    "page_number": chunk.page_number,
                    "chunk_number": chunk.chunk_number,
                    "text": chunk.text,
                    "embedding": embedding,
                })

        return records

    def process_directory(self, directory):
        directory = Path(directory)
        all_records = []

        for file_path in sorted(directory.glob("*.json")):
            import json

            with file_path.open("r", encoding="utf-8") as file:
                document = json.load(file)

            print(f"Processing: {document['source_file']}")

            records = self.process_document(document)

            print(f"Chunks embedded: {len(records)}")

            all_records.extend(records)

        return all_records
