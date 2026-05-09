"""
Системні тести (чорна скринька): наскрізні сценарії без знання реалізації.

Методичка: окремий тест на бізнес-потік користувача + перевірки очікувань.
"""

import pytest

from pages.todo_page import TodoPage


@pytest.mark.lab10
@pytest.mark.system
def test_system_smoke_add_and_display_single_item(page):
    """Мінімальна перевірка готовності системи до роботи."""
    todo = TodoPage(page)
    todo.open()
    todo.add_item("Lab10 smoke item")
    todo.expect_item_visible("Lab10 smoke item")


@pytest.mark.lab10
@pytest.mark.system
def test_system_end_to_end_todo_filters_and_clear(page):
    """
    Наскрізний сценарій: додати → виконати (toggle) → фільтри → очистити виконані.
    Перевіряє узгоджену поведінку UI як єдиної системи.
    """
    todo = TodoPage(page)
    todo.open()

    todo.add_item("Alpha system task")
    todo.add_item("Beta system task")

    todo.expect_item_visible("Alpha system task")
    todo.expect_item_visible("Beta system task")

    todo.toggle_complete("Alpha system task")

    todo.filter_active()
    todo.expect_item_visible("Beta system task")
    todo.expect_item_hidden_or_absent("Alpha system task")

    todo.filter_completed()
    todo.expect_item_visible("Alpha system task")
    todo.expect_item_hidden_or_absent("Beta system task")

    todo.filter_all()
    todo.clear_completed()

    todo.expect_item_hidden_or_absent("Alpha system task")
    todo.expect_item_visible("Beta system task")
