# {{ cookiecutter.project_name }} — Claude Code Context

## What this is
An MCP server built from [cookiecutter-mcp-server](https://github.com/ineerav/cookiecutter-mcp-server).
Integration: {{ cookiecutter.integration }}

## Structure
- `src/{{ cookiecutter.project_slug }}/server.py` — FastMCP entry point
- `src/{{ cookiecutter.project_slug }}/tools/` — all tools registered here
- `src/{{ cookiecutter.project_slug }}/resources/` — MCP resources
- `tests/` — pytest test suite

## Running
```bash
make dev        # install with dev deps
make run        # start the server
make inspect    # open MCP inspector in browser
make test       # run tests
```

## Adding a new tool
Add a function decorated with `@mcp.tool()` in `tools/example.py` or create a new file in `tools/` and register it in `server.py`.
