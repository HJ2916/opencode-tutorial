## 01 — 提供者无关 / Provider Agnostic

> **OpenCode 不绑定任何 AI 厂商。你可以用 Claude、GPT、Gemini、本地模型……随时切换。**
> OpenCode isn't locked to any AI provider. Use Claude, GPT, Gemini, local models — switch anytime.

### 像换电池一样换模型 / Like swapping batteries

传统 AI 编程工具（比如 Claude Code、GitHub Copilot）都绑定了一家 AI 厂商。
你用 Claude Code 就必须用 Anthropic 的模型，用 Copilot 就必须用 OpenAI。

Traditional AI coding tools are tied to one provider.
Claude Code only works with Anthropic, Copilot only with OpenAI.

OpenCode 不一样。它把"界面"和"引擎"分开了：

OpenCode separates the "interface" from the "engine":

```
你看到的是：  [同一个 TUI 界面]
你背后用的：  Claude / GPT / Gemini / 本地模型 / 阿里通义 / ...
```

**早晨用 Claude Sonnet 写核心逻辑，下午换 Gemini 2.5 Pro 做审查，
晚上切本地 Ollama 跑低成本实验**——改一行配置就行。

Use Claude Sonnet in the morning for core logic, switch to Gemini 2.5 Pro for review,
switch to local Ollama at night for low-cost experiments — one config change.

### 怎么配置 / How to configure

```json
{
  "model": "anthropic/claude-sonnet-4-20250514"
}
```

改成 Gemini：

```json
{
  "model": "gemini/gemini-2.5-pro"
}
```

或者在 TUI 里直接切换模型（按 `Ctrl+x` `m` 查看可用模型）。

Or switch models directly in the TUI (`Ctrl+x` `m`).

### 为什么重要 / Why it matters

- **不绑定**：某家涨价或断服，换一家继续用
- **选最优**：每个任务可以用最合适的模型
- **省钱**：简单任务用便宜模型，复杂任务用好模型
- **隐私**：敏感项目可以用本地模型，代码不出门
