import pytest
from automation.clients.upstream_client import UpstreamClient
from automation.clients.api_client import APIClient
from automation.clients.trade_processor import TradeProcessor


@pytest.fixture
def upstream_client():
    upstream_client = UpstreamClient()
    return upstream_client

@pytest.fixture
def api_client():
    api_client = APIClient()
    return api_client

@pytest.fixture
def trade_processor():
    trade_processor = TradeProcessor()
    return trade_processor

