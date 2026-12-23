"""The index cards: pure functions px -> 0/1 signal (PLAN.md §2, FR-02).

A strategy knows nothing about execution; the engine owns shifting and costs.
"""

import itertools

import pandas as pd


def sma_crossover(px, fast=50, slow=200):
    """1 when the fast average is above the slow average, else 0."""
    return (px.rolling(fast).mean() > px.rolling(slow).mean()).astype(int)


def momentum(px, lookback=126):
    """1 when price is higher than `lookback` trading days ago, else 0."""
    return (px.pct_change(lookback) > 0).astype(int)


def buy_and_hold(px):
    """Always 1: the benchmark every honest study must beat on its own terms."""
    return pd.Series(1, index=px.index)


def param_grid(**kwargs):
    """Cartesian product of parameter lists -> list of param dicts."""
    keys = list(kwargs)
    return [dict(zip(keys, v))
            for v in itertools.product(*[kwargs[k] for k in keys])]


def sma_valid(p):
    """Constraint: a 'fast' window must be shorter than the 'slow' one."""
    return p["fast"] < p["slow"]


# Registry: name -> (signal function, parameter grid). Constraints applied here.
STRATEGIES = {
    "SMA crossover": (sma_crossover, [
        p for p in param_grid(fast=[20, 50, 100], slow=[100, 150, 200, 250])
        if sma_valid(p)
    ]),
    "Momentum": (momentum, param_grid(lookback=[63, 126, 189, 252])),
}