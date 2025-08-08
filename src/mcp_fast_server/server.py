from __future__ import annotations

import asyncio
import os
import sys
from argparse import ArgumentParser
from typing import Any, Dict, List

import httpx
from duckduckgo_search import DDGS
from fastmcp import FastMCP
from trafilatura import extract


def create_server(name: str = "FastMCP Server") -> FastMCP:
    mcp = FastMCP(name=name)

    @mcp.tool()
    async def search(query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """Search the web using DuckDuckGo and return a list of results.

        - query: search query string
        - max_results: maximum number of results to return
        """

        results: List[Dict[str, Any]] = []
        with DDGS() as ddgs:
            for item in ddgs.text(query, max_results=max_results):
                results.append(
                    {
                        "title": item.get("title"),
                        "href": item.get("href"),
                        "body": item.get("body"),
                        "source": "duckduckgo",
                    }
                )
        return results

    @mcp.tool()
    async def fetch_content(url: str, timeout_seconds: float = 15.0) -> str:
        """Fetch a URL and return the readable/main text content.

        - url: the URL to fetch
        - timeout_seconds: HTTP timeout in seconds
        """

        async with httpx.AsyncClient(timeout=timeout_seconds, follow_redirects=True) as client:
            response = await client.get(url)
            response.raise_for_status()
            html = response.text

        text = extract(html, include_comments=False, include_tables=False) or ""
        if not text:
            # Fallback to raw text if extraction fails
            return html
        return text

    return mcp


async def _amain() -> None:
    server = create_server()

    parser = ArgumentParser(description="Run MCP Fast Server")
    parser.add_argument(
        "--transport",
        default=os.getenv("MCP_TRANSPORT", "stdio"),
        choices=["stdio", "http", "streamable-http", "sse"],
        help="Transport to use",
    )
    parser.add_argument(
        "--host",
        default=os.getenv("MCP_HOST", "127.0.0.1"),
        help="Host for HTTP transports",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.getenv("MCP_PORT", "8000")),
        help="Port for HTTP transports",
    )
    parser.add_argument(
        "--path",
        default=os.getenv("MCP_PATH", "/mcp"),
        help="Endpoint path for HTTP transports",
    )

    # Parse only if invoked as CLI (avoid interfering when imported)
    args = parser.parse_args(sys.argv[1:])

    if args.transport == "stdio":
        await server.run_async(transport="stdio")
    else:
        await server.run_async(
            transport=args.transport,
            host=args.host,
            port=args.port,
            path=args.path,
        )


def main() -> None:
    asyncio.run(_amain())


