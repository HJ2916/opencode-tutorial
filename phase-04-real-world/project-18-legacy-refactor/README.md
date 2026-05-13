## 项目 18：遗产改造（Plan + Build 重构混乱代码）

**学习目标**：用 Plan 模式分析混乱代码，用 Build 模式逐步重构。

### Python 代码说明

`messy.py` 是一个功能正常但代码混乱的学生成绩管理系统。
它需要重构：提取函数、加类型提示、改命名规范。

### 练习 / Exercises

```bash
cd phase-04-real-world/project-18-legacy-refactor/code/
opencode
```

#### 步骤 1：Plan 模式分析 / Plan analysis

按 Tab 切到 **Plan**：

```
Analyze @messy.py and create a refactoring plan. List:
1. What's wrong with the code
2. What functions should be extracted
3. The order of refactoring steps

Do NOT modify the file.
# 分析 messy.py 并制定重构计划。
# 列出问题、要提取的函数、重构步骤顺序。
```

#### 步骤 2：Build 模式重构 / Build refactoring

按 Tab 切回 **Build**：

```
Refactor @messy.py step by step according to your plan.
Start with extracting the data into a proper data structure,
then extract functions, then fix naming.
Show me each step's diff before applying.
# 按计划逐步重构。
# 先提取数据，再提取函数，最后改命名。
# 每一步都展示 diff。
```

#### 步骤 3：验证功能不变 / Verify behavior

```
Run @messy.py to make sure it still works correctly after refactoring.
# 运行 messy.py 确保重构后功能不变。
```

### 你学到了什么 / What You Learned

- ✅ Plan 模式分析混乱代码
- ✅ 逐步重构，每一步验证
- ✅ 提取函数和数据结构
- ✅ 重构后功能不变

### 源代码特征 / Source code features

`messy.py` 的问题包括：
- 全局变量满天飞
- 函数没有参数，全靠全局变量
- 没有类型提示
- 函数名混乱
