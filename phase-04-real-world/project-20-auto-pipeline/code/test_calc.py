# test_calc.py — 供 GitHub 自动审查用的测试文件
# test_calc.py — Test file for GitHub auto-review

import pytest


def add(a: int, b: int) -> int:
    """返回两数之和 / Return sum of two numbers"""
    return a + b


def divide(a: int, b: int) -> float:
    """返回两数之商 / Return quotient of two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


class TestCalc:

    def test_add(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0

    def test_add_large_numbers(self):
        assert add(1000000, 2000000) == 3000000

    def test_divide(self):
        assert divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        with pytest.raises(ValueError):
            divide(10, 0)

    def test_divide_negative(self):
        assert divide(-10, 2) == -5.0
