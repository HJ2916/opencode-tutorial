## 项目 14：外接大脑（MCP 服务器接入）

**学习目标**：配置一个 MCP 服务器，让 AI 能访问外部数据源。

### 练习 / Exercises

```bash
cd phase-03-advanced/project-14-mcp-server/code/
opencode
```

#### 步骤 1：配置 MCP 服务器 / Configure MCP

编辑 `opencode.json`（在项目根目录），加入 MCP 配置：

```json
{
  "mcp": {
    "context7": {
      "type": "remote",
      "url": "https://mcp.context7.com/mcp"
    },
    "gh_grep": {
      "type": "remote",
      "url": "https://mcp.grep.app"
    }
  }
}
```

#### 步骤 2：使用 Context7 搜索文档 / Search docs with Context7

```
use context7
Search for "Python argparse tutorial" and give me a summary.
# 用 context7 搜索 Python argparse 教程并总结。
```

#### 步骤 3：使用 Grep 搜索代码示例 / Search code with Grep

```
use the gh_grep tool
Search for examples of "pytest fixture" in open source Python projects.
# 用 gh_grep 搜索开源项目中 pytest fixture 的使用示例。
```

#### 步骤 4：在 AGENTS.md 中配置提示 / Configure in AGENTS.md

在你的 AGENTS.md 中添加：

```markdown
## MCP Tools
- When you need to search documentation, use the `context7` MCP tools.
- When you need to find code examples from GitHub, use `gh_grep` tools.
```

### 你学到了什么 / What You Learned

- ✅ 配置远程 MCP 服务器
- ✅ 在 Prompt 中指示 AI 使用 MCP 工具
- ✅ 综合使用多种外部数据源

### 可用的 MCP 示例 / Available MCP examples

| MCP 服务器 | 用途 | 配置方式 |
|-----------|------|---------|
| Context7 | 搜索文档 | `"type": "remote"` |
| Grep by Vercel | 搜索 GitHub 代码 | `"type": "remote"` |
| Sentry | 查询错误日志 | `"type": "remote"` + OAuth |
