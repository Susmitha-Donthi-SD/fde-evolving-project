from sdc.agent.state import AgentState
from sdc.rag.retriever import retrieve


def retrieve_sop(state: AgentState) -> AgentState:
    assert state.triage is not None  # noqa: S101 - graph ordering guarantees this
    query = f"{state.triage.break_type.value} {state.trade_break.description}"
    state.citations = retrieve(query, top_k=3)
    state.log.append(f"retrieve_sop: {len(state.citations)} citations")
    return state
