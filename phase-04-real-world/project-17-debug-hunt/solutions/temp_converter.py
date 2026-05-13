# temp_converter.py — After bug fixes
# temp_converter.py — Bug 修复后的版本


def celsius_to_fahrenheit(celsius):
    """将摄氏温度转换为华氏温度"""
    """Convert Celsius to Fahrenheit"""
    return celsius * 9 / 5 + 32  # Fixed: 32, not 30


def fahrenheit_to_celsius(fahrenheit):
    """将华氏温度转换为摄氏温度"""
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5 / 9


def is_freezing(temp):
    """判断温度是否在冰点以下"""
    """Check if temp is at or below freezing"""
    return temp <= 0


def main():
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
