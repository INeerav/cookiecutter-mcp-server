"""SQLite database integration — only included when integration=database."""

import os
import sqlite3
from pathlib import Path
from mcp.server.fastmcp import FastMCP


def register_db_tools(mcp: FastMCP) -> None:

    DB_PATH = Path(os.environ.get("DB_PATH", "data.db"))

    def _conn() -> sqlite3.Connection:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    @mcp.tool()
    def query(sql: str, params: list | None = None) -> list[dict]:
        """Run a SELECT query against the SQLite database.

        Args:
            sql: SQL SELECT statement.
            params: Optional list of bound parameters.
        """
        with _conn() as conn:
            rows = conn.execute(sql, params or []).fetchall()
            return [dict(r) for r in rows]

    @mcp.tool()
    def execute(sql: str, params: list | None = None) -> str:
        """Run an INSERT / UPDATE / DELETE statement.

        Args:
            sql: SQL statement to execute.
            params: Optional list of bound parameters.
        """
        with _conn() as conn:
            cur = conn.execute(sql, params or [])
            conn.commit()
            return f"OK — {cur.rowcount} row(s) affected."
