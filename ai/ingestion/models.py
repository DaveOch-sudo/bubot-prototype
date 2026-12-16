
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class TextBlock:
    text: str
    confidence: Optional[float] = None
    coordinates: Optional[list] = None


@dataclass
class ExtractedPage:
    page_number: int
    method: str
    text: str
    blocks: list[TextBlock] = field(default_factory=list)


@dataclass
class ExtractedDocument:
    source_file: str
    pages: list[ExtractedPage] = field(default_factory=list)
