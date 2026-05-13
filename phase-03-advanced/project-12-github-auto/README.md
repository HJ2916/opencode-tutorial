## 项目 12：GitHub 管家（GitHub Actions 集成）

**学习目标**：在 GitHub 仓库中安装 OpenCode GitHub App，实现自动审查 Issue 和 PR。

### 前置条件 / Prerequisites

- 一个 GitHub 仓库（可以是你的 fork 本教程的仓库）
- GitHub 账号

### 练习 / Exercises

```bash
cd phase-03-advanced/project-12-github-auto/code/
```

#### 步骤 1：安装 GitHub Agent / Install the agent

```bash
opencode github install
```

这个命令会引导你：
1. 安装 GitHub App（opencode-agent）
2. 创建 `.github/workflows/opencode.yml`
3. 设置 API Key 到 GitHub Secrets

#### 步骤 2：手动创建 Workflow / Manual setup

如果自动安装有问题，手动创建 `.github/workflows/opencode.yml`：

```yaml
name: opencode
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]

jobs:
  opencode:
    if: contains(github.event.comment.body, '/oc') || contains(github.event.comment.body, '/opencode')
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
```

#### 步骤 3：测试 / Test

在 GitHub Issue 中评论：

```
/opencode explain what test_calc.py does
```

或在 PR 中评论：

```
/oc review these changes
```

### 你学到了什么 / What You Learned

- ✅ 安装 OpenCode GitHub App
- ✅ 配置 GitHub Actions Workflow
- ✅ 在 Issue 中用 /opencode 触发 AI
- ✅ 在 PR 中自动审查代码
