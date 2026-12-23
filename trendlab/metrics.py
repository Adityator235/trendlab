"""The report card (PLAN.md §2, D-03): annualized return, risk-free-adjusted
Sharpe, max drawdown, volatility.

Sharpe here measures reward *above* cash: (mean(r) - rf_daily) / std(r) * sqrt(252).
"""

import numpy as np
import pandas as pd

from . import config


def summarize(r, rf_annual=config.RF_ANNUAL):
    """Return the four headline metrics for a daily-return Series."""
    ann = (1 + r).prod() ** (config.TRADING_DAYS / len(r)) - 1
    std = r.std()
    rf_daily = rf_annual / config.TRADING_DAYS
    # Zero volatility means Sharpe is undefined; report nan, not a fake number.
    sharpe = ((r.mean() - rf_daily) / std * np.sqrt(config.TRADING_DAYS)
              if std > 0 else float("nan"))
    eq = (1 + r).cumprod()
    mdd = (eq / eq.cummax() - 1).min()
    vol = std * np.sqrt(config.TRADING_DAYS)
    return {
        "Ann. return": ann,
        "Sharpe": sharpe,
        "Max drawdown": mdd,
        "Vol": vol,
    }


def deflated_sharpe(r, sr_trials):
    """Stretch FR-15: probability the observed Sharpe is not just the luck of
    `sr_trials` attempts (Bailey & López de Prado 2014).

    `sr_trials` are the daily-unit Sharpes of every grid combination tried.
    A low value means the winner looks like a selection-bias artifact.
    """
    from statistics import NormalDist

    nd = NormalDist()
    T = len(r)
    std = r.std()
    sr = (r.mean() - config.RF_ANNUAL / config.TRADING_DAYS) / std \
        if std > 0 else float("nan")
    N = len(sr_trials)
    var_trials = np.var(sr_trials, ddof=1)
    gamma = 0.5772156649015329  # Euler-Mascheroni
    sr0 = np.sqrt(var_trials) * (
        (1 - gamma) * nd.inv_cdf(1 - 1 / N)
        + gamma * nd.inv_cdf(1 - 1 / (N * np.e))
    )
    g3 = r.skew()
    g4 = r.kurtosis() + 3  # pandas returns excess kurtosis; formula wants raw
    den = np.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr ** 2)
    if den <= 0 or np.isnan(sr):
        return float("nan")
    return float(nd.cdf((sr - sr0) * np.sqrt(max(T - 1, 0)) / den))