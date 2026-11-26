# Task 7: Local MCP server

This folder contains a dependency-free MCP server that exposes one tool, `greet`.
The repository root contains `.vscode/mcp.json`, so open the repository root in
VS Code, then start `task-7-local-server` from the MCP server controls. If you
open this **Task_7 folder** as a separate workspace instead, its local
`.vscode/mcp.json` provides the equivalent configuration.

To test the server protocol independently from a terminal, run this from this
folder:

```sh
python3 verify_tool.py
```

The verifier launches `server.py` itself and makes one MCP `tools/call` request;
it does **not** show that VS Code or the coding assistant loaded the configured
server. For the assignment's integration proof, start the MCP server in VS Code
and ask the assistant to call `greet` with the name `Task 7`. The tool result
should be `Hello, Task 7!`.
