## 项目 01：Hello OpenCode（安装与第一次对话）

**学习目标**：安装 OpenCode，启动 TUI，完成第一次 AI 对话。

### 步骤 / Steps

#### 1. 安装 OpenCode / Install

在终端中运行（任选一种）：

```bash
# 推荐：一行命令安装（macOS / Linux）
curl -fsSL https://opencode.ai/install | bash

# 或用 npm
npm install -g opencode-ai

# Windows 用户推荐 WSL
```

#### 2. 配置 AI 模型 / Configure a model

启动 OpenCode 前，你需要一个 AI 模型。最简单的方式：

```bash
opencode
```

在 OpenCode 中输入 `/connect`，选择你的 provider 并配置 API Key。

常用的免费 / 付费选项：
- **OpenCode Zen**：内置的精选模型列表，按量计费
- **Anthropic Claude**：最强的编码模型
- **OpenAI GPT**：通用能力强
- **Ollama**：完全免费，本地运行

> 不知道用什么？先试试 OpenCode Zen，它开箱即用。

#### 3. 进入项目目录 / Enter the project directory

```bash
cd phase-01-foundation/project-01-hello-opencode/code/
cat hello.py
```

你会看到一个只有 3 行的 Python 文件。

#### 4. 启动 OpenCode / Launch OpenCode

```bash
opencode
```

#### 5. 复制这个 Prompt 到 OpenCode / Paste this prompt

```
Explain what this Python script does, line by line.
# 逐行解释这个 Python 脚本是做什么的。
# This is your first interaction with OpenCode!
```

按 Enter 发送，看 AI 如何回答。

### 你学到了什么 / What You Learned

- ✅ 安装 OpenCode
- ✅ 配置 AI 模型
- ✅ 在终端中启动 OpenCode
- ✅ 向 AI 提问，理解代码

### 预期输出示例 / Expected output (approximate)

```
Let me read the file first.

File: hello.py
1: # This is my first Python program
2: name = "OpenCode"
3: print(f"Hello, {name}! Welcome to the tutorial.")

Line 1: A comment — ignored by Python, just for humans.
Line 2: Creates a variable `name` and assigns it the string "OpenCode".
Line 3: Uses an f-string to insert the variable into the greeting, then prints it.
```

### 如果卡住了 / Troubleshooting

- `opencode` 命令找不到？重新安装，确保安装路径在 `$PATH` 中
- 无法连接 AI 模型？检查 API Key 是否正确 `/connect`
- 想退出？输入 `/exit` 或 `/quit`
