"""Tuning: train-slice selection + expanding walk-forward folds (PLAN.md D-04).

Fairness rule: the tuning code only ever *receives* the training slice, so it
cannot see test rows even by accident (FR-09 guard).
"""

from . import config
from .engine import run_backtest
from .metrics import summarize


def tune_split(strategy, grid, px, split, cost=config.COST):
    """Best params by Sharpe on px[:split] only. Returns (best, scores)."""
    train = px.iloc[:split]
    scores = {}
    for params in grid:
        r = run_backtest(train, strategy(train, **params), cost)
        scores[tuple(sorted(params.items()))] = summarize(r)["Sharpe"]
    best = dict(max(scores, key=scores.get))
    return best, scores


def walk_forward(strategy, grid, px, min_train=config.MIN_TRAIN,
                 test_len=config.TEST_LEN, refit=config.TEST_LEN):
    """Expanding-window folds: (train_px, test_px) pairs.

    The first admissible fold needs warmup (longest window in the grid) plus
    `min_train` days of history; each fold trades the next `test_len` days and
    re-tunes every `refit` days. Tuning inside a fold sees px[:t] only.
    """
    warm = max(v for p in grid for v in p.values()) if grid else 0
    start = warm + min_train
    return [(px.iloc[:t], px.iloc[t:t + test_len])
            for t in range(start, len(px) - test_len, refit)]