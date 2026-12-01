from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font
from app.infrastructure.documents.abstract_document import AbstractDocument


class ExcelDocument(AbstractDocument):
    extension = "xlsx"
    mimetype = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    def generate(self, products) -> bytes:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Товары"
        sheet.append(self.headers)
        for row in self.rows(products):
            sheet.append(row)
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for column, width in zip("ABCDE", (8, 38, 25, 18, 16)):
            sheet.column_dimensions[column].width = width
        for row in sheet.iter_rows(min_row=2, min_col=4, max_col=4):
            row[0].number_format = '#,##0.00'
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        output = BytesIO()
        workbook.save(output)
        return output.getvalue()
