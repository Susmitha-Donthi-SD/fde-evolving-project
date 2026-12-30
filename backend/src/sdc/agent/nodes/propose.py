"""Propose a resolution and draft a counterparty message (never sent from here)."""

from sdc.agent.state import AgentState
from sdc.domain import ProposedAction


def propose(state: AgentState) -> AgentState:
    assert state.triage is not None  # noqa: S101
    tb = state.trade_break
    # TODO(sprint-2): draft with the LLM, grounded in citations + tool results.
    draft = (
        f"Dear counterparty,\n\nRegarding trade {tb.trade_id}: we have identified a "
        f"{state.triage.break_type.value.replace('_', ' ')}. Please review and confirm "
        "your records.\n\nKind regards,\nNorthbridge Settlement Operations"
    )
    state.proposal = ProposedAction(
        kind="email_counterparty",
        summary=f"Contact {tb.counterparty_id} about {state.triage.break_type.value}",
        draft_message=draft,
        citations=state.citations,
    )
    state.log.append("propose: draft ready")
    return state
