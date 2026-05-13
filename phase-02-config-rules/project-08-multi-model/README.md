## 项目 08：换引擎（多模型切换对比）

**学习目标**：配置多个 AI 模型并切换使用，理解提供者无关的优势。

### 前置条件 / Prerequisites

你至少需要配置两个不同的 AI provider（比如 Anthropic + OpenAI）。
如果还没有，运行 `/connect` 添加第二个 provider。

### 练习 / Exercises

```bash
cd phase-02-config-rules/project-08-multi-model/code/
opencode
```

#### 步骤 1：查看可用模型 / List available models

```
/models
```

或使用快捷键 `Ctrl+x` `m`。

#### 步骤 2：用一个模型写代码 / Write code with one model

```
Write a Python function that checks if a string is a palindrome.
# 写一个 Python 函数判断字符串是否回文。
```

#### 步骤 3：切换模型 / Switch models

按 `Ctrl+x` `m` 选择一个不同的模型。

然后：

```
Now review the palindrome function that was just written.
Suggest any improvements.
# 审查刚才写的回文函数，提出改进建议。
```

#### 步骤 4：对比答案质量 / Compare response quality

```
Same question: write a function that checks if a number is prime.
Compare with what the previous model wrote.
# 同样的问题：写一个判断素数的函数。
# 和之前那个模型对比一下。
```

### 你学到了什么 / What You Learned

- ✅ 配置多个 AI provider
- ✅ 在 TUI 中切换模型
- ✅ 不同模型的回答风格和质量差异
- ✅ 为不同任务选择最合适的模型

### 为什么重要 / Why it matters

- 简单任务可以用便宜/快速的模型
- 复杂任务用更强的模型
- 某家服务出问题时随时切换
- 找到最适合你项目的模型
