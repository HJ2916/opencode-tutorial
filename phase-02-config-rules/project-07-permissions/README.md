## 项目 07：设门禁（权限控制 allow / ask / deny）

**学习目标**：配置权限系统，控制 AI 能做什么、不能做什么。

### 练习 / Exercises

```bash
cd phase-02-config-rules/project-07-permissions/code/
opencode
```

#### 步骤 1：先看默认行为 / Default behavior first

```
Run `ls -la` to list all files in the current directory.
# 运行 ls -la 列出当前目录所有文件。
```

注意：默认情况下 OpenCode 允许所有操作。

#### 步骤 2：配置权限 / Configure permissions

退出 OpenCode（`/exit`），在项目根目录创建或修改 `opencode.json`：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "permission": {
    "bash": {
      "*": "ask",
      "python *": "allow",
      "ls *": "allow",
      "cat *": "allow",
      "rm *": "deny"
    },
    "edit": "ask",
    "read": "allow"
  }
}
```

#### 步骤 3：重启 OpenCode 测试权限 / Restart and test

重启 `opencode`，然后：

```
Delete the file test_data.txt.
# 删除 test_data.txt 文件。
```

AI 应该尝试执行 `rm` 命令，但被拒绝。

```
Run python main.py
# 运行 python main.py
```

这个应该被允许（在权限规则中 `python *` 设为 allow）。

### 你学到了什么 / What You Learned

- ✅ 权限的三个级别：allow / ask / deny
- ✅ 通配符匹配规则
- ✅ 防止 AI 执行危险命令
- ✅ 安全地使用 AI 编程代理

### 预期输出 / Expected output

当 AI 试图 `rm` 文件时，你会看到一个权限拒绝提示。
当 AI 运行 `python main.py` 时，命令正常执行。
