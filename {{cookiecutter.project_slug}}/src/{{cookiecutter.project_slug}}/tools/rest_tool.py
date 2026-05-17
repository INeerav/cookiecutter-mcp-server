"""REST API integration — only included when integration=rest_api."""

import os
import httpx
from mcp.server.fastmcp import FastMCP


def register_rest_tools(mcp: FastMCP) -> None:

    BASE_URL = os.environ.get("API_BASE_URL", "https://api.example.com")
    API_KEY  = os.environ.get("API_KEY", "")

    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}

    @mcp.tool()
    def get(endpoint: str, params: dict | None = None) -> dict:
        """Make a GET request to the configured REST API.

        Args:
            endpoint: API endpoint path (e.g. /users/123).
            params: Optional query parameters.
        """
        with httpx.Client(base_url=BASE_URL, headers=headers) as client:
            r = client.get(endpoint, params=params or {})
            r.raise_for_status()
            return r.json()

    @mcp.tool()
    def post(endpoint: str, body: dict) -> dict:
        """Make a POST request to the configured REST API.

        Args:
            endpoint: API endpoint path.
            body: JSON body to send.
        """
        with httpx.Client(base_url=BASE_URL, headers=headers) as client:
            r = client.post(endpoint, json=body)
            r.raise_for_status()
            return r.json()
