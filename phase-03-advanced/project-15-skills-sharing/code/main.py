# main.py — 用于技能审查练习的 Python 代码
# main.py — Python code for skill review exercise

def read_file(filename):
    f = open(filename, "r")  # Missing try/finally
    data = f.read()
    return data


def process(data):
    result = 0
    for i in data:
        result = result + i
    return result


class myclass:  # Should be MyClass (PEP 8)
    def __init__(self, x, y):
        self.x = x
        self.y = y
