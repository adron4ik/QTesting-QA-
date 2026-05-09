"""Юніт-тести для utils.helpers (pytest)."""
import pytest

from utils.helpers import is_positive_int_text, normalize_whitespace, safe_divide


@pytest.mark.lab8
class TestNormalizeWhitespace:
    def test_trims_edges(self):
        assert normalize_whitespace("  hello  ") == "hello"

    def test_collapses_internal_spaces(self):
        assert normalize_whitespace("a    b\t\nc") == "a b c"

    def test_empty_returns_empty(self):
        assert normalize_whitespace("") == ""
        assert normalize_whitespace("   ") == ""


@pytest.mark.lab8
class TestSafeDivide:
    def test_normal_division(self):
        assert safe_divide(10, 2) == 5.0

    def test_division_by_zero(self):
        assert safe_divide(1, 0) is None

    def test_negative_numbers(self):
        assert safe_divide(-9, 3) == -3.0


@pytest.mark.lab8
class TestIsPositiveIntText:
    def test_valid(self):
        assert is_positive_int_text("1") is True
        assert is_positive_int_text("42") is True

    def test_invalid_zero(self):
        assert is_positive_int_text("0") is False

    def test_invalid_float_or_sign(self):
        assert is_positive_int_text("-3") is False
        assert is_positive_int_text("3.14") is False

    def test_leading_zeros_rejected_for_multi_digit_rule(self):
        assert is_positive_int_text("007") is False
