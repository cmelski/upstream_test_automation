from pathlib import Path
import json
from datetime import datetime, timezone
from automation.models.trade_schema import TradeFeed
DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "reference_data.json"
# price within expected range
# symbol exists in reference list
# timestamp not stale
# volume not negative


def test_price_positive(upstream_client):
    trade = upstream_client.get_trade()

    assert trade["price"] > 0


def test_valid_symbol(upstream_client):
    trade = upstream_client.get_trade()
    with open(DATA_FILE) as f:
        ref_symbols = json.load(f)["reference_data"]["symbols"]

    assert trade["symbol"] in ref_symbols


def test_feed_not_stale(upstream_client):
    payload = upstream_client.get_trade()

    trade = TradeFeed(**payload)

    print(f'current UTC time: {datetime.now(timezone.utc)}')
    age = datetime.now(timezone.utc) - trade.timestamp

    assert age.seconds < 30


def test_valid_price_range(upstream_client):
    trade = upstream_client.get_trade()
    with open(DATA_FILE) as f:
        valid_price_ranges = json.load(f)["reference_data"]["valid_price_ranges"]

    trade_price = trade["price"]
    symbol_valid_price_range = valid_price_ranges[trade["symbol"]]
    lower_range = symbol_valid_price_range.split(',')[0]
    upper_range = symbol_valid_price_range.split(',')[1]

    assert trade_price >= float(lower_range)
    assert trade_price <= float(upper_range)
