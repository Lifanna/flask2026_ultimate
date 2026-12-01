from abc import ABC, abstractmethod
from app.infrastructure.documents.abstract_document import AbstractDocument


class AbstractExporter(ABC):
    @abstractmethod
    def create_document(self) -> AbstractDocument:
        """Factory method implemented by concrete exporters."""
        pass

    def process(self, products) -> bytes:
        document = self.create_document()
        return document.generate(products)
