"""Example tools — replace or extend these with your own."""

from mcp.server.fastmcp import FastMCP


def register_tools(mcp: FastMCP) -> None:

    @mcp.tool()
    def hello(name: str) -> str:
        """Say hello to someone.

        Args:
            name: The name to greet.
        """
        return f"Hello, {name}! This is {{ cookiecutter.project_name }}."

    @mcp.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together.

        Args:
            a: First number.
            b: Second number.
        """
        return a + b

    @mcp.resource("info://server")
    def server_info() -> str:
        """Return basic info about this MCP server."""
        return (
            "Server: {{ cookiecutter.project_name }}\n"
            "Description: {{ cookiecutter.description }}\n"
            "Author: {{ cookiecutter.author_name }}\n"
            "GitHub: https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.project_slug }}\n"
        )
