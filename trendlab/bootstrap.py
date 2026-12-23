"""Paired moving-block bootstrap (D-06, FR-07): the luck test.

Resample the past in contiguous blocks of `L` days so within-block dependence
survives the shuffle, and draw the SAME block starts for both series so the
Sharpe-difference CI is paired. Seed is fixed (config.SEED).

Method: moving-block bootstrap (Politis & Romano lineage); block length
L=20 ~ one trading month; Politis & White (2004) automatic block length is
the documented upgrade path.
"""

import numpy as np

from . import config

_TRADING_DAYS = config.TRADING_DAYS


def _block_starts(n, L, B, rng):
    """(B, n) matrix of original indices, contiguous blocks wrapped to fit.

    One RNG draw for every block start (so the seed stays reproducible), then
    a plain loop stitches the blocks into rows instead of a dense reshape.
    """
    tiles = int(np.ceil(n / L))
    starts = rng.integers(0, n - L + 1, size=(B, tiles))
    rows = np.empty((B, n), dtype=int)
    for b in range(B):
        row = []
        for s in starts[b]:
            row.extend((int(s) + k) % n for k in range(L))
        rows[b] = row[:n]
    return rows


def _sharpe_rows(samp, rf_daily):
    mean = samp.mean(axis=1)
    std = samp.std(axis=1, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(std > 0, (mean - rf_daily) / std * np.sqrt(_TRADING_DAYS), np.nan)


def sharpe_ci(r, rf_annual=config.RF_ANNUAL, B=config.BOOT_B,
              L=config.BLOCK_LEN, seed=config.SEED):
    """(2.5%, 97.5%) bootstrap CI for the Sharpe of one return series."""
    r = np.asarray(r, dtype=float)
    rng = np.random.default_rng(seed)
    idx = _block_starts(len(r), L, B, rng)
    sharpe = _sharpe_rows(r[idx], rf_annual / _TRADING_DAYS)
    lo, hi = np.nanpercentile(sharpe, [2.5, 97.5])
    return float(lo), float(hi)


def sharpe_diff_ci(r_a, r_b, rf_annual=config.RF_ANNUAL, B=config.BOOT_B,
                   L=config.BLOCK_LEN, seed=config.SEED):
    """Paired CI for Sharpe(a) - Sharpe(b): same blocks for both series."""
    r_a = np.asarray(r_a, dtype=float)
    r_b = np.asarray(r_b, dtype=float)
    rng = np.random.default_rng(seed)
    idx = _block_starts(len(r_a), L, B, rng)
    rf_daily = rf_annual / _TRADING_DAYS
    diff = _sharpe_rows(r_a[idx], rf_daily) - _sharpe_rows(r_b[idx], rf_daily)
    lo, hi = np.nanpercentile(diff, [2.5, 97.5])
    return float(lo), float(hi)