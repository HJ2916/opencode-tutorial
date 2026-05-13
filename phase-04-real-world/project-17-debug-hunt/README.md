## 项目 17：抓 Bug（调试与修复）

**学习目标**：用 OpenCode 找到并修复 Python 代码中的多个 Bug。

### Python 代码说明

`temp_converter.py` 是一个温度转换程序，但包含 3 个故意埋下的 Bug。
你的任务是用 OpenCode 找到它们并修复。

### 练习 / Exercises

```bash
cd phase-04-real-world/project-17-debug-hunt/code/
opencode
```

#### 步骤 1：先用 Plan 模式分析 / Analyze with Plan first

按 Tab 切到 **Plan**：

```
Analyze @temp_converter.py for bugs. Run through each function
and tell me if there are any issues.
# 分析 temp_converter.py 中的 bug。逐个函数检查。
```

#### 步骤 2：切换到 Build 修复 / Switch to Build and fix

按 Tab 切回 **Build**：

```
Now fix all the bugs you found. Show me the diff for each fix.
# 现在修复你找到的所有 bug，展示每个修复的 diff。
```

#### 步骤 3：加新的特性 / Add new features

```
Add a new function `convert_temperature(value, from_unit, to_unit)`
that can convert between Celsius, Fahrenheit, and Kelvin.
Use the existing functions internally.
# 添加一个通用的温度转换函数。
```

### 你学到了什么 / What You Learned

- ✅ Plan 模式做静态分析找 Bug
- ✅ Build 模式渐进修复
- ✅ 验证修复是否正确
- ✅ 在现有代码基础上扩展功能

### 源代码中的 Bug / Known bugs

源代码中包含这些 Bug：
1. `celsius_to_fahrenheit`: 公式错误（应该是 `* 9/5 + 32`）
2. `fahrenheit_to_celsius`: 整数除法问题
3. `is_freezing`: 函数名拼写错误
