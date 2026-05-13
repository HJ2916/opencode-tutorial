# temp_converter.py — 一个简单的温度转换函数
# temp_converter.py — A simple temperature conversion function


def celsius_to_fahrenheit(celsius):
    """将摄氏温度转换为华氏温度"""
    """Convert Celsius to Fahrenheit"""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """将华氏温度转换为摄氏温度"""
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    print("0°C =", celsius_to_fahrenheit(0), "°F")
    print("100°C =", celsius_to_fahrenheit(100), "°F")
    print("32°F =", fahrenheit_to_celsius(32), "°C")
