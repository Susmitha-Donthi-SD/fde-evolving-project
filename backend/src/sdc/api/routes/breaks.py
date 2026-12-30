from fastapi import APIRouter, HTTPException

from sdc.agent.graph import resume_with_approval, run_until_approval
from sdc.agent.state import AgentState, AgentStatus
from sdc.api.store import store
from sdc.domain import Approval, ApprovalDecision, BreakStatus, TradeBreak

router = APIRouter(tags=["breaks"])

_STATUS_MAP = {
    AgentStatus.AWAITING_APPROVAL: BreakStatus.PENDING_APPROVAL,
    AgentStatus.ESCALATED: BreakStatus.ESCALATED,
}


def _get_break(break_id: str) -> TradeBreak:
    tb = store.breaks.get(break_id)
    if tb is None:
        raise HTTPException(status_code=404, detail=f"break {break_id} not found")
    return tb


@router.get("/breaks")
def list_breaks() -> list[TradeBreak]:
    return list(store.breaks.values())


@router.get("/breaks/{break_id}")
def get_break(break_id: str) -> TradeBreak:
    return _get_break(break_id)


@router.post("/breaks/{break_id}/triage")
def triage_break(break_id: str) -> AgentState:
    tb = _get_break(break_id)
    state = run_until_approval(tb)
    tb.status = _STATUS_MAP.get(state.status, BreakStatus.TRIAGED)
    store.save_run(state)
    return state


@router.get("/breaks/{break_id}/run")
def get_run(break_id: str) -> AgentState:
    state = store.runs.get(break_id)
    if state is None:
        raise HTTPException(status_code=404, detail="no run for this break yet")
    return state


@router.post("/breaks/{break_id}/approval")
def submit_approval(break_id: str, approval: Approval) -> AgentState:
    tb = _get_break(break_id)
    state = store.runs.get(break_id)
    if state is None:
        raise HTTPException(status_code=404, detail="no run for this break yet")
    try:
        state = resume_with_approval(state, approval)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    tb.status = (
        BreakStatus.REJECTED
        if approval.decision is ApprovalDecision.REJECT
        else BreakStatus.APPROVED
    )
    store.save_run(state)
    return state
