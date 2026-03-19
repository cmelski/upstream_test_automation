from automation.models.trade_schema import TradeFeed


def test_trade_schema(upstream_client):

    payload = upstream_client.get_trade()

    TradeFeed(**payload)
