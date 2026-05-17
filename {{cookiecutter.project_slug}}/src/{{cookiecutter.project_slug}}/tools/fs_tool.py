"""Filesystem integration — only included when integration=filesystem."""

import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP


def register_fs_tools(mcp: FastMCP) -> None:

    ROOT = Path(os.environ.get("FS_ROOT", ".")).resolve()

    def _safe(path: str) -> Path:
        p = (ROOT / path).resolve()
        if not str(p).startswith(str(ROOT)):
            raise ValueError("Path outside allowed root.")
        return p

    @mcp.tool()
    def read_file(path: str) -> str:
        """Read a file's contents.

        Args:
            path: Relative path from FS_ROOT.
        """
        return _safe(path).read_text()

    @mcp.tool()
    def write_file(path: str, content: str) -> str:
        """Write content to a file (creates if not exists).

        Args:
            path: Relative path from FS_ROOT.
            content: Text content to write.
        """
        p = _safe(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        return f"Written: {path}"

    @mcp.tool()
    def list_files(directory: str = ".") -> list[str]:
        """List files in a directory.

        Args:
            directory: Relative directory path from FS_ROOT.
        """
        return [str(f.relative_to(ROOT)) for f in _safe(directory).rglob("*") if f.is_file()]
