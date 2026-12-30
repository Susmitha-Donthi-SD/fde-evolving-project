"""Trade lookup MCP server (read-only). See ``sdc.mcp_servers`` for the wiring plan."""

from typing import Any

from sdc.services.reference_data import get_trade

TOOL_DESCRIPTION = (
    "Look up a booked trade by trade_id. Returns instrument, side, quantity, price, "
    "trade date, settlement date and counterparty_id. Read-only."
)


def get_trade_tool(trade_id: str) -> dict[str, Any]:
    trade = get_trade(trade_id)
    return trade if trade is not None else {"error": f"trade {trade_id} not found"}
