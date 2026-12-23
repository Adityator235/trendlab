"""B-007 timing test: entry is at the NEXT open, hand-computed."""

import pandas as pd
import pytest

from bot.backtest import run_open_fill


def test_open_fill_hand_computed():
    df = pd.DataFrame({"Open": [100, 101, 102, 103]},
                      index=pd.bdate_range("2024-01-01", periods=4))
    sig = pd.Series([0, 1, 1, 0], index=df.index)
    out = run_open_fill(df, sig, cost=0.001)
    # pos = [0,0,1,1]; held interval t2 earns 103/102-1; one flip charged at t2
    expected = [0.0, 0.0, 103 / 102 - 1 - 0.001, 0.0]
    assert list(out) == pytest.approx(expected)