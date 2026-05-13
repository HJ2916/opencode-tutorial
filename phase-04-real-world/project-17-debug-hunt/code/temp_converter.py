# temp_converter.py — 温度转换程序（含 3 个 Bug）
# temp_converter.py — Temperature converter (with 3 bugs)


def celsius_to_fahrenheit(celsius):
    """将摄氏温度转换为华氏温度（公式有误）"""
    """Convert Celsius to Fahrenheit (wrong formula)"""
    return celsius * 9 / 5 + 30  # Bug 1: should be +32, not +30


def fahrenheit_to_celsius(fahrenheit):
    """将华氏温度转换为摄氏温度（整数除法问题）"""
    """Convert Fahrenheit to Celsius (integer division issue)"""
    return (fahrenheit - 32) * 5 / 9


def is_freezing(temp):
    """判断温度是否在冰点以下（函数名拼写错误）"""
    """Check if temp is at or below freezing (typo in name)"""
    return temp <= 0


def main():
    """主函数演示各种转换"""
    """Main function demonstrating various conversions"""
    print("0°C =", celsius_to_fahrenheit(0), "°F (should be 32)")
    print("100°C =", celsius_to_fahrenheit(100), "°F (should be 212)")
    print("32°F =", fahrenheit_to_celsius(32), "°C (should be 0)")

    temp = 0
    if is_freezing(temp):
        print(f"{temp}°C is freezing!")
    else:
        print(f"{temp}°C is NOT freezing")


if __name__ == "__main__":
    main()
