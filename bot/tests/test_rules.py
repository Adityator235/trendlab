"""The two filters: calm uptrend holds; hot vol goes to cash."""

import numpy as np
import pandas as pd

from bot.rules import target_position


def _calm():
    idx = pd.bdate_range("2024-01-01", periods=300)
    return pd.Series(np.linspace(100, 200, 300), index=idx)


def test_calm_uptrend_holds():
    assert target_position(_calm()) == 1


def test_hot_vol_goes_to_cash():
    px = _calm()
    px.iloc[-5:] = px.iloc[-6] * 2  # huge jump -> recent vol is too hot
    assert target_position(px) == 0