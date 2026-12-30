import pytest

from sdc.domain import TradeBreak


@pytest.fixture
def ssi_break() -> TradeBreak:
    return TradeBreak(
        break_id="BRK-T1",
        trade_id="TRD-10001",
        counterparty_id="CP-ALPHA",
        description="SSI mismatch: custodian BIC differs from standing instruction",
    )
