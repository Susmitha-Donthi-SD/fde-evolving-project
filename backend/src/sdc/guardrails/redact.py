"""Redaction helpers: account numbers must never appear in logs or traces (increment 3.7)."""

import re

# Long digit runs (IBAN-ish / account-ish). Tune against the synthetic SSI data pack.
_ACCOUNT_RE = re.compile(r"\b(?:[A-Z]{2}\d{2}[A-Z0-9]{8,30}|\d{8,18})\b")


def mask_account_numbers(text: str, keep_last: int = 4) -> str:
    """Replace account-like tokens with ``****1234`` style masks."""

    def _mask(match: re.Match[str]) -> str:
        token = match.group(0)
        return "*" * 4 + token[-keep_last:] if len(token) > keep_last else "*" * len(token)

    return _ACCOUNT_RE.sub(_mask, text)
