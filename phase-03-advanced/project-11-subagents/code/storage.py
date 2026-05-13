# storage.py — 笔记存储模块
# storage.py — Note storage module

import json
import os

DATA_FILE = "notes.json"


def load_notes():
    """从 JSON 文件加载笔记"""
    """Load notes from a JSON file"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_note(text):
    """保存一条新笔记到 JSON 文件"""
    """Save a new note to the JSON file"""
    notes = load_notes()
    notes.append(text)
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=2)


# TODO: Add a delete_note(index) function
# TODO: 添加一个 delete_note(index) 函数
# TODO: Add a get_note_count() function that returns len(notes)
# TODO: 添加一个 get_note_count() 函数返回笔记数量
