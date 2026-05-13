## 05 — 细粒度权限控制 / Granular Permissions

> **像给手机 App 授权一样，控制 AI 能做什么操作。**
> Like granting permissions to a mobile app — control what the AI can do.

### 三级权限 / Three permission levels

| 级别 | 含义 | 适用场景 |
|------|------|---------|
| `allow` | 允许，不询问 | 读文件、搜代码等安全操作 |
| `ask` | 执行前问我 | 修改文件、安装依赖等中等风险 |
| `deny` | 禁止，不执行 | `rm -rf`、`git push --force` 等高危操作 |

### 一个真实的配置 / Real config example

```json
{
  "permission": {
    "bash": {
      "*": "ask",             // 所有命令默认问一下
      "python *": "allow",     // 运行 Python 可以直接
      "pip *": "allow",        // 装包可以直接
      "ls *": "allow",         // 列目录可以直接
      "rm *": "deny",          // 删除命令禁止
      "git push *": "ask"      // git push 要问我
    },
    "edit": "ask",             // 改文件前问我
    "read": "allow"            // 读文件不用问
  }
}
```

### 通配符匹配 / Wildcard matching

权限规则支持通配符（按顺序匹配，**最后一条匹配的胜出**）：

```json
{
  "permission": {
    "bash": {
      "*": "ask",          // 默认问
      "git *": "allow",    // 所有 git 命令允许
      "git push *": "deny" // 但 git push 禁止（覆盖上一条）
    }
  }
}
```

### 不同代理不同权限 / Per-agent permissions

可以让 Plan 代理不能写文件，Build 代理可以：

```json
{
  "permission": { "edit": "ask" },
  "agent": {
    "plan": { "permission": { "edit": "deny" } },
    "build": { "permission": { "edit": "allow" } }
  }
}
```

### 为什么重要 / Why it matters

- **安全第一**：防止 AI 执行危险命令
- **减少打扰**：安全操作自动执行，敏感操作才问
- **灵活控制**：不同代理不同权限，精细化管理
