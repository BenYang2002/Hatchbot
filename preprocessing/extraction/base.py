from __future__ import annotations

from abc import ABC, abstractmethod

from preprocessing.models import ProcessedDocument, RawDocument


class BaseExtractor(ABC):

    @abstractmethod
    def extract(self, raw_doc: RawDocument) -> ProcessedDocument:
        """Convert a RawDocument into a ProcessedDocument with markdown content."""
        ...
