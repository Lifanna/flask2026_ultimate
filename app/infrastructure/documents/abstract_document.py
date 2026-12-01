from abc import ABC, abstractmethod


class AbstractDocument(ABC):
    extension: str
    mimetype: str
    headers = ("ID", "Товар", "Категория", "Цена, тенге", "Количество")

    @staticmethod
    def rows(products):
        return [(p["id"], p["name"], p["category"], p["price"], p["quantity"]) for p in products]

    @abstractmethod
    def generate(self, products) -> bytes:
        pass
