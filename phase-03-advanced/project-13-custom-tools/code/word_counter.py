# word_counter.py — Python 字数统计脚本，将被包装为 OpenCode 工具
# word_counter.py — Python word counter, to be wrapped as an OpenCode tool


def count_words(filepath):
    """统计文件中的单词数 / Count words in a file"""
    try:
        with open(filepath, "r") as f:
            text = f.read()
        words = text.split()
        return f"File: {filepath}\nCharacters: {len(text)}\nWords: {len(words)}"
    except FileNotFoundError:
        return f"Error: File '{filepath}' not found"


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python counter.py <filepath>")
    else:
        print(count_words(sys.argv[1]))
