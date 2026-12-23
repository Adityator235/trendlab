"""One-command runner: the whole study from one command (T-015..T-024).

Usage:
    python -m trendlab.report              # real data, all protocols
    python -m trendlab.report --offline    # synthetic data, no network
"""

import argparse

import numpy as np
import pandas as pd

from . import config, data
from .bootstrap import sharpe_diff_ci
from .engine import run_backtest
from .metrics import deflated_sharpe, summarize
from .plots import equity_drawdown, sensitivity_heatmap
from .strategies import STRATEGIES, buy_and_hold
from .tune import tune_split, walk_forward

STRESS_WINDOWS = {
    "2022 bear": ("2022-01-01", "2022-12-31"),
    "2025-04 crash": ("2025-03-01", "2025-06-30"),
}


def synthetic_px(n=1500, seed=config.SEED):
    """Deterministic synthetic prices so the runner works offline."""
    rng = np.random.default_rng(seed)
    r = rng.normal(0.0003, 0.011, n)
    idx = pd.bdate_range("2016-01-04", periods=n)
    return pd.Series(np.exp(np.cumsum(np.log1p(r))), index=idx)


def oos_split(px):
    """Baseline 70/30 boundary (D-04)."""
    return int(len(px) * config.TRAIN_FRAC)


def baseline_table(px, cost=config.COST):
    """Tune on the first 70% of years, evaluate once on the last 30%."""
    split = oos_split(px)
    results = {}
    for name, (fn, grid) in STRATEGIES.items():
        best, _ = tune_split(fn, grid, px, split)
        print(f"  {name}: best train params = {best}")
        sig = fn(px, **best)
        results[f"{name} (w/ costs)"] = summarize(
            run_backtest(px, sig, cost).iloc[split:])
    results["Buy & hold"] = summarize(
        run_backtest(px, buy_and_hold(px), 0).iloc[split:])
    return pd.DataFrame(results).round(3), split


def protocol_a(prices, cost=config.COST):
    """Tune once on SPY's train slice; freeze; apply to every asset (D-05)."""
    spy = prices[config.PRIMARY_TICKER]
    split = oos_split(spy)
    frozen = {name: tune_split(fn, grid, spy, split)[0]
              for name, (fn, grid) in STRATEGIES.items()}
    print(f"  frozen params (tuned on {config.PRIMARY_TICKER} train): {frozen}")
    rows = {}
    for t, px in prices.items():
        sp = oos_split(px)
        row = {}
        for name, (fn, _) in STRATEGIES.items():
            m = summarize(run_backtest(px, fn(px, **frozen[name]), cost).iloc[sp:])
            row[f"{name} Sharpe"] = m["Sharpe"]
            row[f"{name} MDD"] = m["Max drawdown"]
        m = summarize(run_backtest(px, buy_and_hold(px), 0).iloc[sp:])
        row["B&H Sharpe"] = m["Sharpe"]
        row["B&H MDD"] = m["Max drawdown"]
        rows[t] = row
    return pd.DataFrame(rows).T.round(3), frozen


def protocol_b(prices, cost=config.COST):
    """Sensitivity: tune on each asset's own train slice (D-05)."""
    rows = {}
    for t, px in prices.items():
        sp = oos_split(px)
        row = {}
        for name, (fn, grid) in STRATEGIES.items():
            best, _ = tune_split(fn, grid, px, sp)
            m = summarize(run_backtest(px, fn(px, **best), cost).iloc[sp:])
            row[f"{name} Sharpe"] = m["Sharpe"]
            row[f"{name} MDD"] = m["Max drawdown"]
        m = summarize(run_backtest(px, buy_and_hold(px), 0).iloc[sp:])
        row["B&H Sharpe"] = m["Sharpe"]
        row["B&H MDD"] = m["Max drawdown"]
        rows[t] = row
    return pd.DataFrame(rows).T.round(3)


def cost_sensitivity(px, split):
    """Same frozen rule at 5 bps vs 10 bps per flip (D-02, T-023)."""
    rows = {}
    for name, (fn, grid) in STRATEGIES.items():
        best, _ = tune_split(fn, grid, px, split)
        for label, cost in (("5 bps", config.COST), ("10 bps", config.COST_HIGH)):
            m = summarize(run_backtest(px, fn(px, **best), cost).iloc[split:])
            rows[(name, label)] = {k: m[k] for k in
                                   ("Ann. return", "Sharpe", "Max drawdown")}
    return pd.DataFrame(rows).T.round(3)


def subperiod_table(px, split, cost=config.COST):
    """Sharpe by calendar year (train/test labeled) + named stress windows.

    Signals are computed on the FULL series (warmup context preserved) and the
    RETURNS are sliced per window. NaN Sharpe means the rule sat in cash the
    whole window (zero volatility), which is a finding, not an error.
    """
    best = {name: tune_split(fn, grid, px, split)[0]
            for name, (fn, grid) in STRATEGIES.items()}
    rets = {name: run_backtest(px, fn(px, **best[name]), cost)
            for name, (fn, _) in STRATEGIES.items()}
    rets["Buy & hold"] = run_backtest(px, buy_and_hold(px), 0)
    windows = {str(y): (f"{y}-01-01", f"{y}-12-31")
               for y in sorted(px.index.year.unique())}
    windows.update(STRESS_WINDOWS)
    rows = {}
    for label, (a, b) in windows.items():
        if len(px.loc[a:b]) < 20:
            continue
        rows[label] = {name: summarize(r.loc[a:b])["Sharpe"]
                       for name, r in rets.items()}
    return pd.DataFrame(rows).T.round(2)


