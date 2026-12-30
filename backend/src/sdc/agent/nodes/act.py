"""Execute an approved action. Only reachable after a human approval decision."""

from sdc.agent.state import AgentState, AgentStatus
from sdc.domain import ApprovalDecision


def act(state: AgentState) -> AgentState:
    if state.approval is None:
        raise RuntimeError("act() called without a human approval decision")

    if state.approval.decision is ApprovalDecision.REJECT:
        state.log.append(f"act: rejected by {state.approval.reviewer}")
    else:
        if state.approval.decision is ApprovalDecision.EDIT and state.proposal:
            state.proposal.draft_message = state.approval.edited_message
        # TODO(sprint-3): send via ops console / write batch file.
        state.log.append(f"act: {state.approval.decision} by {state.approval.reviewer}")
    state.status = AgentStatus.DONE
    return state
