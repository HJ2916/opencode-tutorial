## 项目 16：造轮子（从零开发命令行 TODO 应用）

**学习目标**：用 OpenCode 从零开始完整开发一个 Python CLI 工具，
体验需求分析 → 设计 → 编码 → 测试的全流程。

### 练习 / Exercises

```bash
cd phase-04-real-world/project-16-build-cli/code/
opencode
```

#### 步骤 1：规划 / Plan

按 Tab 切到 **Plan 模式**：

```
Plan a CLI todo application in Python. It should:
- Use argparse for command-line argument parsing
- Store tasks in a JSON file
- Support: add, list, done, delete tasks
- Each task has: id, text, done (boolean)

Give me the file structure and function designs.
Don't write any code yet.
# 用 Plan 模式规划一个 TODO CLI 应用。
# 列出文件结构和函数设计，先不写代码。
```

#### 步骤 2：实现 / Implement

按 Tab 切回 **Build 模式**：

```
Implement the TODO CLI app according to the plan we just discussed.
Create a single file `todo.py` with all the functionality.
# 按照刚才讨论的方案实现 TODO CLI。
# 创建 todo.py 包含所有功能。
```

#### 步骤 3：添加测试 / Add tests

```
Add tests for the todo app in `test_todo.py`. Test these cases:
- Adding a task
- Listing tasks  
- Marking a task as done
- Deleting a task
# 为 TODO 应用添加测试。
```

#### 步骤 4：运行测试 / Run tests

```
/test
```

（如果你创建了 `/test` 命令）或直接说：

```
Run `python -m pytest test_todo.py -v` and fix any failures.
```

### 你学到了什么 / What You Learned

- ✅ Plan 模式做需求分析和设计
- ✅ Build 模式逐步实现
- ✅ 同时创建测试
- ✅ 完整的从零开发工作流

### 预期结果 / Expected result

你最终应该有一个可运行的 TODO 应用：

```bash
python todo.py add "Learn OpenCode"
python todo.py list
python todo.py done 1
python todo.py delete 1
```
