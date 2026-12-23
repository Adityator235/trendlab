"""The guard rails: allowed symbols, position limit, duplicate-order stop."""


class Safety:
    def __init__(self, allowed_symbols=("SPY",), max_positions=1):
        self.allowed = set(allowed_symbols)
        self.max_positions = max_positions
        self._seen = set()  # (date, symbol, action) we already approved

    def check(self, symbol, action, date, current_positions):
        # Each guard returns (ok, reason) so the log can say *why* we stopped.
        if symbol not in self.allowed:
            return False, f"{symbol} is not on the allowed list"
        if action == "buy" and len(current_positions) >= self.max_positions:
            return False, "already at the position limit"
        key = (date, symbol, action)
        if key in self._seen:
            return False, "duplicate order for this date+action"
        self._seen.add(key)
        return True, "ok"