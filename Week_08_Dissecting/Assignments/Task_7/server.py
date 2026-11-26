import json
import sys
from typing import Any


PROTOCOL_VERSION = "2025-03-26"
TOOL_NAME = "greet"


def respond(message_id: int | str, result: dict[str, Any]) -> None:
    print(json.dumps({"jsonrpc": "2.0", "id": message_id, "result": result}), flush=True)


def handle_message(message: dict[str, Any]) -> None:
    method = message.get("method")
    message_id = message.get("id")
    params = message.get("params", {})

    if method == "initialize":
        respond(
            message_id,
            {
                "protocolVersion": params.get("protocolVersion", PROTOCOL_VERSION),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "task-7-local-server", "version": "1.0.0"},
            },
        )
    elif method == "tools/list":
        respond(
            message_id,
            {
                "tools": [
                    {
                        "name": TOOL_NAME,
                        "description": "Return a friendly greeting for a name.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"name": {"type": "string"}},
                            "required": ["name"],
                        },
                    }
                ]
            },
        )
    elif method == "tools/call":
        if params.get("name") != TOOL_NAME:
            respond(message_id, {"content": [{"type": "text", "text": "Unknown tool."}], "isError": True})
            return

        arguments = params.get("arguments", {})
        name = arguments.get("name")
        if not isinstance(name, str) or not name.strip():
            respond(
                message_id,
                {"content": [{"type": "text", "text": "The name argument must be a non-empty string."}], "isError": True},
            )
            return

        respond(
            message_id,
            {"content": [{"type": "text", "text": f"Hello, {name.strip()}!"}]},
        )
    elif message_id is not None:
        print(
            json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": message_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                }
            ),
            flush=True,
        )


def main() -> None:
    for line in sys.stdin:
        try:
            handle_message(json.loads(line))
        except (json.JSONDecodeError, AttributeError) as error:
            print(
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": None,
                        "error": {"code": -32700, "message": f"Invalid request: {error}"},
                    }
                ),
                flush=True,
            )


if __name__ == "__main__":
    main()
