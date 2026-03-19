
from pathlib import Path
import json
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "expected_fields.json"


class UpstreamClient:
    def __init__(self):
        pass

    def get_trade(self):
        with open(DATA_FILE) as f:
            trade = json.load(f)
            return trade

    def get_feed_status(self):
        return {
            'status': 'ACTIVE'
        }
