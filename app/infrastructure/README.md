# Экспорт товаров: фабричный метод

`AbstractExporter.process(products)` вызывает фабричный метод `create_document()`
и затем `generate(products)` у документа. Конкретные экспортёры создают
соответствующие реализации `AbstractDocument`. Документы возвращают байты.

`/products/`: GET показывает таблицу, POST скачивает файл.
Поле формы `format`: `excel`, `pdf` или `html`.
Моковые данные: `app/presentation/products/routes.py`.

Зависимости: `python -m pip install -r requirements.txt`.

Для кириллицы в PDF используется Arial из Windows или DejaVu Sans из Linux.
На другой системе задайте `PRODUCTS_PDF_FONT` — путь к TrueType-шрифту
с поддержкой кириллицы.
