"""{{ cookiecutter.project_name }} — main MCP server entry point."""

from mcp.server.fastmcp import FastMCP
from .tools.example import register_tools
{%- if cookiecutter.integration == "anthropic_api" %}
from .tools.anthropic_tool import register_anthropic_tools
{%- endif %}
{%- if cookiecutter.integration == "rest_api" %}
from .tools.rest_tool import register_rest_tools
{%- endif %}
{%- if cookiecutter.integration == "database" %}
from .tools.db_tool import register_db_tools
{%- endif %}
{%- if cookiecutter.integration == "filesystem" %}
from .tools.fs_tool import register_fs_tools
{%- endif %}

mcp = FastMCP(
    name="{{ cookiecutter.project_name }}",
    instructions="{{ cookiecutter.description }}",
)

# Register core tools
register_tools(mcp)

{%- if cookiecutter.integration == "anthropic_api" %}
register_anthropic_tools(mcp)
{%- endif %}
{%- if cookiecutter.integration == "rest_api" %}
register_rest_tools(mcp)
{%- endif %}
{%- if cookiecutter.integration == "database" %}
register_db_tools(mcp)
{%- endif %}
{%- if cookiecutter.integration == "filesystem" %}
register_fs_tools(mcp)
{%- endif %}


def main():
    mcp.run()


if __name__ == "__main__":
    main()
