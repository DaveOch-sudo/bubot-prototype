
from django.db import models
from pgvector.django import VectorField


class DocumentChunk(models.Model):
    source_file = models.CharField(max_length=255)
    page_number = models.PositiveIntegerField()
    chunk_number = models.PositiveIntegerField()

    text = models.TextField()

    embedding = VectorField(dimensions=2048)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["source_file", "page_number", "chunk_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["source_file", "page_number", "chunk_number"],
                name="unique_document_chunk",
            )
        ]

    def __str__(self):
        return (
            f"{self.source_file} - "
            f"Page {self.page_number} - "
            f"Chunk {self.chunk_number}"
        )
