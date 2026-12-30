"""Mock trade capture and SSI database, loaded from the synthetic data pack.

These back the read-only MCP servers (increment 2.7). Start as local functions
(increment 2.2), then expose through MCP, then through AgentCore Gateway (3.2).
"""

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from sdc.config import get_settings


def _load(name: str, data_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    path = (data_dir or get_settings().data_dir) / name
    if not path.exists():
        return {}
    records: list[dict[str, Any]] = json.loads(path.read_text())
    key = "trade_id" if "trade" in name else "counterparty_id"
    return {r[key]: r for r in records}


@lru_cache
def _trades() -> dict[str, dict[str, Any]]:
    return _load("sample_trades.json")


@lru_cache
def _ssis() -> dict[str, dict[str, Any]]:
    return _load("sample_ssi.json")


def get_trade(trade_id: str) -> dict[str, Any] | None:
    """Look up a booked trade by id. Read-only."""
    return _trades().get(trade_id)


def get_ssi(counterparty_id: str) -> dict[str, Any] | None:
    """Look up standing settlement instructions for a counterparty. Read-only, confidential."""
    return _ssis().get(counterparty_id)
