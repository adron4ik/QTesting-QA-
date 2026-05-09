"""Сторінка демо TodoMVC — Page Object Model."""
from playwright.sync_api import Page, expect

from config.settings import DEFAULT_TIMEOUT_MS


class TodoPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        # При base_url .../todomvc/ навігація на "/" дає корінь домену — лишаємось у каталозі додатку
        self.page.goto("./", wait_until="domcontentloaded")

    def add_item(self, text: str) -> None:
        input_box = self.page.get_by_placeholder("What needs to be done?")
        input_box.fill(text)
        input_box.press("Enter")

    def expect_item_visible(self, text: str) -> None:
        label = self.page.locator("ul.todo-list li label").filter(has_text=text)
        expect(label).to_be_visible(timeout=DEFAULT_TIMEOUT_MS)

    def expect_list_empty(self) -> None:
        expect(self.page.locator("ul.todo-list li")).to_have_count(0)
