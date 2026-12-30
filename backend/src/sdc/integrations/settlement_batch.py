"""Legacy Settlement Core integration (increment 3.4).

Settlement Core has no API: it takes a flat file at cut-off and returns a response file
later. Locally we use folders; in AWS these become S3 prefixes.
Only APPROVED instructions may be written (four-eyes, no autonomous writes to core).
"""

import csv
from dataclasses import asdict, dataclass, fields
from pathlib import Path

HEADER = ["trade_id", "counterparty_id", "action", "approved_by"]


@dataclass(frozen=True)
class SettlementInstruction:
    trade_id: str
    counterparty_id: str
    action: str
    approved_by: str


def write_batch_file(instructions: list[SettlementInstruction], path: Path) -> Path:
    if any(not i.approved_by for i in instructions):
        raise ValueError("every instruction in a batch file needs an approver")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER, delimiter="|")
        writer.writeheader()
        writer.writerows(asdict(i) for i in instructions)
    return path


def read_batch_file(path: Path) -> list[SettlementInstruction]:
    names = {f.name for f in fields(SettlementInstruction)}
    with path.open(newline="") as fh:
        rows = csv.DictReader(fh, delimiter="|")
        return [SettlementInstruction(**{k: v for k, v in r.items() if k in names}) for r in rows]
