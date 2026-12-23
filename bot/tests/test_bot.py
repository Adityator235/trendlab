"""The runner never submits during a dry-run, and logs every decision."""

import numpy as np
import pandas as pd

from bot import bot
from bot.broker import FakeBroker
from bot.safety import Safety


def _px():
    # A steadily rising series keeps the signal at 1 so the trade path runs.
    idx = pd.bdate_range("2024-01-01", periods=300)
    return pd.Series(np.linspace(100, 200, 300), index=idx)


def test_dry_run_submits_nothing(tmp_path):
    broker, safety = FakeBroker(), Safety()
    out = bot.decide(_px(), broker, safety, "2026-12-23",
                     dry_run=True, log_path=str(tmp_path / "b.log"))
    assert broker.orders == []
    assert out is not None and out["dry_run"]


def test_real_run_submits_one_order(tmp_path):
    broker, safety = FakeBroker(), Safety()
    bot.decide(_px(), broker, safety, "2026-12-23",
               dry_run=False, log_path=str(tmp_path / "b.log"))
    assert broker.orders == [("SPY", 1, "buy")]