"""
MCP Server — Entry Point
========================
This is the main entry point for the FastMCP server.
It initialises the server, registers all tools from the `tools/` package,
and starts the server using the stdio transport (compatible with Claude Desktop
and any MCP-compliant client).

Usage:
    python server.py
"""

from mcp.server.fastmcp import FastMCP

# Import tool registration functions from the tools package.
# Each module in tools/ exposes a `register(mcp)` function so that
# adding new tools never requires touching this file.
from tools.example_tool import register as register_example_tools

# ---------------------------------------------------------------------------
# Server initialisation
# ---------------------------------------------------------------------------

# Create the FastMCP application.
# The name appears in the client's tool listing.
mcp = FastMCP(
    name="mcp-project",
    instructions=(
        "A production-ready MCP server with example utilities. "
        "Use the available tools to perform calculations, string operations, "
        "and system introspection."
    ),
)

# ---------------------------------------------------------------------------
# Tool registration
# ---------------------------------------------------------------------------

# Register tools from each sub-module.
# Pattern: every tools/*.py file exposes `register(mcp: FastMCP) -> None`.
register_example_tools(mcp)

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Run with the stdio transport so the server works out-of-the-box with
    # Claude Desktop and other MCP clients that launch servers as subprocesses.
    mcp.run(transport="stdio")
