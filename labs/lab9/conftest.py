"""Фікстури для інтеграційних тестів (HTTP API через Playwright request)."""

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def jsonplaceholder_api():
    """APIRequestContext без запуску вікна браузера (інтеграція з сервісом JSONPlaceholder)."""
    playwright = sync_playwright().start()
    context = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com",
        timeout=15000,
    )
    yield context
    context.dispose()
    playwright.stop()
