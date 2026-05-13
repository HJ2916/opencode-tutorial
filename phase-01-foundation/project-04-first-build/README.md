## 项目 04：第一次改造（Build 模式改代码）

**学习目标**：使用 Build 模式让 AI 修改代码，理解 diff 确认流程。

### 练习 / Exercises

```bash
cd phase-01-foundation/project-04-first-build/code/
opencode
```

确保你在 **Build 模式**（默认就是）。然后：

```
Add a `power(base, exp)` function to @calculator.py
that calculates base raised to the power of exp.
Also fix the division-by-zero bug in the `divide` function.
# 给 calculator.py 加一个 power(base, exp) 函数做乘方运算，
# 同时修复 divide 函数中的除零错误。
```

AI 会展示一个 diff（代码差异），告诉你改了什么。
按 **Enter** 确认，按 **Esc** 拒绝。

### 你学到了什么 / What You Learned

- ✅ Build 模式修改文件
- ✅ 理解 diff 确认流程
- ✅ 同时做多个修改
- ✅ AI 自动阅读代码并理解上下文

### 预期输出 / Expected output

AI 应该：
1. 读取 calculator.py
2. 添加 `power()` 函数
3. 修改 `divide()` 加除零检查
4. 展示 diff，等你确认

完成后，对比 `code/calculator.py` 和 `solutions/calculator.py`。
