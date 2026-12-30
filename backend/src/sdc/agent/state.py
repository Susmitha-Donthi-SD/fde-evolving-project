"""Typed agent state. Mirrors what a LangGraph ``StateGraph`` will carry."""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field

from sdc.domain import Approval, Citation, ProposedAction, TradeBreak, TriageResult


class AgentStatus(StrEnum):
    RUNNING = "running"
    AWAITING_APPROVAL = "awaiting_approval"
    ESCALATED = "escalated"
    DONE = "done"
    FAILED = "failed"


class AgentState(BaseModel):
    trade_break: TradeBreak
    status: AgentStatus = AgentStatus.RUNNING
    steps: int = 0
    triage: TriageResult | None = None
    citations: list[Citation] = Field(default_factory=list)
    tool_results: dict[str, Any] = Field(default_factory=dict)
    proposal: ProposedAction | None = None
    approval: Approval | None = None
    flags: list[str] = Field(default_factory=list)
    log: list[str] = Field(default_factory=list)
