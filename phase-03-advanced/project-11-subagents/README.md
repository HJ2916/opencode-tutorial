## 项目 11：三头六臂（子代理 @ 协作）

**学习目标**：使用 @explore、@general、@scout 子代理并行工作。

### Python 代码说明

这是一个极简的 "笔记应用" —— 3 个文件，2 个已完成，1 个是 TODO：

- `app.py` — 主程序
- `storage.py` — 存储模块（已完成）
- `todo_features.py` — 待实现的功能（有 TODO 标记）

### 练习 / Exercises

```bash
cd phase-03-advanced/project-11-subagents/code/
opencode
```

#### 练习 A：用 @explore 快速搜索 / Explore for research

```
@explore find all TODO comments in this project and list them.
# @explore 找到项目中所有 TODO 注释并列出。
```

#### 练习 B：用 @scout 查外部文档 / Scout for docs

```
@scout I need to understand the json module in Python.
Look up how json.load() and json.dump() work.
# @scout 我需要了解 Python 的 json 模块。
# 查一下 json.load() 和 json.dump() 的用法。
```

#### 练习 C：用 @general 执行独立任务 / General for tasks

```
@general create a new file called config.py with:
- A constant DEFAULT_FILE = "notes.json"
- A function get_default_path() that returns this constant
# @general 创建一个 config.py 文件，包含一个常量和函数。
```

#### 练习 D：组合使用 / Combine all three

```
@explore find all functions in @app.py and @storage.py,
@general add a new function called `delete_note()` to @storage.py
# @explore 找出所有函数，
# @general 在 storage.py 中添加 delete_note() 函数。
```

### 你学到了什么 / What You Learned

- ✅ @explore 只读搜索，快速定位
- ✅ @scout 查阅外部文档和依赖
- ✅ @general 独立执行多步任务
- ✅ 多个子代理并行协作
