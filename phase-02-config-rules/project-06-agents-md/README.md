## 项目 06：立规矩（AGENTS.md 规则系统）

**学习目标**：用 `/init` 生成 AGENTS.md，并手动添加自定义规则。

### 练习 / Exercises

```bash
cd phase-02-config-rules/project-06-agents-md/code/
opencode
```

#### 步骤 1：生成 AGENTS.md / Generate AGENTS.md

在 OpenCode 中运行：

```
/init
```

AI 会分析项目结构，创建 `AGENTS.md` 文件。
它会记录项目的命令、结构、约定。

#### 步骤 2：检查生成的规则 / Check the generated rules

```
Show me the AGENTS.md file that was just created.
# 显示刚刚生成的 AGENTS.md。
```

#### 步骤 3：手动添加规则 / Add your own rules

手动编辑 `AGENTS.md` 文件（用任何编辑器），添加：

```markdown
## 命名规范 / Naming Conventions
- Function names: snake_case
- Constants: UPPER_SNAKE_CASE
- Always add type hints for function parameters

## Logging
- Use print() for simple output (this is a learning project)
- Add descriptive messages, not just values
```

#### 步骤 4：验证规则生效 / Verify rules take effect

```
Add a function that converts Celsius to Fahrenheit.
# 添加一个摄氏转华氏的函数。
```

检查 AI 是否遵守了你设定的命名规范和类型提示。

### 你学到了什么 / What You Learned

- ✅ `/init` 命令自动生成 AGENTS.md
- ✅ AGENTS.md 控制 AI 的行为规范
- ✅ 手动补充自定义规则
- ✅ 规则文件可以提交到 Git 给团队共享

### 预期输出 / Expected output

AI 生成的函数应该使用 snake_case（如 `celsius_to_fahrenheit`）
并包含类型提示（如 `def celsius_to_fahrenheit(c: float) -> float:`）。
