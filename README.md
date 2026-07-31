# Scrapy PEP - Асинхронный парсер документов PEP на базе фреймворка Scrapy.

[![Python](https://img.shields.io/badge/-Python-464646?style=flat&logo=Python&logoColor=ffffff&color=013220)](https://www.python.org/)
[![Scrapy](https://img.shields.io/badge/-Scrapy-464646?style=flat&logo=Scrapy&logoColor=ffffff&color=013220)](https://scrapy.org/)

## Описание проекта:

Парсер, собирающий информацию с сайта https://www.python.org/
- версии языка и авторы версий;
- статусы всех стандартов PEP.

Вся собранная информация сохраняется в файлы с расширением **.csv**:
- Информация о стандарте: номер, статус, автор(ы);
- Количество каждого статуса на сайте и общая сумма.

## Инструкция по развёртыванию:
1. Загрузите проект:
```
git clone git@github.com:NastyaBogalii/scrapy_parser_pep.git
```
- В дальнейшем вариации Python:
   ```python
   python (Windows)
   python3 (linux, macOS)
   ```

2. Создайте и активируйте виртуальное окружение
```
cd scrapy_parser_pep
python -m venv venv
source venv/bin/activate          # Linux / macOS
venv\Scripts\activate             # Windows
```

3. Установите зависимости
```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Запускаем парсер pep.
```
scrapy crawl pep
```

## Автор

* **ФИО:** Богалий Анастасия Валентиновна
* **Email:** [djessika1213@gmail.com](mailto:djessika1213@gmail.com)
* **GitHub:** [Анастасия Богалий](https://github.com/NastyaBogalii)