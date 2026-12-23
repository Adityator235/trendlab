"""The referee: a 0/1 signal becomes daily returns (PLAN.md §2, D-01/D-02).

No strategy logic lives here. The engine owns the two fairness rules:
  * the one-day shift (you act on tomorrow, never on today's close), and
  * the per-flip transaction cost.
"""

import pandas as pd

from . import config


def run_backtest(px, signal, cost=config.COST):
    """Daily strategy returns from a 0/1 signal indexed like `px`.

    position = signal.shift(1)   -> no look-ahead bias
    trades   = |position change| -> 1 charged per flip
    returns  = position * price_return - trades * cost
    """
    # Guard the two ways a caller can silently cheat or misalign: a signal
    # that isn't a 0/1 card, or one whose days don't line up with the prices.
    if not signal.index.equals(px.index):
        raise ValueError("signal and prices are not day-for-day aligned")
    if not signal.isin([0, 1]).all():
        raise ValueError("signal must be 0 (cash) or 1 (hold)")

    pos = signal.shift(1).fillna(0)
    r = px.pct_change().fillna(0)
    trades = pos.diff().abs().fillna(0)
    return pos * r - trades * cost