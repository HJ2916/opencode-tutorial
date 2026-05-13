## 项目 09：快捷键（自定义 /command）

**学习目标**：创建自定义命令，把重复的 Prompt 变成 `/快捷命令`。

### 练习 / Exercises

```bash
cd phase-02-config-rules/project-09-custom-commands/code/
opencode
```

#### 步骤 1：创建 /test 命令 / Create the /test command

在 `.opencode/commands/test.md`（创建这个文件）：

```markdown
---
description: Run tests and analyze failures
---

Run the tests with `!python -m pytest test_calc.py -v`.
Analyze any failures and suggest fixes.
```

保存后，在 OpenCode 中直接输入：

```
/test
```

AI 会读取命令模板，运行测试并分析结果。

#### 步骤 2：创建带参数的命令 / With arguments

创建 `.opencode/commands/function.md`：

```markdown
---
description: Add a new Python function to a file
---

Add a new Python function named $ARGUMENTS to @calc.py.
Include a docstring, type hints, and a simple test.
```

使用：

```
/function multiply
```

`$ARGUMENTS` 会被替换成 `multiply`。

#### 步骤 3：用 Shell 输出增强命令 / Inject shell output

创建 `.opencode/commands/status.md`：

```markdown
---
description: Show git status and recent changes
---

Current git status: !`git status --short`
Recent commits: !`git log --oneline -5`
```

使用：

```
/status
```

### 你学到了什么 / What You Learned

- ✅ 在 `.opencode/commands/` 目录下创建自定义命令
- ✅ 使用 `$ARGUMENTS` 传递参数
- ✅ 使用 `` !`command` `` 注入 Shell 输出
- ✅ 把重复工作变成一键完成
