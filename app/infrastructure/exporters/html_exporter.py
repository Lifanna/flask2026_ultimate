from app.infrastructure.documents.html_document import HTMLDocument
from app.infrastructure.exporters.abstract_exporter import AbstractExporter


class HTMLExporter(AbstractExporter):
    def create_document(self) -> HTMLDocument:
        return HTMLDocument()
