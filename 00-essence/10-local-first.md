## 10 — 本地优先设计 / Local-First Design

> **你的代码永远在你的机器上。OpenCode 不存储、不上传。**
> Your code never leaves your machine. OpenCode doesn't store or upload it.

### 隐私是默认配置 / Privacy by default

很多 AI 编程工具会把你的代码上传到云端训练模型。
OpenCode 的设计理念是**本地优先**：

- 代码留在你的电脑上
- 对话存在本地的 SQLite 数据库
- 只有你明确 `/share` 时才会发送数据
- 企业可以自建服务器，数据不出内网

### 断网也能用 / Works offline too

如果你配置了本地模型（比如 Ollama），OpenCode 在**完全断网**的情况下也能工作：

```
opencode
→ AI 用你本地的 Ollama 模型回答问题
→ 所有文件操作都在本地
→ 隐私 + 零延迟
```

### 数据存储位置 / Where data lives

| 数据类型 | 存储位置 |
|---------|---------|
| 对话记录 | `~/.local/share/opencode/` (SQLite) |
| 配置文件 | `~/.config/opencode/` 或项目根目录 |
| API Key | `~/.local/share/opencode/auth.json` |
| Git 快照 | 项目内的 `.git`（每次操作前自动 commit） |

### 企业级控制 / Enterprise controls

对于企业部署，OpenCode 支持：
- **禁用分享**：`"share": "disabled"`
- **自建服务器**：`opencode serve` 在内部部署
- **管理配置**：通过 MDM（如 Jamf）推送统一设置
- **SSO 认证**：对接到企业身份系统

### 为什么重要 / Why it matters

- **你的代码是你的**：不会成为 AI 公司的训练数据
- **合规友好**：满足金融、医疗等行业的合规要求
- **零 Vendor Lock-in**：不用 AI 了，所有数据都在本地
- **自由选择**：想用云端模型还是本地模型，你自己决定
