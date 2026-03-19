from automation.models.trade_schema import TradeFeed


class TradeProcessor:
    def __init__(self):
        pass

    def process_trade(self, trade):
        print(trade)
        TradeFeed(**trade)

        return 'processed'
