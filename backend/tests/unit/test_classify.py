import pytest

from sdc.agent.nodes.classify import rule_based_triage
from sdc.domain import BreakType


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("SSI mismatch on custodian", BreakType.SSI_MISMATCH),
        ("Block allocation missing", BreakType.ALLOCATION),
        ("Price differs from confirmation", BreakType.PRICE_QTY_MISMATCH),
        ("Confirmation not affirmed by counterparty", BreakType.UNMATCHED_CONFIRMATION),
        ("Dividend changes entitlement", BreakType.CORPORATE_ACTION),
        ("Seller has insufficient securities", BreakType.INSUFFICIENT_SECURITIES),
    ],
)
def test_rule_based_triage_known_types(text: str, expected: BreakType) -> None:
    assert rule_based_triage(text).break_type is expected


def test_rule_based_triage_unknown_is_low_confidence() -> None:
    result = rule_based_triage("something odd happened")
    assert result.break_type is BreakType.UNKNOWN
    assert result.confidence < 0.5