def bootstrap_table(prices, frozen, cost=config.COST):
    """Paired Sharpe-difference CIs vs buy & hold on each asset's OOS slice."""
    rows = {}
    for t, px in prices.items():
        sp = oos_split(px)
        bh = run_backtest(px, buy_and_hold(px), 0).iloc[sp:]
        for name, (fn, _) in STRATEGIES.items():
            r = run_backtest(px, fn(px, **frozen[name]), cost).iloc[sp:]
            lo, hi = sharpe_diff_ci(r, bh)
            rows[(t, name)] = {
                "Sharpe": summarize(r)["Sharpe"],
                "diff vs B&H": summarize(r)["Sharpe"] - summarize(bh)["Sharpe"],
                "CI lo": lo, "CI hi": hi,
            }
    df = pd.DataFrame(rows).T.round(3)   # round before adding the bool column
    df["covers 0"] = (df["CI lo"] < 0) & (df["CI hi"] > 0)
    return df


def walk_forward_table(px, cost=config.COST):
    """FR-05: re-tune annually on all history, trade the next year, forever.

    The signal is computed on the FULL series with each fold's frozen params
    (short slices would lose SMA warmup), then returns are sliced per fold and
    pooled. Only fold-test years count.
    """
    rows = {}
    for name, (fn, grid) in STRATEGIES.items():
        chunks = []
        for train, test in walk_forward(fn, grid, px):
            best, _ = tune_split(fn, grid, train, len(train))
            sig = fn(px, **best)
            chunks.append(run_backtest(px, sig, cost)
                          .loc[test.index[0]:test.index[-1]])
        r_wf = pd.concat(chunks)
        m = summarize(r_wf)
        bh = summarize(run_backtest(px, buy_and_hold(px), 0)
                       .loc[r_wf.index[0]:r_wf.index[-1]])
        rows[name] = {"folds": len(chunks),
                      "span": f"{r_wf.index[0].date()} -> {r_wf.index[-1].date()}",
                      "Ann.": m["Ann. return"], "Sharpe": m["Sharpe"],
                      "MDD": m["Max drawdown"], "B&H Sharpe": bh["Sharpe"]}
    return pd.DataFrame(rows).T.round(3)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--offline", action="store_true",
                    help="synthetic data instead of yfinance")
    args = ap.parse_args()

    if args.offline:
        prices = {t: synthetic_px(seed=config.SEED + i)
                  for i, t in enumerate(config.TICKERS)}
    else:
        prices = {t: data.load(t) for t in config.TICKERS}

    spy = prices[config.PRIMARY_TICKER]

    print("\n== 1. Baseline 70/30 on SPY ==")
    table, split = baseline_table(spy)
    print(f"Train: {spy.index[0].date()} -> {spy.index[split - 1].date()}")
    print(f"Test:  {spy.index[split].date()} -> {spy.index[-1].date()}\n")
    print(table)

    print("\n== 2. Protocol A: params frozen from SPY train ==")
    pa, frozen = protocol_a(prices)
    print(pa)

    print("\n== 3. Protocol B: per-asset tuning (sensitivity) ==")
    print(protocol_b(prices))

    print("\n== 4. Cost sensitivity (SPY) ==")
    print(cost_sensitivity(spy, split))

    print("\n== 5. Paired bootstrap CIs vs buy & hold (OOS) ==")
    print(bootstrap_table(prices, frozen))

    print("\n== 6. Sub-period Sharpes (SPY) ==")
    print(subperiod_table(spy, split))

    print("\n== 7. Deflated Sharpe (SPY, selection-bias correction) ==")
    for name, (fn, grid) in STRATEGIES.items():
        best, scores = tune_split(fn, grid, spy, split)
        trials = list(scores.values())
        r_oos = run_backtest(spy, fn(spy, **best), config.COST).iloc[split:]
        print(f"  {name}: N trials = {len(trials)}, "
              f"DSR = {deflated_sharpe(r_oos, trials):.3f}")

    print("\n== 8. Expanding walk-forward (SPY, FR-05) ==")
    print(walk_forward_table(spy))

    print("\n== 9. Figures ==")
    curves = {}
    for name, (fn, _) in STRATEGIES.items():
        sig = fn(spy, **frozen[name])
        curves[name] = (run_backtest(spy, sig, config.COST).iloc[split:],
                        run_backtest(spy, sig, 0).iloc[split:])
    bh = run_backtest(spy, buy_and_hold(spy), 0).iloc[split:]
    print("  saved", equity_drawdown(curves, bh))
    print("  saved", sensitivity_heatmap(spy, STRATEGIES["SMA crossover"][0],
                                         STRATEGIES["SMA crossover"][1], split))


if __name__ == "__main__":
    main()