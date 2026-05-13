## 项目 03：纸上谈兵（Plan 模式只分析不动手）

**学习目标**：使用 Plan 模式分析代码，只输出方案，不修改文件。

### Python 代码说明

`calculator.py` 包含一个简单的计算器，有 4 个函数。
其中有一个故意留下的 bug，等着你发现。

### 练习 / Exercises

进入 code 目录启动 OpenCode：

```bash
cd phase-01-foundation/project-03-plan-mode/code/
opencode
```

#### 步骤 1：在 Build 模式下先看看 / First, look in Build mode

```
Read @calculator.py and summarize what each function does.
# 读取 calculator.py，总结每个函数的作用。
```

#### 步骤 2：切换 Plan 模式 / Switch to Plan mode

按 **Tab 键** 切换到 Plan 模式（右下角会有 `Plan` 标识）。

#### 步骤 3：分析代码 / Analyze the code

```
Analyze @calculator.py for bugs. List all issues you find,
explain why each is a bug, and suggest how to fix it.
Do NOT modify the file — just tell me what's wrong.
# 分析 calculator.py 中的 bug。列出所有问题，
# 解释为什么是 bug，并建议修复方案。不要修改文件。
```

#### 步骤 4：验证 Plan 不会改代码 / Verify Plan won't edit

注意：Plan 模式下 AI 无法修改文件。如果你说 "fix it"，
AI 会拒绝，因为它被配置为只读模式。

### 你学到了什么 / What You Learned

- ✅ Plan 模式的作用：只分析，不修改
- ✅ Tab 键切换 Build / Plan 模式
- ✅ 用 Plan 模式做代码审查
- ✅ 安全地探索代码，零风险

### 预期输出 / Expected output

AI 应该告诉你 `calculator.py` 中的 bug（比如 `divide` 函数没有处理除零错误），
并给出修复建议，但**不会修改文件**。
