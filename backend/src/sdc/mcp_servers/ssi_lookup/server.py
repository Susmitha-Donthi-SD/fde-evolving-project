"""SSI lookup MCP server (read-only, confidential data). See ``sdc.mcp_servers``."""

from typing import Any

from sdc.services.reference_data import get_ssi

TOOL_DESCRIPTION = (
    "Look up standing settlement instructions (custodian, BIC, account) for a "
    "counterparty_id. Read-only. Output is confidential: never echo account numbers "
    "into counterparty messages."
)


def get_ssi_tool(counterparty_id: str) -> dict[str, Any]:
    ssi = get_ssi(counterparty_id)
    return ssi if ssi is not None else {"error": f"no SSI for {counterparty_id}"}
