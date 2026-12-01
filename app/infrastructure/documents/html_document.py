from html import escape
from app.infrastructure.documents.abstract_document import AbstractDocument


class HTMLDocument(AbstractDocument):
    extension = "html"
    mimetype = "text/html"

    def generate(self, products) -> bytes:
        headers = "".join(f"<th>{escape(h)}</th>" for h in self.headers)
        rows = "".join("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row) + "</tr>" for row in self.rows(products))
        return (
            '<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">'
            '<title>Товары</title><style>body{font-family:sans-serif;margin:32px}'
            'table{border-collapse:collapse}th,td{border:1px solid #ccc;padding:10px}'
            'th{background:#eee}</style></head><body><h1>Товары</h1>'
            f'<table><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table>'
            '</body></html>'
        ).encode("utf-8")
