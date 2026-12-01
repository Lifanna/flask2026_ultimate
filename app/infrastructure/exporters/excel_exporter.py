from app.infrastructure.documents.excel_document import ExcelDocument
from app.infrastructure.exporters.abstract_exporter import AbstractExporter


class ExcelExporter(AbstractExporter):
    def create_document(self) -> ExcelDocument:
        return ExcelDocument()
