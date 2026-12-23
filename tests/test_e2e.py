"""End-to-end: the whole pipeline on synthetic data, offline."""

import numpy as np
import pandas as pd

from bot.backtest import run_open_fill
from trendlab import report
from trendlab.strategies import sma_crossover


def test_baseline_e2e_synthetic():
    px = report.synthetic_px()
    table, split = report.baseline_table(px)
    assert "Buy & hold" in table.columns
    assert (table.loc["Max drawdown"] <= 0).all()
    assert split == int(len(px) * report.config.TRAIN_FRAC)


def test_open_fill_e2e_synthetic():
    idx = pd.bdate_range("2024-01-01", periods=300)
    close = pd.Series(np.linspace(100, 200, 300), index=idx)
    df = pd.DataFrame({"Open": close * 0.999, "Close": close})
    r = run_open_fill(df, sma_crossover(df["Close"]))
    assert r.notna().all()