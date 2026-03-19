import pytest


@pytest.mark.feed_monitoring
def test_feed_monitoring(upstream_client):
    feed = upstream_client.get_feed_status()

    assert feed['status'] == 'ACTIVE'
