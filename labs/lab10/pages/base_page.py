"""Базовий клас сторінки для POM."""
from playwright.sync_api import Page

from config.settings import DEFAULT_TIMEOUT_MS


class BasePage:
    """Спільне для сторінок: таймаут, посилання на Page."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.default_timeout_ms = DEFAULT_TIMEOUT_MS
