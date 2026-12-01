from app.infrastructure.documents.pdf_document import PDFDocument
from app.infrastructure.exporters.abstract_exporter import AbstractExporter


class PDFExporter(AbstractExporter):
    def create_document(self) -> PDFDocument:
        return PDFDocument()
