# Лабораторна робота №7

## Тема
РОЗРОБКА БАЗОВИХ КОМПОНЕНТІВ ФРЕЙМВОРКІВ АВТОМАТИЗАЦІЇ.

## Мета
Здобути навички імплементації фреймворків автоматизації тестування з використанням Playwright на Python на основі моделі об'єктів сторінок (POM).

## Суть
Перейти від «плоских» сценаріїв до підтримуваної структури: `config/`, `pages/`, `tests/`, `utils/`, базові налаштування та Page Object для сторінки.

## Код проєкту
Каталог: `labs/lab7/`.

## Запуск тестів

```powershell
cd c:\Users\mrsai\OneDrive\Desktop\labsTesting\labs\lab7
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Запуск з видимим браузером:

```powershell
pytest -v --headed
```

## Звіт
Файл Word / Google Docs: `docs/lab7_report.docx` (генерація: `python tools\build_lab7_report.py`).
