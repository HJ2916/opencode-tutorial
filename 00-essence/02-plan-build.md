## 02 — Plan + Build 双代理模式 / Dual Agent Mode

> **一个只分析不动手（Plan），一个动手前先确认（Build）。**
> One agent analyzes without touching (Plan), one acts with confirmation (Build).

### 就像"先设计图纸再施工" / Like blueprints before construction

你有没有遇到过这种情况：
> "AI 直接改了代码，但它改的不是我想要的……"

传统聊天式 AI 只有一个模式：你说了它就直接做。
OpenCode 内置了**两个角色**，你用 **Tab 键** 切换：

Ever had the AI change code but not what you wanted?
Traditional AI chat has one mode: you ask, it does.
OpenCode has **two built-in agents**, switch with **Tab**:

| 模式 / Mode | Tab 键按几下 | 能做什么 | 不能做什么 |
|-------------|-------------|---------|-----------|
| **Build** | 默认 | 读写文件、执行命令 | 无限制 |
| **Plan** | 按 1 次 Tab | 读文件、搜索、分析 | ❌ 不能写文件、不能执行命令 |

### 典型工作流 / Typical workflow

```
1. 你在 Build 模式下说：    "帮我优化这个函数"
2. AI 直接改了代码          ← 有风险！可能不是你想要的
```

**更好的做法 / Better approach：**

```
1. 按 Tab 切到 Plan 模式
2. 说：                    "分析这个函数，告诉我怎么优化"
3. Plan 看完代码说：        "建议改成……，改为 O(n) 复杂度"
4. 你满意方案
5. 按 Tab 切回 Build 模式
6. 说：                    "刚才那个优化方案，实施吧"
7. Build 改代码，展示 diff   ← 安全可靠
```

### 什么时候用 Plan / When to use Plan

- 接手陌生项目时："帮我理解这个模块"
- 代码审查时："检查这段代码的安全问题"
- 重构前："分析这些文件，制定重构方案"
- 学习时："解释这段代码是做什么的"

### 什么时候用 Build / When to use Build

- 你很清楚要什么时："给 utils.py 加一个 format_date 函数"
- 已经用 Plan 确认方案后
- 简单明确的修改
