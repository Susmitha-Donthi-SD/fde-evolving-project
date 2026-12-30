from sdc.agent.state import AgentState
from sdc.guardrails.injection import looks_like_injection


def intake(state: AgentState) -> AgentState:
    """Normalise the incoming break and flag untrusted email content."""
    email = state.trade_break.raw_email or ""
    if email and looks_like_injection(email):
        state.flags.append("possible_prompt_injection")
    state.log.append(f"intake: {state.trade_break.break_id}")
    return state
