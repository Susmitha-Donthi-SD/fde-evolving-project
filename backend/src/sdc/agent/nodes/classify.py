"""Classify the break type.

Baseline is a keyword rule so the pipeline runs offline. Replace / combine with a
structured Converse call returning ``TriageResult`` JSON (increment 2.1).
"""

import re

from sdc.agent.state import AgentState
from sdc.domain import BreakType, Severity, TriageResult

_KEYWORDS: list[tuple[BreakType, tuple[str, ...]]] = [
    (BreakType.SSI_MISMATCH, ("ssi", "settlement instruction", "custodian", "bic")),
    (BreakType.ALLOCATION, ("allocation", "block", "sub-account")),
    (BreakType.PRICE_QTY_MISMATCH, ("price", "quantity", "qty")),
    (BreakType.UNMATCHED_CONFIRMATION, ("unmatched", "not affirmed", "unconfirmed")),
    (BreakType.CORPORATE_ACTION, ("dividend", "split", "merger", "corporate action")),
    (BreakType.INSUFFICIENT_SECURITIES, ("insufficient", "short", "lacks stock")),
]


_PATTERNS = [
    (bt, re.compile(r"\b(?:" + "|".join(map(re.escape, words)) + r")\b", re.IGNORECASE))
    for bt, words in _KEYWORDS
]


def rule_based_triage(text: str) -> TriageResult:
    for break_type, pattern in _PATTERNS:
        if pattern.search(text):
            return TriageResult(
                break_type=break_type,
                severity=Severity.MEDIUM,
                next_step="retrieve_sop",
                confidence=0.75,
            )
    return TriageResult(
        break_type=BreakType.UNKNOWN,
        severity=Severity.MEDIUM,
        next_step="escalate",
        confidence=0.2,
    )


def classify(state: AgentState) -> AgentState:
    state.triage = rule_based_triage(state.trade_break.description)
    state.log.append(f"classify: {state.triage.break_type} ({state.triage.confidence:.2f})")
    return state
