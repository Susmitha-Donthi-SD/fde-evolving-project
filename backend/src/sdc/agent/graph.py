"""Agent orchestration.

A plain-Python runner with the same shape as the target LangGraph graph so the
skeleton runs and is testable today. TODO(sprint-2, increment 2.6): ``uv add langgraph``
and replace with a ``StateGraph`` + checkpointer + ``interrupt()`` before ``act``.
"""

from collections.abc import Callable

from sdc.agent.nodes import act, classify, intake, lookup, propose, retrieve_sop
from sdc.agent.state import AgentState, AgentStatus
from sdc.config import get_settings
from sdc.domain import Approval, TradeBreak

Node = Callable[[AgentState], AgentState]

PRE_APPROVAL: list[tuple[str, Node]] = [
    ("intake", intake),
    ("classify", classify),
    ("retrieve_sop", retrieve_sop),
    ("lookup", lookup),
    ("propose", propose),
]


def _should_escalate(state: AgentState) -> bool:
    threshold = get_settings().confidence_escalation_threshold
    low_conf = state.triage is not None and state.triage.confidence < threshold
    return low_conf or "possible_prompt_injection" in state.flags


def run_until_approval(trade_break: TradeBreak) -> AgentState:
    """Run the graph up to the human-approval interrupt (or escalation)."""
    state = AgentState(trade_break=trade_break)
    max_steps = get_settings().agent_max_steps

    for name, node in PRE_APPROVAL:
        if state.steps >= max_steps:
            state.status = AgentStatus.FAILED
            state.log.append("step budget exhausted")
            return state
        state = node(state)
        state.steps += 1
        if name == "classify" and _should_escalate(state):
            state.status = AgentStatus.ESCALATED
            state.log.append("escalated: low confidence or suspicious input")
            return state

    state.status = AgentStatus.AWAITING_APPROVAL
    return state


def resume_with_approval(state: AgentState, approval: Approval) -> AgentState:
    """Resume a paused run with the analyst's decision."""
    if state.status is not AgentStatus.AWAITING_APPROVAL:
        raise ValueError(f"cannot resume a run in status {state.status}")
    state.approval = approval
    return act(state)
