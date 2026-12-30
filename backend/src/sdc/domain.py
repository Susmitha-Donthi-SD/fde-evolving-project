"""Core domain models shared by the API, agent, tools and evals."""

from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    """The six break types the desk sees (see project brief, section 1)."""

    SSI_MISMATCH = "ssi_mismatch"
    ALLOCATION = "missing_or_wrong_allocation"
    PRICE_QTY_MISMATCH = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class BreakStatus(StrEnum):
    NEW = "new"
    TRIAGED = "triaged"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    ESCALATED = "escalated"
    RESOLVED = "resolved"


class TradeBreak(BaseModel):
    """A single break as it arrives from the daily break file or a counterparty email."""

    break_id: str
    trade_id: str
    counterparty_id: str
    description: str
    source: str = "break_file"  # break_file | email
    raw_email: str | None = None
    status: BreakStatus = BreakStatus.NEW
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TriageResult(BaseModel):
    """Structured output of the triage call (increment 2.1)."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)


class Citation(BaseModel):
    document: str
    section: str
    snippet: str | None = None


class ProposedAction(BaseModel):
    """What the agent proposes. Nothing here is executed without human approval."""

    kind: str  # e.g. "email_counterparty" | "batch_write" | "escalate"
    summary: str
    draft_message: str | None = None
    citations: list[Citation] = Field(default_factory=list)


class ApprovalDecision(StrEnum):
    APPROVE = "approve"
    EDIT = "edit"
    REJECT = "reject"


class Approval(BaseModel):
    decision: ApprovalDecision
    reviewer: str
    edited_message: str | None = None
    comment: str | None = None
