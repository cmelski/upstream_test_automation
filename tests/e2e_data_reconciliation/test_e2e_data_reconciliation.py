
import pytest


@pytest.mark.e2e_recon
def test_e2e_recon(upstream_client, api_client):
    upstream_trade = upstream_client.get_trade()
    api_trade = api_client.get_system_trade()

    assert upstream_trade['price'] == api_trade['price']