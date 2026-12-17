import json
from pathlib import Path
from dataclasses import asdict

from ai.ingestion.models import ExtractedDocument


class DocumentSerializer:

    def save_json(self, document: ExtractedDocument, output_dir):
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        output_file = output_dir / (
            Path(document.source_file).stem + ".json"
        )

        document_data = asdict(document)

        with output_file.open("w", encoding="utf-8") as file:
            json.dump(
                document_data,
                file,
                ensure_ascii=False,
                indent=4,
            )

        return output_file