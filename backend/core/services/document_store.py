
from django.db import transaction

from core.models import DocumentChunk


class DocumentStore:

    @transaction.atomic
    def save_chunks(self, records):
        if not records:
            return 0

        chunks = [
            DocumentChunk(
                source_file=record["source_file"],
                page_number=record["page_number"],
                chunk_number=record["chunk_number"],
                text=record["text"],
                embedding=record["embedding"],
            )
            for record in records
        ]

        DocumentChunk.objects.bulk_create(
            chunks,
            batch_size=100,
            update_conflicts=True,
            unique_fields=[
                "source_file",
                "page_number",
                "chunk_number",
            ],
            update_fields=[
                "text",
                "embedding",
            ],
        )

        return len(chunks)
