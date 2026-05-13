## 项目 02：代码探险家（@ 文件引用与 @explore）

**学习目标**：学会用 `@` 引用文件，用 `@explore` 探索代码库。

### Python 代码说明

本目录包含 3 个文件：

- `main.py` — 主程序，调用其他模块
- `utils.py` — 工具函数（加法、乘法）
- `greetings.py` — 问候语函数

### 练习 / Exercises

进入 code 目录启动 OpenCode：

```bash
cd phase-01-foundation/project-02-code-explorer/code/
opencode
```

#### 练习 A：用 @ 引用文件 / Using @ to reference files

```
What does the function in @utils.py do?
# @utils.py 里的函数是做什么的？
```

#### 练习 B：跨文件理解 / Understanding across files

```
Explain how @main.py uses functions from @utils.py and @greetings.py.
# 解释 main.py 如何调用 utils.py 和 greetings.py 中的函数。
```

#### 练习 C：用 @explore 找东西 / Using @explore

```
@explore find all functions in this project that accept a `name` parameter.
# @explore 找到所有接受 name 参数的函数。
```

### 你学到了什么 / What You Learned

- ✅ 用 `@文件名` 引用文件，AI 自动读取
- ✅ 同时引用多个文件做对比分析
- ✅ 用 `@explore` 子代理快速搜索代码
- ✅ 理解 OpenCode 的代码感知能力

### 预期输出 / Expected output

**练习 A** 的 AI 回答应说明 utils.py 中的 `add()` 和 `multiply()` 函数。

**练习 B** 的 AI 回答应说明 main.py 如何导入并调用函数。

**练习 C** 的 @explore 应该快速返回一个函数列表（greet 和 greet_in_style）。
