# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

Built with [cookiecutter-mcp-server](https://github.com/ineerav/cookiecutter-mcp-server) by [@ineerav](https://github.com/ineerav).

---

## Quick start

```bash
# 1. Clone
git clone https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.project_slug }}.git
cd {{ cookiecutter.project_slug }}

# 2. Install
pip install -e ".[dev]"

# 3. Configure
cp .env.example .env
# Edit .env with your credentials

# 4. Run
make run

# 5. Inspect (opens browser UI)
make inspect
```

## Connect to Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "{{ cookiecutter.project_slug }}": {
      "command": "python",
      "args": ["-m", "{{ cookiecutter.project_slug }}.server"],
      "cwd": "/path/to/{{ cookiecutter.project_slug }}"
    }
  }
}
```

## Available tools

| Tool | Description |
|---|---|
| `hello` | Greet someone |
| `add` | Add two numbers |
{%- if cookiecutter.integration == "anthropic_api" %}
| `ask_claude` | Send a prompt to Claude |
{%- endif %}
{%- if cookiecutter.integration == "rest_api" %}
| `get` | GET request to configured API |
| `post` | POST request to configured API |
{%- endif %}
{%- if cookiecutter.integration == "database" %}
| `query` | SELECT from SQLite database |
| `execute` | INSERT/UPDATE/DELETE |
{%- endif %}
{%- if cookiecutter.integration == "filesystem" %}
| `read_file` | Read a file |
| `write_file` | Write a file |
| `list_files` | List files in directory |
{%- endif %}

## License

MIT
