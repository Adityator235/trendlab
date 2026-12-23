"""T-013 AC: the tuning code can never index test rows (guard test)."""

import numpy as np
import pandas as pd

from trendlab import strategies
from trendlab.tune import tune_split


def test_tuning_never_sees_test_rows():
    seen = []

    def spy(px, **params):
        seen.append(len(px))
        return strategies.sma_crossover(px, **params)

    rng = np.random.default_rng(3)
    idx = pd.bdate_range("2020-01-01", periods=600)
    px = pd.Series(np.exp(np.cumsum(rng.normal(0.0003, 0.01, 600))), index=idx)

    split = 300
    tune_split(spy, [{"fast": 20, "slow": 100}], px, split)

    assert seen, "strategy was never called"
    assert all(n <= split for n in seen), f"tuner saw {max(seen)} rows > split"