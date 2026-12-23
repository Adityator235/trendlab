"""D-08: perturb future prices; past positions must not move."""

import numpy as np
import pandas as pd

from trendlab import strategies
from trendlab.engine import run_backtest


def _px(n=600, seed=0):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2020-01-01", periods=n)
    return pd.Series(np.exp(np.cumsum(rng.normal(0.0003, 0.01, n))), index=idx)


def test_past_positions_unchanged_when_future_perturbed():
    px = _px()
    base = run_backtest(px, strategies.sma_crossover(px))
    for k in (100, 300, 500):
        px2 = px.copy()
        rng = np.random.default_rng(k)
        px2.iloc[k:] = rng.uniform(1, 1000, len(px) - k) * px.iloc[k - 1]
        out = run_backtest(px2, strategies.sma_crossover(px2))
        assert (base.iloc[:k] == out.iloc[:k]).all(), f"look-ahead at k={k}"