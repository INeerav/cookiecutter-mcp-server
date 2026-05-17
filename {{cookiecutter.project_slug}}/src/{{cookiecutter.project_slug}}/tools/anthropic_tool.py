"""Anthropic API integration — only included when integration=anthropic_api."""

import os
import anthropic
from mcp.server.fastmcp import FastMCP


def register_anthropic_tools(mcp: FastMCP) -> None:

    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    @mcp.tool()
    def ask_claude(prompt: str, model: str = "claude-sonnet-4-6") -> str:
        """Send a prompt to Claude and return the response.

        Args:
            prompt: The question or instruction for Claude.
            model: Claude model to use (default: claude-sonnet-4-6).
        """
        message = client.messages.create(
            model=model,
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text
