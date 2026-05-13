# OpenCode 实战教程 / Hands-on OpenCode Tutorial

> 从零开始，20 个项目彻底掌握 OpenCode 编程代理。
> Start from zero, master OpenCode through 20 hands-on projects.

## 这是什么？/ What is this?

这是一个面向**零基础新手**的 OpenCode 实战教程。你不需要了解 AI 编程代理，只需要会一点 Python（print、变量、函数就够了），就能在 20 个项目中一步步学会使用 OpenCode。

This is a hands-on tutorial for **absolute beginners**. You don't need AI coding agent experience — just basic Python (print, variables, functions) and you'll learn OpenCode step by step through 20 projects.

## 教程结构 / Structure

```
00-essence/              # 10 大核心设计思想
                        # 10 core design philosophies

phase-01-foundation/    # 阶段一：基础入门 (Project 1-5)
phase-02-config-rules/  # 阶段二：配置与规则 (Project 6-10)
phase-03-advanced/      # 阶段三：高级特性 (Project 11-15)
phase-04-real-world/    # 阶段四：真实项目 (Project 16-20)
```

## 如何使用 / How to Use

**步骤 1：安装 OpenCode**

```bash
curl -fsSL https://opencode.ai/install | bash
```

或者用 npm: `npm install -g opencode-ai`

**步骤 2：进入一个项目目录**

```bash
cd phase-01-foundation/project-01-hello-opencode/code/
```

**步骤 3：启动 OpenCode**

```bash
opencode
```

**步骤 4：按照 README 中的 Prompt 开始学习**

每个项目的 `README.md` 都有：
- 中文说明（你要做什么）
- 英文 Prompt 模板（复制粘贴到 OpenCode 输入框）
- 预期结果

## 你需要什么 / Prerequisites

- 一台电脑（Windows / macOS / Linux 均可）
- 基本的终端操作能力（cd、ls 等）
- 一点点 Python（跟着学就行）
- 一个 AI 模型 API Key（教程会教你配置）

## 路线图 / Roadmap

| 阶段 | 项目 | 学会什么 |
|------|------|---------|
| 基础入门 | 1-5 | 安装、@引用、Plan/Build 模式、撤销重做 |
| 配置与规则 | 6-10 | AGENTS.md、权限、多模型、自定义命令 |
| 高级特性 | 11-15 | 子代理、GitHub 集成、自定义工具、MCP |
| 真实项目 | 16-20 | 从零开发、调试、重构、自动化流水线 |

## 20 个项目速览 / 20 Projects at a Glance

| # | 项目名称 | Python 代码 | 核心 Opencode 概念 |
|---|---------|-----------|------------------|
| 01 | Hello OpenCode | 3 行 print | 安装 + 首次对话 |
| 02 | 代码探险家 | 多文件调用 | @ 文件引用 + @explore |
| 03 | 纸上谈兵 | 含 bug 的计算器 | Plan 模式只分析 |
| 04 | 第一次改造 | 计算器加函数 | Build 模式改代码 |
| 05 | 后悔药 | 任意代码 | /undo + /redo |
| 06 | 立规矩 | Python 项目结构 | AGENTS.md 规则系统 |
| 07 | 设门禁 | 无代码 | 权限 allow/ask/deny |
| 08 | 换引擎 | 无代码 | 多模型切换对比 |
| 09 | 快捷键 | pytest 测试 | 自定义 /command |
| 10 | 换皮肤 | 无代码 | 主题 + 键绑定 |
| 11 | 三头六臂 | Flask 小应用 | @explore @general 子代理 |
| 12 | GitHub 管家 | 测试文件 | GitHub Actions 集成 |
| 13 | 自定义工具 | Python 脚本 | Custom Tools |
| 14 | 外接大脑 | 无代码 | MCP 服务器 |
| 15 | 技能+分享 | SKILL.md | 技能包 + 会话分享 |
| 16 | 造轮子 | TODO CLI (argparse) | 从零开发工作流 |
| 17 | 抓 Bug | 温度转换器 | 调试与修复 |
| 18 | 遗产改造 | 混乱代码 200 行 | Plan+Build 重构 |
| 19 | 项目骨架 | 完整项目结构 | 项目级配置 |
| 20 | 全自动流水线 | pytest + YAML | CI/CD 自动化 |

## License

MIT
