import json
import subprocess
import sys
from pathlib import Path
from typing import Any


SERVER = Path(__file__).with_name("server.py")


def send_request(process: subprocess.Popen[str], message: dict[str, Any]) -> dict[str, Any]:
    if process.stdin is None or process.stdout is None:
        raise RuntimeError("The MCP server pipes were not opened.")
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()
    response = process.stdout.readline()
    if not response:
        raise RuntimeError("The MCP server exited without a response.")
    return json.loads(response)


def send_notification(process: subprocess.Popen[str], method: str) -> None:
    if process.stdin is None:
        raise RuntimeError("The MCP server input pipe was not opened.")
    process.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method}) + "\n")
    process.stdin.flush()


def main() -> None:
    process = subprocess.Popen(
        [sys.executable, str(SERVER)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        initialized = send_request(
            process,
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "task-7-check", "version": "1.0"}},
            },
        )
        if initialized.get("result", {}).get("capabilities", {}).get("tools") is None:
            raise RuntimeError("The server did not advertise tool support.")

        send_notification(process, "notifications/initialized")
        tools = send_request(process, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]
        if len(tools) != 1 or tools[0]["name"] != "greet":
            raise RuntimeError(f"Expected one 'greet' tool, received: {tools!r}")

        result = send_request(
            process,
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "greet", "arguments": {"name": "Task 7"}},
            },
        )
        text = result["result"]["content"][0]["text"]
        if text != "Hello, Task 7!":
            raise RuntimeError(f"Unexpected tool result: {text!r}")
        print(f"Standalone MCP client launched server.py and called '{tools[0]['name']}': {text}")
    finally:
        if process.stdin is not None:
            process.stdin.close()
        process.wait(timeout=5)


if __name__ == "__main__":
    main()
