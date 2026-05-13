# greetings.py — 问候语模块
# greetings.py — Greeting functions module


def greet(name):
    """返回问候语 / Return a greeting message"""
    return f"Hello, {name}! Welcome to the tutorial."


def greet_in_style(name, style="simple"):
    """返回不同风格的问候语 / Return a greeting with different styles"""
    if style == "simple":
        return f"Hi, {name}!"
    elif style == "formal":
        return f"Good day, {name}."
    elif style == "excited":
        return f"HELLO {name}!!! 🎉"
    else:
        return f"Hey {name}."
