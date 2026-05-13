## 项目 10：换皮肤（主题与键绑定）

**学习目标**：个性化 OpenCode 的外观和快捷键。

### 练习 / Exercises

```bash
cd phase-02-config-rules/project-10-theme-keybinds/code/
opencode
```

#### 步骤 1：浏览可用主题 / Browse themes

```
/themes
```

或 `Ctrl+x` `t`。

#### 步骤 2：切换主题 / Change theme

选择一个新的主题。试试这些流行的：

- `tokyonight` — 暗色蓝紫风格
- `catppuccin` — 柔和暗色风格
- `nord` — 北欧极简风格
- `solarized-light` — 亮色护眼风格

#### 步骤 3：配置自定义键绑定 / Custom keybinds

退出 OpenCode，创建 `tui.json` 文件：

```json
{
  "$schema": "https://opencode.ai/tui.json",
  "theme": "tokyonight",
  "keybinds": {
    "leader": "ctrl+x",
    "command_list": "ctrl+p",
    "new_session": "ctrl+n",
    "scroll_speed": 2
  },
  "mouse": true
}
```

#### 步骤 4：设置外部编辑器 / Set external editor

设置 `EDITOR` 环境变量：

```bash
# Windows PowerShell
$env:EDITOR = "notepad"

# macOS / Linux
export EDITOR="code --wait"
```

然后在 OpenCode 中试 `/editor` 命令。

### 你学到了什么 / What You Learned

- ✅ 浏览和切换主题
- ✅ 配置 `tui.json` 自定义外观
- ✅ 自定义键盘快捷键
- ✅ 配置外部编辑器

### 配置位置说明 / Config locations

- **opencode.json** — 运行时配置（模型、权限、工具）
- **tui.json** — 界面配置（主题、快捷键、鼠标）
