from __future__ import annotations

from preprocessing.extraction.base import BaseExtractor
from preprocessing.extraction.html_extractor import TrafilaturaExtractor
from preprocessing.extraction.pdf_extractor import PyMuPDFExtractor
from preprocessing.models import ContentType

_EXTRACTORS: dict[ContentType, BaseExtractor] = {
    ContentType.html: TrafilaturaExtractor(),
    ContentType.pdf: PyMuPDFExtractor(),
}


def get_extractor(content_type: ContentType) -> BaseExtractor:
    extractor = _EXTRACTORS.get(content_type)
    if extractor is None:
        raise ValueError(f"No extractor registered for content type: {content_type}")
    return extractor