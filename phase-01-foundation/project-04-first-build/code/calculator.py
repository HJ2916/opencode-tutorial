# calculator.py — 简单计算器，等待你加 power 函数
# calculator.py — Simple calculator, waiting for you to add power()

def add(a, b):
    """Return a + b"""
    return a + b


def subtract(a, b):
    """Return a - b"""
    return a - b


def multiply(a, b):
    """Return a * b"""
    return a * b


def divide(a, b):
    """Return a / b"""
    return a / b  # Bug: no zero-division handling


if __name__ == "__main__":
    print("1 + 2 =", add(1, 2))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 6 =", multiply(4, 6))
    print("8 / 2 =", divide(8, 2))
