# calculator.py — 用于练习 undo/redo 的代码
# calculator.py — For undo/redo practice

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b


def power(base, exp):
    return base ** exp


if __name__ == "__main__":
    print("1 + 2 =", add(1, 2))
    print("2^10 =", power(2, 10))
