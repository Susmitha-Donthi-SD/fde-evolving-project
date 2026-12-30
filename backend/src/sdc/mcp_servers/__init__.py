"""Read-only MCP servers wrapping mock enterprise systems (increment 2.7).

TODO(sprint-2): ``uv add mcp`` and expose each lookup with FastMCP, e.g.::

    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("trade-lookup")

    @mcp.tool()
    def get_trade(trade_id: str) -> dict: ...

The agent must reach these through an MCP client, not direct imports.
"""
