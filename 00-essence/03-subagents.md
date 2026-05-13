## 03 — 子代理并行系统 / Subagent System

> **一个主代理可以派出多个小代理同时干活。**
> One primary agent can dispatch multiple subagents to work in parallel.

### 像项目经理 + 多个工程师 / Like a PM + multiple engineers

当任务复杂时，OpenCode 的 **Build** 或 **Plan** 代理可以派出子代理：

When a task is complex, your Build or Plan agent can dispatch subagents:

```
你："帮我升级这个项目"
            │
     [Build 主代理]
      /      |      \
     /       |       \
@explore   @general  @scout
(只读搜索)  (全功能)  (查外部文档)
```

### 内置子代理 / Built-in subagents

| 子代理 | 你能用它做什么 |
|--------|-------------|
| **@explore** | 快速搜索代码（只读）"@explore 找到所有用到这个函数的地方" |
| **@general** | 执行多步任务（可写文件）"@general 帮我写一个单元测试" |
| **@scout** | 查外部依赖和文档 "查一下 requests 库的最新版本" |

### 实战用法 / Practical usage

**场景：想升级项目中的依赖**

你不需要一步步操作，直接一句：

```
@explore find all files that import the `requests` library,
@scout check what version of `requests` is latest,
@general update all imports and the requirements.txt
```

@explore 会立刻搜索代码，@scout 查最新版本号，
@general 同时修改所有文件——**三个任务并行执行**。

### 什么时候用 @ 子代理 / When to use @ subagents

- **@explore**：只想找东西，不需要改代码
- **@general**：需要做一件独立的事（写测试、创建文件）
- **@scout**：需要查外部资源（文档、库版本）
