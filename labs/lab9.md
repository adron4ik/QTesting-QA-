# Лабораторна робота №9

## Тема
ПРАКТИЧНА РОЗРОБКА АВТОМАТИЗОВАНИХ ІНТЕГРАЦІЙНИХ ТЕСТІВ.

## Мета
Здобути навички автоматизованого інтеграційного тестування в існуючому фреймворку автоматизації тестування з використанням Playwright на Python.

## Реалізація
- `labs/lab9/utils/api_client.py` — REST-клієнт (`requests`);
- `labs/lab9/tests/integration/test_api.py` — інтеграційні тести;
- Playwright: `APIRequestContext` через `conftest.py` (без браузерного UI).

## Запуск

```powershell
cd c:\Users\mrsai\OneDrive\Desktop\labsTesting\labs\lab9
python -m pip install -r requirements.txt
python -m playwright install
python -m pytest tests\integration -v
```

Увага: тести звертаються до `https://jsonplaceholder.typicode.com` — потрібна мережа.

## Звіт
`docs/lab9_report.docx` — генерація:

```powershell
python tools\build_lab9_report.py
```
