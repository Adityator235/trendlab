"""Open-fill backtest: the bot buys at the NEXT open, not at the close that
produced the signal, so the backtest and the live bot agree on timing.

The decision made at close t is held over the interval open t -> open t+1, so
the daily return is open[t+1]/open[t] - 1 while the (shifted) signal is 1.
"""

import pandas as pd


def run_open_fill(df, signal, cost=0.0005):
    pos = signal.shift(1).fillna(0)                          # decided at close t-1
    ret = (df["Open"].shift(-1) / df["Open"] - 1).fillna(0)  # open t -> open t+1
    trades = pos.diff().abs().fillna(0)
    out = pos * ret - trades * cost
    out.name = "open_fill"
    return out