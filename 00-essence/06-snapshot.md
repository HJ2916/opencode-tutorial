## 06 — 快照机制与撤销/重做 / Snapshot Undo/Redo

> **每一次修改都被 Git 记录，敲 `/undo` 就能穿越回过去。**
> Every change is git-tracked. Type `/undo` to travel back in time.

### 像编辑器的 Ctrl+Z，但更强 / Like Ctrl+Z, but stronger

普通编辑器撤销只能回退几步。OpenCode 的 `/undo` 可以**撤销整个 AI 操作**——
就算 AI 改了 5 个文件，一个 `/undo` 全部还原。

A normal editor's Ctrl+Z only goes back a few steps. `/undo` reverts **the entire AI operation** —
even if AI modified 5 files, one `/undo` restores all of them.

### 怎么用 / How to use

```
你：    "帮我重构这个模块"
AI：    改了 3 个文件……
你看了觉得不对：
        "/undo"        ← 3 个文件全部还原
        "/redo"        ← 我又想通了，还原回来
```

### 底层原理 / How it works

OpenCode 在每次操作前自动创建 **Git snapshot**（快照），
`/undo` 就是用 Git 回到上一个快照的状态。

**注意**：你的项目必须是 Git 仓库。如果不是，OpenCode 会提示。

### 什么时候用 / When to use

- **不满意结果时**：`/undo` 还原，调整 Prompt 重新来
- **试验性修改**：大胆让 AI 改，不满意就 /undo
- **想对比方案时**：改完看看效果，/undo 回到起点，换一种方法

### 小技巧 / Tips

- 可以多次 `/undo` 退回到更早的状态
- `/undo` 不只还原文件，还删除了对应的 AI 对话记录
- 你也可以在 `/undo` 后重新编辑 Prompt 再试
