# calculator.py — 简单的计算器（含一个 bug）
# calculator.py — A simple calculator (with a bug)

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
    return a / b  # Bug: 没有处理除零错误 / No zero-division handling


if __name__ == "__main__":
    print("1 + 2 =", add(1, 2))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 6 =", multiply(4, 6))
    print("8 / 0 =", divide(8, 0))  # 这行会崩溃 / This will crash!
