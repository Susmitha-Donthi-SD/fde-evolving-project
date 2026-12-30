"""In-memory store for breaks and agent runs.

TODO(sprint-3): replace with a durable store (DynamoDB / AgentCore Memory) and an
audit trail table so compliance can see who approved what.
"""

import json
from threading import Lock

from sdc.agent.state import AgentState
from sdc.config import get_settings
from sdc.domain import TradeBreak


class Store:
    def __init__(self) -> None:
        self._lock = Lock()
        self.breaks: dict[str, TradeBreak] = {}
        self.runs: dict[str, AgentState] = {}

    def load_samples(self) -> None:
        path = get_settings().data_dir / "sample_breaks.json"
        if path.exists():
            for raw in json.loads(path.read_text()):
                tb = TradeBreak.model_validate(raw)
                self.breaks[tb.break_id] = tb

    def save_run(self, state: AgentState) -> None:
        with self._lock:
            self.runs[state.trade_break.break_id] = state


store = Store()
store.load_samples()
