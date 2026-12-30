from pathlib import Path

import pytest

from sdc.integrations.settlement_batch import (
    SettlementInstruction,
    read_batch_file,
    write_batch_file,
)


def test_batch_round_trip(tmp_path: Path) -> None:
    rows = [SettlementInstruction("TRD-1", "CP-ALPHA", "amend_ssi", "analyst-1")]
    path = write_batch_file(rows, tmp_path / "out" / "batch.psv")
    assert read_batch_file(path) == rows


def test_batch_requires_approver(tmp_path: Path) -> None:
    rows = [SettlementInstruction("TRD-1", "CP-ALPHA", "amend_ssi", "")]
    with pytest.raises(ValueError, match="approver"):
        write_batch_file(rows, tmp_path / "batch.psv")
