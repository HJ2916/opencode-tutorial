## 09 — 生态扩展：MCP 与自定义工具 / Ecosystem: MCP & Custom Tools

> **OpenCode 可以通过 MCP 接入任何外部服务，也可以写自己的工具。**
> OpenCode connects to any external service via MCP, and you can write your own tools.

### MCP = AI 的万能接口 / MCP = AI's universal port

MCP（Model Context Protocol）是 AI 模型的"USB 接口"。
通过 MCP，OpenCode 可以：

- 查 Sentry 错误
- 搜 GitHub 代码
- 操作 Jira 任务
- 连数据库
- ……几乎一切

**一个例子：接入 Sentry**

```json
{
  "mcp": {
    "sentry": {
      "type": "remote",
      "url": "https://mcp.sentry.dev/mcp",
      "oauth": {}
    }
  }
}
```

配好之后，你可以说：

```
Show me the last 5 errors in Sentry. use sentry tools
```

AI 就会通过 MCP 去 Sentry 拉数据。

### 自定义工具 / Custom Tools

你也可以用 TypeScript 写自己的工具：

`.opencode/tools/counter.ts`

```typescript
import { tool } from "@opencode-ai/plugin"

export default tool({
  description: "Count lines of code in a file",
  args: {
    filepath: tool.schema.string().describe("Path to the file"),
  },
  async execute(args) {
    const content = await Bun.file(args.filepath).text()
    const lines = content.split("\n").length
    return `File ${args.filepath} has ${lines} lines`
  },
})
```

工具名就是文件名（`counter`），AI 会自动学会使用它。

### 技能包 / Agent Skills

技能包（Skills）是可复用的 `SKILL.md` 文件，告诉 AI 怎么做一件事。

`.opencode/skills/git-release/SKILL.md`

```markdown
---
name: git-release
description: Create consistent releases and changelogs
---

1. Read CHANGELOG.md
2. Determine version bump (major/minor/patch)
3. Suggest a git tag and release command
```

AI 会自动发现可用的技能包。

### 三者关系 / How they relate

```
MCP 服务器      → 接入外部服务（API、数据库、工具链）
自定义工具      → 你自己写的函数，AI 可以调用
技能包 (Skills) → 可复用的指令集，教 AI 做一件事
```
