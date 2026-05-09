"""Тести лабораторної №7 через POM (Playwright + Python + pytest)."""
import pytest

from pages.todo_page import TodoPage


@pytest.mark.lab7
def test_positive_add_todo(page):
    todo = TodoPage(page)
    todo.open()
    todo.add_item("POM framework lab 7")
    todo.expect_item_visible("POM framework lab 7")


@pytest.mark.lab7
def test_negative_spaces_only_no_item(page):
    todo = TodoPage(page)
    todo.open()
    todo.add_item("   ")
    todo.expect_list_empty()
