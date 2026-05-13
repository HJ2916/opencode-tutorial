## 项目 13：自定义工具（TypeScript + Python 混合）

**学习目标**：创建一个自定义工具，AI 可以在对话中调用它。

### 前置条件 / Prerequisites

- 安装了 Bun（用于运行 TypeScript 工具文件）

```bash
npm install -g bun
```

### 练习 / Exercises

```bash
cd phase-03-advanced/project-13-custom-tools/code/
opencode
```

#### 步骤 1：查看已有的 Python 脚本 / Examine the Python script

```
Read @word_counter.py and explain what it does.
# 读取 word_counter.py 并解释它的作用。
```

#### 步骤 2：创建工具定义 / Create the tool definition

在 `.opencode/tools/word-count.ts`：

```typescript
import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Count words in a text file using a Python script",
  args: {
    filepath: tool.schema.string().describe("Path to the file to count words in"),
  },
  async execute(args, context) {
    const script = path.join(context.worktree, ".opencode/tools/counter.py")
    const output = await Bun.$`python3 ${script} ${args.filepath}`.text()
    return output.trim()
  },
})
```

#### 步骤 3：创建 Python 脚本 / Create the Python script

在 `.opencode/tools/counter.py`：

```python
# counter.py — 被自定义工具调用的 Python 字数统计脚本
# counter.py — Python word counter called by custom tool
import sys


def count_words(filepath):
    """统计文件中的单词数 / Count words in a file"""
    try:
        with open(filepath, "r") as f:
            text = f.read()
        words = text.split()
        return f"File: {filepath}\nCharacters: {len(text)}\nWords: {len(words)}"
    except FileNotFoundError:
        return f"Error: File '{filepath}' not found"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python counter.py <filepath>")
    else:
        print(count_words(sys.argv[1]))
```

#### 步骤 4：测试工具 / Test the tool

```
Use the word-count tool to count words in @sample.txt.
# 用 word-count 工具统计 sample.txt 的单词数。
```

### 你学到了什么 / What You Learned

- ✅ 创建 TypeScript 工具定义文件
- ✅ 工具可以调用任何语言的脚本（这里是 Python）
- ✅ AI 自动学会使用新工具
- ✅ 工具的 args 定义控制了 AI 的调用方式
