## 项目 05：后悔药（/undo 与 /redo）

**学习目标**：学会用 `/undo` 撤销 AI 操作，用 `/redo` 恢复。

### 练习 / Exercises

```bash
cd phase-01-foundation/project-05-undo-redo/code/
opencode
```

#### 步骤 1：让 AI 改代码 / Have AI modify the code

```
Add a `factorial(n)` function to @calculator.py.
# 给 calculator.py 加一个阶乘函数。
```

确认修改。

#### 步骤 2：不满意？撤销！ / Don't like it? Undo!

```
# 输入 /undo
/undo
```

观察文件恢复到修改前的状态。

#### 步骤 3：重新试试 / Try again

修改你的 Prompt：

```
Add a `factorial(n)` function. Use a loop, not recursion.
# 加一个阶乘函数，用循环，不用递归。
```

#### 步骤 4：试试 /redo / Try /redo

```
# 如果你还想看看第一次改的是什么样子：
/redo
```

文件回到步骤 1 的状态。

#### 步骤 5：多次撤销 / Multiple undos

继续修改、/undo、/redo，感受快照系统的威力。

### 你学到了什么 / What You Learned

- ✅ `/undo` 撤销整个 AI 操作（包括所有文件修改）
- ✅ `/redo` 恢复被撤销的操作
- ✅ 可以多次 /undo 回到更早的状态
- ✅ 文件修改和对话记录一起回滚

### 提醒 / Reminder

`/undo` 和 `/redo` 依赖 Git，请确保你的项目是 Git 仓库。
如果不确定，运行 `git init` 初始化。
