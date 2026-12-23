"""D-09: costs reduce returns by exactly flips * cost, per day."""

import numpy as np
import pandas as pd

from trendlab import strategies
from trendlab.engine import run_backtest


def test_cost_charge_equals_flips_times_cost():
    rng = np.random.default_rng(1)
    idx = pd.bdate_range("2020-01-01", periods=400)
    px = pd.Series(np.exp(np.cumsum(rng.normal(0.0003, 0.01, 400))), index=idx)
    sig = strategies.sma_crossover(px)

    cost = 0.001
    r_cost = run_backtest(px, sig, cost)
    r_free = run_backtest(px, sig, 0.0)

    pos = sig.shift(1).fillna(0)
    flips = pos.diff().abs().fillna(0)
    assert np.allclose(r_free - r_cost, flips * cost)