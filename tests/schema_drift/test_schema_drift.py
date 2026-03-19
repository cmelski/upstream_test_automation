from pathlib import Path
import json
import pytest
from datetime import datetime, timezone
from automation.models.trade_schema import TradeFeed
DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "reference_data.json"
# price within expected range
# symbol exists in reference list
# timestamp not stale
# volume not negative

@pytest.mark.schema_drift
def test_schema_drift(upstream_client):
    payload = upstream_client.get_trade()

    expected_fields = {"symbol", "price", "timestamp"}

    assert set(payload.keys()) == expected_fields
