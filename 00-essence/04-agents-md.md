## 04 — AGENTS.md 规则系统 / Rules System

> **AGENTS.md 就是你的"给 AI 看的公司规章"。**
> AGENTS.md is your "company handbook for AI."

### 就像教新同事规矩 / Like onboarding a new teammate

当一个新同事加入你的团队，你会告诉他：
> "我们项目用 pnpm，测试用 vitest，代码风格是 ESLint standard。"

OpenCode 也一样。`AGENTS.md` 放在项目根目录，OpenCode 启动时自动读取，
然后 AI 会全程遵守这些规则。

### 最简单的 AGENTS.md / Minimal example

```markdown
# My Python Project

## Code Standards
- Use snake_case for variables and functions
- Write type hints for all function parameters and return values
- Maximum line length: 88 characters (Black formatter default)

## Testing
- Run tests with: pytest
- Always write tests for new functions

## Commands
- Install: pip install -e ".[dev]"
- Lint: ruff check .
- Format: black .
```

### 怎么创建 / How to create

**方法 1**：在 OpenCode 中输入 `/init`，AI 自动分析项目生成

**方法 2**：手动创建 `AGENTS.md` 文件

**方法 3**：在 `opencode.json` 中用 `instructions` 字段引用多个规则文件

### 你也可以有全局规则 / Global rules

放在 `~/.config/opencode/AGENTS.md` —— 所有项目都生效。
适合写个人偏好，比如 "你叫我的名字时，用中文回复"。

### 为什么重要 / Why it matters

- **一致性**：每次用 OpenCode 的行为都一样
- **团队共享**：AGENTS.md 提交到 Git，整个团队共享
- **减少重复**：不用每次都告诉 AI "用 pytest，不用 unittest"
- **渐进完善**：项目变复杂，规则也可以逐渐增加
