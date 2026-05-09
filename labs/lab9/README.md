# Лабораторна 9 — інтеграційні API-тести

Потрібний **Інтернет** (JSONPlaceholder).

## Структура

- `utils/api_client.py` — клієнт на `requests`;
- `tests/integration/test_api.py` — інтеграційні тести (`requests` + Playwright `APIRequest`);
- `conftest.py` — фікстура `jsonplaceholder_api` для Playwright.

## Запуск

```powershell
cd labs\lab9
python -m pip install -r requirements.txt
python -m playwright install
python -m pytest tests/integration -v
```

Повний прогін каталогу `tests`:

```powershell
python -m pytest tests -v
```
