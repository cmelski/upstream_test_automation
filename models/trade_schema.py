from pydantic import BaseModel
from datetime import datetime


class TradeFeed(BaseModel):
    symbol: str
    price: float
    timestamp: datetime
