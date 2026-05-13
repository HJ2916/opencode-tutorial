# calc.py — 一个简单的计算器模块，有基本测试
# calc.py — A simple calculator module with basic tests

import pytest


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


# Test functions — 测试函数

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(1, 1) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
