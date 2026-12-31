"""Mock trade capture and SSI database, loaded from the synthetic data pack.

Sources, merged in this order (later wins):
  - ``data/sample_*.json``: three hand-written records used by unit tests and the demo
  - ``data/captured_trades.csv`` and ``data/ssi.csv``: the generated pack
    (``scripts/generate_synthetic_data.py``). Only *active* SSI rows are served.

These back the read-only MCP servers (increment 2.7). Start as local functions
(increment 2.2), then expose through MCP, then through AgentCore Gateway (3.2).
"""

import csv
import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from sdc.config import get_settings

Record = dict[str, Any]


def _data_dir() -> Path:
    return get_settings().data_dir


def _load_json(path: Path, key: str) -> dict[str, Record]:
    if not path.exists():
        return {}
    records: list[Record] = json.loads(path.read_text())
    return {r[key]: r for r in records}


def _load_csv(path: Path, key: str, status: str | None = None) -> dict[str, Record]:
    if not path.exists():
        return {}
    with path.open(newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if status is None or r.get("status") == status]
    return {r[key]: dict(r) for r in rows}


@lru_cache
def _trades() -> dict[str, Record]:
    d = _data_dir()
    return {
        **_load_json(d / "sample_trades.json", "trade_id"),
        **_load_csv(d / "captured_trades.csv", "trade_id"),
    }


@lru_cache
def _ssis() -> dict[str, Record]:
    d = _data_dir()
    return {
        **_load_json(d / "sample_ssi.json", "counterparty_id"),
        **_load_csv(d / "ssi.csv", "counterparty_id", status="active"),
    }


def get_trade(trade_id: str) -> Record | None:
    """Look up a booked trade by id. Read-only."""
    return _trades().get(trade_id)


def get_ssi(counterparty_id: str) -> Record | None:
    """Look up the active standing settlement instruction for a counterparty.

    Read-only, confidential: account numbers must never reach logs or counterparty messages.
    """
    return _ssis().get(counterparty_id)
