"""Ground the break in system-of-record data.

TODO(sprint-2): call these through an MCP client instead of importing them directly.
"""

from sdc.agent.state import AgentState
from sdc.mcp_servers.ssi_lookup.server import get_ssi_tool
from sdc.mcp_servers.trade_lookup.server import get_trade_tool


def lookup(state: AgentState) -> AgentState:
    tb = state.trade_break
    state.tool_results["get_trade"] = get_trade_tool(tb.trade_id)
    state.tool_results["get_ssi"] = get_ssi_tool(tb.counterparty_id)
    state.log.append("lookup: get_trade, get_ssi")
    return state
