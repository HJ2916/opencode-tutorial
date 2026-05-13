# app.py — 极简笔记应用主程序
# app.py — Minimal note-taking app entry point

from storage import load_notes, save_note


def main():
    """主函数：显示已有笔记，添加新笔记"""
    """Main function: show existing notes, add a new one"""
    notes = load_notes()

    print("=== My Notes ===")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note}")

    text = input("\nNew note (or press Enter to skip): ")
    if text:
        save_note(text)
        print("Note saved!")


if __name__ == "__main__":
    main()
