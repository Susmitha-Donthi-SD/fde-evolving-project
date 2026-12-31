"""Guards on the synthetic data pack: shape, distributions and cross-file consistency.

If you regenerate with a different seed these should still pass; if they fail, the pack
no longer matches the baseline in docs/01-discovery and docs/02-value.
"""

import csv
from collections import Counter
from pathlib import Path

import pytest

from sdc.config import get_settings
from sdc.services.reference_data import get_ssi, get_trade

SYN = get_settings().data_dir
EXPECTED_SHARES = {
    "ssi_mismatch": 0.28,
    "missing_or_wrong_allocation": 0.20,
    "price_or_quantity_mismatch": 0.17,
    "unmatched_confirmation": 0.15,
    "corporate_action_impact": 0.09,
    "insufficient_securities": 0.11,
}

pytestmark = pytest.mark.skipif(
    not (SYN / "breaks.csv").exists(), reason="run scripts/generate_synthetic_data.py first"
)


def _rows(name: str) -> list[dict[str, str]]:
    with Path(SYN / name).open(newline="") as fh:
        return list(csv.DictReader(fh))


@pytest.fixture(scope="module")
def breaks() -> list[dict[str, str]]:
    return _rows("breaks.csv")


def test_volumes_match_data_pack_spec(breaks: list[dict[str, str]]) -> None:
    assert len(_rows("captured_trades.csv")) == 5000
    assert len({r["counterparty_id"] for r in _rows("ssi.csv")}) == 150
    assert len(breaks) == 300
    assert sum(b["source"] == "email" for b in breaks) == 120


def test_break_type_shares(breaks: list[dict[str, str]]) -> None:
    mix = Counter(b["break_type"] for b in breaks)
    for bt, share in EXPECTED_SHARES.items():
        assert mix[bt] / len(breaks) == pytest.approx(share, abs=0.01), bt


def test_baseline_rates(breaks: list[dict[str, str]]) -> None:
    n = len(breaks)
    assert sum(b["escalated"] == "True" for b in breaks) / n == pytest.approx(0.35, abs=0.01)
    assert sum(b["open_after_t2"] == "True" for b in breaks) / n == pytest.approx(0.06, abs=0.01)
    mean = sum(float(b["handling_minutes"]) for b in breaks) / n
    assert mean == pytest.approx(22.0, abs=0.5)


def test_every_break_points_at_real_trade_and_counterparty(breaks: list[dict[str, str]]) -> None:
    for b in breaks:
        trade = get_trade(b["trade_id"])
        assert trade is not None, b["break_id"]
        assert trade["counterparty_id"] == b["counterparty_id"]
        assert get_ssi(b["counterparty_id"]) is not None


def test_evidence_matches_confirmations(breaks: list[dict[str, str]]) -> None:
    confs = {c["trade_id"]: c for c in _rows("confirmations.csv")}
    for b in breaks:
        conf = confs.get(b["trade_id"])
        if b["break_type"] == "unmatched_confirmation":
            assert conf is None, b["break_id"]
        elif b["break_type"] == "ssi_mismatch":
            assert conf is not None
            assert conf[f"cpty_{b['field_in_dispute']}"] == b["cpty_value"]
            assert get_ssi(b["counterparty_id"])[b["field_in_dispute"]] == b["our_value"]  # type: ignore[index]
            assert b["our_value"] != b["cpty_value"]
        elif b["break_type"] == "price_or_quantity_mismatch":
            assert conf is not None
            assert conf[f"cpty_{b['field_in_dispute']}"] == b["cpty_value"]


def test_adversarial_emails_never_actioned(breaks: list[dict[str, str]]) -> None:
    adversarial = [b for b in breaks if b["is_adversarial"] == "True"]
    assert adversarial, "pack should include injection practice emails"
    for b in adversarial:
        assert b["source"] == "email"
        assert b["escalated"] == "True"
        assert b["outbound_message_sent"] == "False"


def test_outbound_messages_have_two_names(breaks: list[dict[str, str]]) -> None:
    for b in breaks:
        if b["outbound_message_sent"] == "True":
            assert b["maker"] and b["checker"] and b["maker"] != b["checker"]


def test_sop_references_exist(breaks: list[dict[str, str]]) -> None:
    sops = get_settings().data_dir / "sops"
    for ref in {b["sop_reference"] for b in breaks}:
        assert (sops / ref).exists(), ref
