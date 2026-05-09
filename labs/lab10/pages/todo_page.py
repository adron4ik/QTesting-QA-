"""Системні дії над демо TodoMVC (наскрізний користувацький сценарій)."""
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class TodoPage(BasePage):
    """Page Object для ендту-енд перевірок «чорної скриньки»."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open(self) -> None:
        self.page.goto("./", wait_until="domcontentloaded")

    def add_item(self, text: str) -> None:
        box = self.page.get_by_placeholder("What needs to be done?")
        box.fill(text)
        box.press("Enter")

    def toggle_complete(self, item_text: str) -> None:
        row = self.page.locator("ul.todo-list li").filter(has_text=item_text)
        row.get_by_role("checkbox").click()

    def filter_all(self) -> None:
        self.page.get_by_role("link", name="All").click()

    def filter_active(self) -> None:
        self.page.get_by_role("link", name="Active").click()

    def filter_completed(self) -> None:
        self.page.get_by_role("link", name="Completed").click()

    def clear_completed(self) -> None:
        self.page.get_by_role("button", name="Clear completed").click()

    def expect_item_visible(self, text: str) -> None:
        label = self.page.locator("ul.todo-list li label").filter(has_text=text)
        expect(label).to_be_visible(timeout=self.default_timeout_ms)

    def expect_item_hidden_or_absent(self, text: str) -> None:
        label = self.page.locator("ul.todo-list li label").filter(has_text=text)
        expect(label).to_have_count(0)
