# Лабораторна 10 — системні (E2E) тести

## Структура (за методичкою)

- `config/environments/` — `dev.py`, `staging.py`, `prod.py`
- `pages/` — базова сторінка + Page Objects
- `tests/system/test_system.py` — системні сценарії

## Запуск

```powershell
cd labs\lab10
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
pytest tests\system -v
```

Інше середовище (береться модуль із `config/environments/`):

```powershell
$env:TEST_ENV = "staging"
pytest tests\system -v
```

З видимим браузером:

```powershell
pytest tests\system -v --headed
```
