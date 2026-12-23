"""Figures (PLAN.md §2): equity/drawdown curves and the sensitivity heatmap."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless: figures are saved, never popped up
import matplotlib.pyplot as plt
import numpy as np

from .engine import run_backtest
from .metrics import summarize

FIG_DIR = Path(__file__).resolve().parents[1] / "docs" / "figures"


def equity_drawdown(curves, bh, path=None):
    """curves: {name: (r_with_costs, r_no_costs)}; bh: buy & hold returns."""
    fig, ax = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    for i, (name, (r_cost, r_free)) in enumerate(curves.items()):
        ax[0].plot((1 + r_cost).cumprod(), color=colors[i],
                   label=f"{name} (w/ costs)")
        ax[0].plot((1 + r_free).cumprod(), color=colors[i], ls="--",
                   alpha=0.6, label=f"{name} (no costs)")
        eq = (1 + r_cost).cumprod()
        ax[1].plot(eq / eq.cummax() - 1, color=colors[i], label=name)
    ax[0].plot((1 + bh).cumprod(), color="black", label="Buy & hold")
    eq = (1 + bh).cumprod()
    ax[1].plot(eq / eq.cummax() - 1, color="black", label="Buy & hold")
    ax[0].set_title("Out-of-sample equity curve (growth of $1)")
    ax[0].legend()
    ax[1].set_title("Drawdown")
    ax[1].legend()
    fig.tight_layout()
    path = path or FIG_DIR / "spy_equity_drawdown.png"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def sensitivity_heatmap(px, fn, grid, split, path=None):
    """Train-Slice vs OOS-Slice Sharpe over the two-parameter grid (D-11).

    A flat plateau means the rule is robust; a lone spike means it is fragile.
    """
    keys = sorted(grid[0])  # e.g. ["fast", "slow"]
    xs = sorted({p[keys[0]] for p in grid})
    ys = sorted({p[keys[1]] for p in grid})
    by = {tuple(p[k] for k in keys): p for p in grid}

    def matrix(which):
        m = np.full((len(ys), len(xs)), np.nan)
        for i, y in enumerate(ys):
            for j, x in enumerate(xs):
                p = by.get((x, y))
                if p is None:
                    continue
                sig = fn(px, **p)
                r = run_backtest(px, sig)
                sl = r.iloc[:split] if which == "train" else r.iloc[split:]
                m[i, j] = summarize(sl)["Sharpe"]
        return m

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    for a, which in zip(ax, ("train", "out-of-sample")):
        im = a.imshow(matrix(which), aspect="auto", cmap="RdYlGn")
        a.set_xticks(range(len(xs)), xs)
        a.set_yticks(range(len(ys)), ys)
        a.set_xlabel(keys[0])
        a.set_ylabel(keys[1])
        a.set_title(f"Sharpe — {which}")
        fig.colorbar(im, ax=a)
    fig.suptitle("Parameter sensitivity: train vs untouched out-of-sample")
    fig.tight_layout()
    path = path or FIG_DIR / "sensitivity_heatmap.png"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path