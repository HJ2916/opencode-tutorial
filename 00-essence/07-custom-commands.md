## 07 — 自定义命令系统 / Custom Commands

> **把重复的 Prompt 变成 `/快捷命令`，一键执行。**
> Turn repetitive prompts into `/shortcuts`, one tap to run.

### 像微信小程序 / Like mini-programs

你每天都在做的事：
- 运行测试并检查结果
- 代码审查
- 创建新组件

把这些重复劳动变成自定义命令：

```
/test         → "运行 pytest，分析失败原因"
/review       → "审查最近的 git diff"
/lint         → "运行 ruff 并自动修复"
```

### 怎么创建 / How to create

在 `.opencode/commands/` 目录下创建一个 Markdown 文件：

`.opencode/commands/test.md`

```markdown
---
description: Run tests and analyze failures
agent: build
---

Run the full test suite with `!pytest -v` and analyze any failures.
Suggest fixes for each failed test.
```

然后只需在 OpenCode 中输入：

```
/test
```

### 带参数的命令 / Commands with arguments

`.opencode/commands/component.md`

```markdown
---
description: Create a new Python module
---

Create a new Python module named $ARGUMENTS.
Include a class with type hints, a __str__ method, and basic tests.
```

使用：

```
/component data_processor
```

`$ARGUMENTS` 会被替换为 `data_processor`。

### 内嵌 Shell 输出 / Inject shell output

用 `` !`command` `` 把终端输出嵌入 Prompt：

```markdown
---
description: Review recent changes
---

Recent git changes: !`git diff HEAD~5`

Review these changes for bugs and best practices.
```

### 内置命令 vs 自定义命令 / Built-in vs Custom

OpenCode 自带这些内置命令：
`/init`、`/undo`、`/redo`、`/share`、`/help`、`/new`、`/sessions`

你自定义的命令会跟它们并列，同名时自定义会覆盖内置。
