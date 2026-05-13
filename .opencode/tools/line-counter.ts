import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Count lines of code in a Python file",
  args: {
    filepath: tool.schema.string().describe("Path to the Python file"),
  },
  async execute(args, context) {
    const fullPath = path.resolve(context.worktree, args.filepath)
    const content = await Bun.file(fullPath).text()
    const lines = content.split("\n").length
    const codeLines = content.split("\n").filter(l => l.trim() !== "" && !l.trim().startsWith("#")).length
    return `File: ${args.filepath}\nTotal lines: ${lines}\nCode lines: ${codeLines}\nComments/blank: ${lines - codeLines}`
  },
})
