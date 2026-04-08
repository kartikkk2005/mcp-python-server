"""
tools package
=============
Each module in this package registers a group of related MCP tools.

Convention
----------
Every module must expose a top-level function:

    def register(mcp: FastMCP) -> None:
        ...

`server.py` calls this function once at startup to attach the tools to the
running server instance.  This pattern keeps `server.py` clean and makes it
trivial to add or remove feature groups without touching the core entry point.
"""
