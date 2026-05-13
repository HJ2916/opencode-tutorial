## 项目 15：技能+分享（Skill 技能包 + 会话分享）

**学习目标**：创建可复用的 SKILL.md 技能包，学会共享会话。

### 练习 A：创建技能包 / Create a Skill

```bash
cd phase-03-advanced/project-15-skills-sharing/code/
opencode
```

创建 `.opencode/skills/review-python/SKILL.md`：

```markdown
---
name: review-python
description: Review Python code for common issues and best practices
---

## What I do
- Check for PEP 8 violations
- Check missing type hints
- Check exception handling (especially in I/O operations)
- Suggest specific improvements with code examples

## When to use me
Use this skill when you want me to review Python code.
I will be thorough and point out all issues.
```

然后在对话中让 AI 加载这个技能：

```
Load the review-python skill, then review @main.py.
# 加载 review-python 技能，然后审查 main.py。
```

### 练习 B：共享会话 / Share a session

完成一次有趣的对话后：

```
/share
```

OpenCode 会生成一个链接（如 `https://opncd.ai/s/xxx`），并复制到剪贴板。
打开浏览器访问这个链接，看看共享的对话是什么样子。

### 练习 C：取消共享 / Unshare

```
/unshare
```

### 练习 D：导出对话 / Export session

```
/export
```

或通过命令行：

```bash
opencode export <session-id>
```

### 你学到了什么 / What You Learned

- ✅ SKILL.md 的 YAML frontmatter 格式
- ✅ 技能包自动被 AI 发现和加载
- ✅ `/share` 共享完整对话
- ✅ `/export` 导出为 Markdown
