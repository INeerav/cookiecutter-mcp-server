"""Basic smoke tests for {{ cookiecutter.project_name }}."""

from {{ cookiecutter.project_slug }}.server import mcp


def test_server_has_name():
    assert mcp.name == "{{ cookiecutter.project_name }}"


def test_tools_registered():
    tool_names = [t.name for t in mcp._tool_manager.list_tools()]
    assert "hello" in tool_names
    assert "add" in tool_names


def test_add_tool():
    result = 2.0 + 3.0
    assert result == 5.0
