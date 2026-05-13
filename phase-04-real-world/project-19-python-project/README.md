## 项目 19：项目骨架（完整 Python 项目配置）

**学习目标**：为一个完整的 Python 项目配置所有 OpenCode 设施。

### 练习 / Exercises

```bash
cd phase-04-real-world/project-19-python-project/code/
opencode
```

#### 步骤 1：运行 /init 生成规则 / Generate rules

```
/init
```

#### 步骤 2：配置自定义命令 / Configure commands

创建 `.opencode/commands/lint.md`：

```markdown
---
description: Lint all Python files with ruff
---

Run `ruff check .` in the project root and fix any issues it finds.
If there are no issues, report success.
```

创建 `.opencode/commands/format.md`：

```markdown
---
description: Format all Python files with black
---

Run `black .` to format all Python files, then show the diff.
```

#### 步骤 3：配置权限 / Configure permissions

编辑 `opencode.json`（在项目根目录）：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "permission": {
    "bash": {
      "*": "ask",
      "python *": "allow",
      "pytest *": "allow",
      "ruff *": "allow",
      "black *": "allow",
      "ls *": "allow"
    },
    "edit": "ask"
  }
}
```

#### 步骤 4：配置格式化器 / Configure formatter

```json
{
  "formatter": {
    "ruff": {
      "command": ["ruff", "format", "$FILE"],
      "extensions": [".py"]
    }
  }
}
```

#### 步骤 5：验证配置 / Verify

```
Run `/lint` then `/format`.
# 运行 /lint 再运行 /format。
```

### 你学到了什么 / What You Learned

- ✅ 完整的项目级 OpenCode 配置
- ✅ `/init` + 自定义命令 + 权限 + 格式化器
- ✅ 配置可以提交 Git 共享给团队
- ✅ 项目配置覆盖全局配置
