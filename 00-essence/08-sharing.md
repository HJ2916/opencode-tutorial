## 08 — 会话分享与协作 / Session Sharing

> **你与 AI 的完整对话可以一键生成分享链接。**
> Your full AI conversation can be shared with a single command.

### 像 Google Docs 分享 / Like sharing a Google Doc

你花了半小时和 OpenCode 一起调试一个 Bug，终于找到了原因。
现在你想让同事看看过程——不用截图、不用复制粘贴、不用写邮件。

`/share` 一键生成链接：

```
https://opncd.ai/s/4XP1fce5
```

对方打开就能看到**完整对话**：
- 你说的每一句话
- AI 的每次分析和修改
- 代码的每次变化

### 三种分享模式 / Three sharing modes

| 模式 | 配置 | 行为 |
|------|------|------|
| 手动（默认） | `"share": "manual"` | 只有你输入 `/share` 时才分享 |
| 自动 | `"share": "auto"` | 每次新对话自动分享 |
| 禁用 | `"share": "disabled"` | 禁止分享，适合企业安全需求 |

### 怎么取消分享 / Unsharing

```
/unshare
```

链接立即失效，数据从服务器删除。

### 还有导出功能 / Export too

`/export` 可以把当前对话导出为 Markdown 文件，用编辑器打开。

或通过命令行：

```
opencode export <session-id>
opencode import session.json          # 导入本地文件
opencode import https://opncd.ai/s/xxx # 从分享链接导入
```

### 为什么重要 / Why it matters

- **团队协作**：AI 的分析过程完全透明
- **问题排查**：把完整的排查过程发给同事
- **学习参考**：看其他人是怎么用 OpenCode 的
- **文档记录**：导出为 Markdown 存档
