"""Утилітарні функції для демонстрації юніт-тестування (лабораторна 8)."""


def normalize_whitespace(text: str) -> str:
    """Прибирає зайві пробіли з початку, кінця та всередині рядка (один пробіл між словами)."""
    return " ".join(text.split())


def safe_divide(a: float, b: float) -> float | None:
    """Частка a/b або None якщо b == 0 (уникнення делення на нуль)."""
    if b == 0:
        return None
    return a / b


def is_positive_int_text(value: str) -> bool:
    """Чи є рядок натуральним числом без знаку та без ведучих нулів (окрім нуля самого по собі)."""
    stripped = value.strip()
    if not stripped.isdigit():
        return False
    if stripped == "0":
        return False  # трактуємо «позитивне ціле» як > 0 для прикладу
    return not (len(stripped) > 1 and stripped.startswith("0"))
