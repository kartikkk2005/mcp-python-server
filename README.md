# mcp-python-server

A **production-ready MCP (Model Context Protocol) server** built with FastMCP and Python.

This project demonstrates how to structure, document, and deploy an MCP server that exposes custom tools to any MCP-compatible client — including Claude Desktop.

---

## What is MCP?

The **Model Context Protocol** is an open standard that lets LLMs (like Claude) call external tools, access data sources, and execute code in a structured, safe way. Think of it as a universal plugin system for AI assistants.

This server exposes a set of utility tools that any MCP client can discover and call.

---

## Features

| Category   | Tools                                                                                            |
| ---------- | ------------------------------------------------------------------------------------------------ |
| Arithmetic | add, subtract, multiply, divide, power, square_root, factorial                                   |
| Strings    | reverse_string, word_count, to_uppercase, to_lowercase, title_case, is_palindrome, caesar_cipher |
| System     | get_current_time, get_system_info, ping                                                          |

---

## Project Structure

```
mcp-python-server/
│
├── server.py
├── requirements.txt
├── README.md
│
└── tools/
    ├── __init__.py
    └── example_tool.py
```

---

## Installation

### Prerequisites

* Python 3.10+
* pip

### Steps

```bash
git clone https://github.com/kartikkk2005/mcp-python-server.git
cd mcp-python-server

python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

---

## Running the Server

```bash
python server.py
```

The server will start and wait for MCP requests.

---

## Connecting to Claude Desktop

Add this to your Claude Desktop config.

Windows location:

```
%APPDATA%\Claude\claude_desktop_config.json
```

Example config:

```json
{
  "mcpServers": {
    "mcp-python-server": {
      "command": "python",
      "args": ["C:/path/to/mcp-python-server/server.py"]
    }
  }
}
```

Restart Claude Desktop after saving.

---

## Development

Run with debug logs:

```bash
MCP_LOG_LEVEL=debug python server.py
```

Check syntax:

```bash
python -m py_compile server.py
```

---

## License

MIT License

---

## Author

kartikkk2005
https://github.com/kartikkk2005
