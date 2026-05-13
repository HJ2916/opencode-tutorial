# main.py — 主程序入口，调用其他模块
# main.py — Program entry point, calls other modules

from utils import add, multiply
from greetings import greet

def main():
    """主函数：演示导入和使用其他模块"""
    """Main function: demonstrates importing and using other modules"""
    x = 10
    y = 5

    result_add = add(x, y)
    result_mul = multiply(x, y)

    print(f"{x} + {y} = {result_add}")
    print(f"{x} * {y} = {result_mul}")

    message = greet("Student")
    print(message)

if __name__ == "__main__":
    main()
