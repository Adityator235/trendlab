"""Engine contract: shift, flip charging, and determinism (hand-computed)."""

import pandas as pd
import pytest

from trendlab.engine import run_backtest


def test_hand_computed_vector():
    px = pd.Series([100, 101, 102, 103, 104])
    sig = pd.Series([0, 0, 1, 1, 0])
    # pos = [0,0,0,1,1]; r = [0,.01,.00990099,.00980392,.00970874];
    # trades = [0,0,0,1,0]; cost 0.001 charged on day 3 only
    out = run_backtest(px, sig, 0.001)
    expected = [0.0, 0.0, 0.0, 103 / 102 - 1 - 0.001, 104 / 103 - 1]
    assert list(out) == pytest.approx(expected)


def test_determinism():
    px = pd.Series([100, 101, 102, 103, 104])
    sig = pd.Series([0, 0, 1, 1, 0])
    assert list(run_backtest(px, sig)) == list(run_backtest(px, sig))