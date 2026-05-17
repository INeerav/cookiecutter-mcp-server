# cookiecutter-mcp-server

A [Cookiecutter](https://cookiecutter.readthedocs.io) template for building [Model Context Protocol (MCP)](https://modelcontextprotocol.io) servers in Python — with optional integrations baked in.

By [@ineerav](https://github.com/ineerav)

---

## What you get

- FastMCP server with tools and resources wired up
- Optional integrations: Anthropic API, REST API, SQLite database, Filesystem
- `pyproject.toml` with correct dependencies per integration
- GitHub Actions CI out of the box
- MCP Inspector support (`make inspect`)
- CLAUDE.md for Claude Code context
- Pytest tests ready to run

---

## Requirements

```bash
pip install cookiecutter
```

---

## Usage

```bash
cookiecutter gh:ineerav/cookiecutter-mcp-server
```

You'll be prompted:

| Variable | Default | Description |
|---|---|---|
| `project_name` | My MCP Server | Human-readable name |
| `project_slug` | my-mcp-server | Folder and package name (auto-derived) |
| `description` | A MCP server | Short description |
| `author_name` | Nirav Patel | Your name |
| `github_username` | ineerav | Your GitHub handle |
| `python_version` | 3.11 | Python version |
| `include_docker` | y | Add Dockerfile |
| `include_github_actions` | y | Add CI workflow |
| `integration` | none | One of: `none`, `anthropic_api`, `rest_api`, `database`, `filesystem` |

---

## Integrations

| Option | What it adds |
|---|---|
| `none` | Core tools only (hello, add) |
| `anthropic_api` | `ask_claude` tool — call Claude from your MCP server |
| `rest_api` | `get` / `post` tools — wrap any REST API |
| `database` | `query` / `execute` tools — SQLite in, JSON out |
| `filesystem` | `read_file` / `write_file` / `list_files` tools |

---

## After generation

```bash
cd my-mcp-server
cp .env.example .env   # add your credentials
make dev               # install
make inspect           # open MCP Inspector
make test              # run tests
```

---

## Connect to Claude Desktop

```json
{
  "mcpServers": {
    "my-mcp-server": {
      "command": "python",
      "args": ["-m", "my_mcp_server.server"],
      "cwd": "/path/to/my-mcp-server"
    }
  }
}
```

---

## License

MIT
