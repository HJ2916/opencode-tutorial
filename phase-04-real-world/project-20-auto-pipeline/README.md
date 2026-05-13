## 项目 20：全自动流水线（CI/CD + 定时自动化）

**学习目标**：配置完整的自动化工作流，让 OpenCode 在 GitHub 上自动处理 Issue、审查 PR、定时维护。

### 练习 / Exercises

```bash
cd phase-04-real-world/project-20-auto-pipeline/code/
opencode
```

#### 步骤 1：安装 GitHub Agent / Install

```bash
opencode github install
```

#### 步骤 2：配置 PR 自动审查 / PR auto-review

创建 `.github/workflows/opencode-review.yml`：

```yaml
name: opencode-review
on:
  pull_request:
    types: [opened, synchronize]

jobs:
  review:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false
      - uses: anomalyco/opencode/github@latest
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        with:
          model: anthropic/claude-sonnet-4-20250514
          prompt: |
            Review this pull request:
            - Check for Python best practices
            - Look for missing type hints
            - Check test coverage
            - Suggest improvements
```

#### 步骤 3：配置 Issue 自动分流 / Issue auto-triage

创建 `.github/workflows/opencode-triage.yml`：

```yaml
name: opencode-triage
on:
  issues:
    types: [opened]

jobs:
  triage:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
      issues: write
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false
      - uses: anomalyco/opencode/github@latest
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        with:
          model: anthropic/claude-sonnet-4-20250514
          prompt: |
            Analyze this issue and add appropriate labels.
            If it's a bug report, ask for reproduction steps.
            If it's a feature request, ask for use cases.
            If there's enough info, provide initial guidance.
```

#### 步骤 4：配置定时任务 / Scheduled tasks

创建 `.github/workflows/opencode-scheduled.yml`：

```yaml
name: opencode-weekly
on:
  schedule:
    - cron: "0 9 * * 1"  # Every Monday 9am UTC

jobs:
  maintenance:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
      issues: write
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false
      - uses: anomalyco/opencode/github@latest
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        with:
          model: anthropic/claude-sonnet-4-20250514
          prompt: |
            Check for stale issues (no activity in 30 days).
            Comment asking if the issue is still relevant.
            If an issue has a fix committed but not closed, close it.
```

#### 步骤 5：测试 / Test

在 GitHub Issue 中评论：

```
/opencode review the recent changes in test_calc.py
```

### 你学到了什么 / What You Learned

- ✅ 多种 GitHub Events 的 Workflow 配置
- ✅ PR 自动审查
- ✅ Issue 自动分流
- ✅ 定时维护任务
- ✅ OpenCode 在 CI/CD 中的完整应用

### 最终总结 / Final Summary

恭喜你完成了全部 20 个项目！你现在已经掌握了：

| 技能 | 项目 |
|------|------|
| 安装与基本对话 | 01 |
| @引用与 @explore | 02 |
| Plan / Build 模式 | 03, 04 |
| /undo / /redo | 05 |
| AGENTS.md | 06 |
| 权限配置 | 07 |
| 多模型切换 | 08 |
| 自定义命令 | 09 |
| 主题与键绑定 | 10 |
| 子代理协作 | 11 |
| GitHub 集成 | 12, 20 |
| 自定义工具 | 13 |
| MCP 服务器 | 14 |
| Skills + 分享 | 15 |
| 从零开发 | 16 |
| 调试修复 | 17 |
| 代码重构 | 18 |
| 项目配置 | 19 |
