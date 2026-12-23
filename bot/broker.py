"""Thin broker wrappers. The real Alpaca client is imported lazily so tests
and dry-runs never need the library or the network."""


class FakeBroker:
    """Records intended orders instead of sending them (tests + dry-run)."""

    def __init__(self):
        self.orders = []
        self.positions = {}

    def position(self, symbol):
        return self.positions.get(symbol, 0)

    def submit(self, symbol, qty, side):
        self.orders.append((symbol, qty, side))
        return {"status": "recorded", "symbol": symbol, "qty": qty, "side": side}


class PaperBroker:
    # Thin wrapper around alpaca-py. Verify method names against
    # docs.alpaca.markets before the first real run; paper=True is hard-coded.
    def __init__(self, key, secret):
        from alpaca.trading.client import TradingClient
        self.client = TradingClient(key, secret, paper=True)

    def position(self, symbol):
        try:
            pos = self.client.get_open_position(symbol)
            return 1 if float(pos.qty) > 0 else 0
        except Exception:
            return 0  # no open position means cash

    def submit(self, symbol, qty, side):
        from alpaca.trading.enums import OrderSide, TimeInForce
        from alpaca.trading.requests import MarketOrderRequest
        req = MarketOrderRequest(
            symbol=symbol, qty=qty,
            side=OrderSide.BUY if side == "buy" else OrderSide.SELL,
            time_in_force=TimeInForce.DAY)  # day order, queues for next open
        return self.client.submit_order(req)