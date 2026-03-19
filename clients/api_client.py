
from pathlib import Path
import json
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "expected_fields.json"


class APIClient:
    def __init__(self):
        pass

    def get_system_trade(self):
        with open(DATA_FILE) as f:
            trade = json.load(f)
            return trade
