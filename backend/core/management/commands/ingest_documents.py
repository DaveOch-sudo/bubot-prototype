from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from core.services.document_store import DocumentStore

from ai.ingestion.pipeline import IngestionPipeline


class Command(BaseCommand):
    help = "Extract, chunk, embed and store institutional documents."

    def handle(self, *args, **options):
        project_root = Path(__file__).resolve().parents[4]
        processed_dir = project_root / "documents" / "processed"

        if not processed_dir.exists():
            raise CommandError(
                f"Processed documents directory not found: {processed_dir}"
            )

        self.stdout.write("Starting document ingestion...")

        pipeline = IngestionPipeline(batch_size=16)

        records = pipeline.process_directory(processed_dir)

        self.stdout.write(
            f"Successfully generated {len(records)} embeddings."
        )

        store = DocumentStore()
        saved_count = store.save_chunks(records)

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully stored {saved_count} document chunks."
            )
        )
