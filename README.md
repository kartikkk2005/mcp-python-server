# mcp-project

A **production-ready MCP (Model Context Protocol) server** built with [FastMCP](https://github.com/jlowin/fastmcp) and Python.

This project demonstrates how to structure, document, and deploy an MCP server that exposes custom tools to any MCP-compatible client — including Claude Desktop.

---

## What is MCP?

The **Model Context Protocol** is an open standard that lets LLMs (like Claude) call external tools, access data sources, and execute code in a structured, safe way. Think of it as a universal plugin system for AI assistants.

This server exposes a set of utility tools that any MCP client can discover and call.

---

## Features

| Category | Tools |
|---|---|
| **Arithmetic** | `add`, `subtract`, `multiply`, `divide`, `power`, `square_root`, `factorial` |
| **Strings** | `reverse_string`, `word_count`, `to_uppercase`, `to_lowercase`, `title_case`, `is_palindrome`, `caesar_cipher` |
| **System** | `get_current_time`, `get_system_info`, `ping` |

---

## Project Structure

```
mcp-project/
│
├── server.py           # Entry point — initialises FastMCP and registers tools
├── requirements.txt    # Python dependencies
├── README.md           # This file
│
└── tools/
    ├── __init__.py     # Package marker + documentation
    └── example_tool.py # All example tools (arithmetic, strings, system)
```

**Design pattern:** every module in `tools/` exposes a `register(mcp)` function. `server.py` calls these once at startup, so adding a new feature group never requires touching the core entry point.

---

## Installation

### Prerequisites

- Python 3.10 or later
- `pip`

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/kartikkk2005/mcp-project.git
cd mcp-project

# 2. (Recommended) Create and activate a virtual environment
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Running the Server

### Stdio mode (default — for Claude Desktop)

```bash
python server.py
```

The server starts and waits for JSON-RPC messages on **stdin / stdout**. This is the standard transport for Claude Desktop integrations.

### Connecting to Claude Desktop

Add the following block to your Claude Desktop configuration file:

**macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`  
**Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "mcp-project": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-project/server.py"]
    }
  }
}
```

Replace `/absolute/path/to/mcp-project/` with the actual path on your machine. Restart Claude Desktop after saving.

---

## Adding New Tools

1. Create a new file in `tools/`, e.g. `tools/my_tools.py`.
2. Define your tools and expose a `register(mcp: FastMCP) -> None` function.
3. Import and call `register` in `server.py`.

```python
# tools/my_tools.py
from mcp.server.fastmcp import FastMCP

def register(mcp: FastMCP) -> None:
    @mcp.tool(name="greet", description="Return a greeting.")
    def greet(name: str) -> str:
        return f"Hello, {name}!"
```

```python
# server.py  (add these two lines)
from tools.my_tools import register as register_my_tools
register_my_tools(mcp)
```

---

## Development

```bash
# Run with verbose MCP logging
MCP_LOG_LEVEL=debug python server.py

# Quick syntax check
python -m py_compile server.py tools/example_tool.py && echo "No syntax errors"
```

---

## License

MIT — free to use, modify, and distribute.

---

## Author

**kartikkk2005** — [github.com/kartikkk2005](https://github.com/kartikkk2005)
