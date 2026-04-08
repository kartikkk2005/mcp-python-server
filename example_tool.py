"""
tools/example_tool.py
=====================
Example tool group demonstrating a variety of FastMCP patterns:

    • Simple arithmetic helpers
    • String utilities
    • A stateless "system info" inspector
    • Input validation with descriptive error messages
    • Type-annotated parameters (FastMCP reads these to build the JSON schema
      that is sent to the LLM, so annotations are important)

All tools are registered via the module-level `register(mcp)` function so
that `server.py` never needs to know the implementation details.
"""

from __future__ import annotations

import math
import platform
import sys
from datetime import datetime, timezone
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from pydantic import Field


# ---------------------------------------------------------------------------
# Registration entry point
# ---------------------------------------------------------------------------

def register(mcp: FastMCP) -> None:
    """Attach all tools in this module to *mcp*."""

    # -----------------------------------------------------------------------
    # Arithmetic tools
    # -----------------------------------------------------------------------

    @mcp.tool(
        name="add",
        description="Add two numbers together and return their sum.",
    )
    def add(
        a: Annotated[float, Field(description="The first operand.")],
        b: Annotated[float, Field(description="The second operand.")],
    ) -> float:
        """Return a + b."""
        return a + b

    @mcp.tool(
        name="subtract",
        description="Subtract the second number from the first.",
    )
    def subtract(
        a: Annotated[float, Field(description="The minuend.")],
        b: Annotated[float, Field(description="The subtrahend.")],
    ) -> float:
        """Return a - b."""
        return a - b

    @mcp.tool(
        name="multiply",
        description="Multiply two numbers and return their product.",
    )
    def multiply(
        a: Annotated[float, Field(description="The first factor.")],
        b: Annotated[float, Field(description="The second factor.")],
    ) -> float:
        """Return a * b."""
        return a * b

    @mcp.tool(
        name="divide",
        description=(
            "Divide the first number by the second. "
            "Returns an error string if the divisor is zero."
        ),
    )
    def divide(
        a: Annotated[float, Field(description="The dividend.")],
        b: Annotated[float, Field(description="The divisor (must not be zero).")],
    ) -> float | str:
        """Return a / b, or an error message when b == 0."""
        if b == 0:
            # Return a human-readable error so the LLM can relay it to the user
            # instead of crashing the tool call.
            return "Error: division by zero is undefined."
        return a / b

    @mcp.tool(
        name="power",
        description="Raise a base to an exponent (base ** exponent).",
    )
    def power(
        base: Annotated[float, Field(description="The base value.")],
        exponent: Annotated[float, Field(description="The exponent.")],
    ) -> float:
        """Return base ** exponent."""
        return base ** exponent

    @mcp.tool(
        name="square_root",
        description=(
            "Return the square root of a non-negative number. "
            "Returns an error string for negative inputs."
        ),
    )
    def square_root(
        number: Annotated[
            float,
            Field(description="The non-negative number whose square root is needed."),
        ],
    ) -> float | str:
        """Return √number, or an error for negative inputs."""
        if number < 0:
            return f"Error: cannot compute square root of a negative number ({number})."
        return math.sqrt(number)

    @mcp.tool(
        name="factorial",
        description=(
            "Compute the factorial of a non-negative integer (n!). "
            "Returns an error string for negative inputs."
        ),
    )
    def factorial(
        n: Annotated[
            int,
            Field(description="A non-negative integer.", ge=0),
        ],
    ) -> int | str:
        """Return n! using Python's built-in math.factorial."""
        if n < 0:
            return "Error: factorial is only defined for non-negative integers."
        return math.factorial(n)

    # -----------------------------------------------------------------------
    # String utilities
    # -----------------------------------------------------------------------

    @mcp.tool(
        name="reverse_string",
        description="Reverse the characters in a string.",
    )
    def reverse_string(
        text: Annotated[str, Field(description="The string to reverse.")],
    ) -> str:
        """Return *text* with its characters in reverse order."""
        return text[::-1]

    @mcp.tool(
        name="word_count",
        description="Count the number of words in the given text.",
    )
    def word_count(
        text: Annotated[str, Field(description="The text to analyse.")],
    ) -> dict[str, int]:
        """Return a breakdown: total words, unique words, and character count."""
        words = text.split()
        return {
            "total_words": len(words),
            "unique_words": len(set(w.lower().strip(".,!?;:") for w in words)),
            "characters_with_spaces": len(text),
            "characters_without_spaces": len(text.replace(" ", "")),
        }

    @mcp.tool(
        name="to_uppercase",
        description="Convert a string to UPPERCASE.",
    )
    def to_uppercase(
        text: Annotated[str, Field(description="The string to convert.")],
    ) -> str:
        return text.upper()

    @mcp.tool(
        name="to_lowercase",
        description="Convert a string to lowercase.",
    )
    def to_lowercase(
        text: Annotated[str, Field(description="The string to convert.")],
    ) -> str:
        return text.lower()

    @mcp.tool(
        name="title_case",
        description="Convert a string to Title Case.",
    )
    def title_case(
        text: Annotated[str, Field(description="The string to convert.")],
    ) -> str:
        return text.title()

    @mcp.tool(
        name="is_palindrome",
        description=(
            "Check whether a string reads the same forwards and backwards "
            "(case-insensitive, ignoring spaces and punctuation)."
        ),
    )
    def is_palindrome(
        text: Annotated[str, Field(description="The string to test.")],
    ) -> dict[str, bool | str]:
        """Return whether *text* is a palindrome."""
        cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
        result = cleaned == cleaned[::-1]
        return {
            "is_palindrome": result,
            "original": text,
            "normalised": cleaned,
        }

    @mcp.tool(
        name="caesar_cipher",
        description=(
            "Encrypt or decrypt a message using the Caesar cipher "
            "(a simple letter-shift substitution). "
            "Use a negative shift to decrypt."
        ),
    )
    def caesar_cipher(
        text: Annotated[str, Field(description="The message to encode or decode.")],
        shift: Annotated[
            int,
            Field(description="Number of positions to shift each letter (negative to decode)."),
        ],
    ) -> str:
        """Apply a Caesar shift to every alphabetic character in *text*."""
        result: list[str] = []
        for ch in text:
            if ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                result.append(chr((ord(ch) - base + shift) % 26 + base))
            else:
                result.append(ch)
        return "".join(result)

    # -----------------------------------------------------------------------
    # System / environment tools
    # -----------------------------------------------------------------------

    @mcp.tool(
        name="get_current_time",
        description="Return the current UTC date and time as an ISO-8601 string.",
    )
    def get_current_time() -> str:
        """Return the current UTC timestamp."""
        return datetime.now(timezone.utc).isoformat()

    @mcp.tool(
        name="get_system_info",
        description=(
            "Return basic information about the system running this MCP server "
            "(OS, Python version, architecture)."
        ),
    )
    def get_system_info() -> dict[str, str]:
        """Gather platform metadata and return it as a dict."""
        return {
            "os": platform.system(),
            "os_version": platform.version(),
            "os_release": platform.release(),
            "architecture": platform.machine(),
            "processor": platform.processor() or "unknown",
            "python_version": sys.version,
            "python_executable": sys.executable,
            "hostname": platform.node(),
        }

    @mcp.tool(
        name="ping",
        description=(
            "Health-check tool. Returns 'pong' along with the server timestamp. "
            "Useful for verifying the MCP connection is alive."
        ),
    )
    def ping() -> dict[str, str]:
        """Lightweight liveness check."""
        return {
            "status": "pong",
            "server": "mcp-project",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
