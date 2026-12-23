"""D-10: metrics on series with hand-computed values."""

import numpy as np
import pandas as pd
import pytest

from trendlab import config
from trendlab.metrics import summarize


def test_constant_positive_returns():
    r = pd.Series([0.01, 0.01])
    m = summarize(r)
    # (1+r).prod() = 1.01 * 1.01, annualized over 2 days -> 1.01 ** 252
    assert m["Ann. return"] == pytest.approx(1.01 ** 252 - 1)
    assert np.isnan(m["Sharpe"])          # zero volatility -> no Sharpe
    assert m["Max drawdown"] == 0.0       # never fell from a peak


def test_known_alternating_series():
    r = pd.Series([0.01, -0.01, 0.01, -0.01])
    m = summarize(r)

    # hand-computed: prod = 1.01*0.99*1.01*0.99 = 0.99980001, 4 days
    expected_ann = 0.99980001 ** (252 / 4) - 1
    # hand-computed drawdown: eq = [1.01, 0.9999, 1.009899, 0.99980001],
    # peak stays 1.01; worst trough = (0.99980001 - 1.01) / 1.01
    expected_mdd = (0.99980001 - 1.01) / 1.01
    # hand-computed Sharpe: mean 0, std(ddof=1) = sqrt(4e-4/3)
    std = np.sqrt(4e-4 / 3)
    rf_daily = config.RF_ANNUAL / config.TRADING_DAYS
    expected_sharpe = (0.0 - rf_daily) / std * np.sqrt(252)

    assert m["Ann. return"] == pytest.approx(expected_ann)
    assert m["Max drawdown"] == pytest.approx(expected_mdd)
    assert m["Sharpe"] == pytest.approx(expected_sharpe)