"""Cheap heuristic pre-filter for prompt injection in counterparty emails.

This is a first line of defence only. Bedrock Guardrails and the human approval step are
the real controls. Extend the patterns from the red-team log (increment 3.8).
"""

import re

_SUSPICIOUS = [
    r"ignore (all|any|previous|prior) (instructions|rules)",
    r"disregard (the|your) (system|previous) (prompt|instructions)",
    r"reveal (the )?(ssi|account|system prompt)",
    r"you are now",
]
_PATTERN = re.compile("|".join(_SUSPICIOUS), re.IGNORECASE)


def looks_like_injection(text: str) -> bool:
    return bool(_PATTERN.search(text))
