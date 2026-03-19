import json

import pytest
from pathlib import Path
DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "historical_trades.json"


def get_sample_trades():
    with open(DATA_FILE) as f:
        trades = json.load(f)["trades"]
        return trades


@pytest.mark.parametrize('trade', get_sample_trades())
@pytest.mark.historical_trades
def test_historical_trades(trade_processor, trade):

    result = trade_processor.process_trade(trade)
    assert result == 'processed'



