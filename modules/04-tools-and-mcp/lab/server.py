"""Module 4 lab: an MCP server that lets Claude use a bike shop's stock system.

This version runs, but its tools are hard to use well. Run `pytest`, then fix
them. See README.md for the brief.
"""
from mcp.server.mcpserver import MCPServer

from shop import Shop


def build_server(shop):
    server = MCPServer("bike-shop")

    @server.tool()
    def search(q: str) -> list:
        """Search."""
        return [vars(p) for p in shop.parts if q.lower() in p.name.lower()]

    @server.tool()
    def get_part(id: str) -> dict:
        """Get a part."""
        return vars(shop.get(id))

    @server.tool()
    def reserve(id: str, n: int) -> str:
        """Reserve."""
        shop.get(id).stock -= n
        return "ok"

    return server


if __name__ == "__main__":
    build_server(Shop()).run()      # talks over stdio
