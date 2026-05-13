# calculator.py — After AI added power() and fixed divide()
# calculator.py — AI 添加了 power() 并修复了 divide()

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
    """Return a / b, with zero-division protection"""
    if b == 0:
        return "Error: division by zero"
    return a / b


def power(base, exp):
    """Return base raised to the power of exp"""
    return base ** exp


if __name__ == "__main__":
    print("1 + 2 =", add(1, 2))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 6 =", multiply(4, 6))
    print("8 / 2 =", divide(8, 2))
    print("2^10 =", power(2, 10))
