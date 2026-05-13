# calculator.py — 一个简单的计算器，用于演示项目配置
# calculator.py — A simple calculator for project config demo

import sys


def add(a,b):
    return a+b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a*b


def divide(a, b):
    if b == 0:
        return "Error"
    return a/b


def main():
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <num1> <op> <num2>")
        print("Example: python calculator.py 5 + 3")
        return

    a = float(sys.argv[1])
    op = sys.argv[2]
    b = float(sys.argv[3])

    ops = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if op in ops:
        result = ops[op](a, b)
        print(f"{a} {op} {b} = {result}")
    else:
        print(f"Unknown operator: {op}")


if __name__ == "__main__":
    main()
