# trendlab

An honest, out-of-sample study of simple trend-following rules on liquid ETFs,
built to answer one question with tests instead of vibes:

> Do SMA-crossover and momentum rules beat buy-and-hold **after transaction
> costs**, judged **only on years they were never tuned on**, across five
> liquid ETFs?

**Short answer: no — and this repo says so loudly.** The rules cut some
drawdowns in some regimes, but out-of-sample neither beat buy-and-hold on a
risk-adjusted basis, and after correcting for parameter selection the evidence
of skill is weak. Null results are findings (see `CONSTITUTION.md`, Art. I).

## Quickstart

```
pip install -r requirements.txt
python -m pytest tests -q            # 9 integrity tests, no network
python -m trendlab.report            # the full study on real data
python -m trendlab.report --offline  # same pipeline on synthetic data
```

## Headline results

SPY, out-of-sample 2023-09-06 → 2026-12-23 (train = first 70% of years),
risk-free-adjusted Sharpe (rf = 2%/yr), 5 bps per flip:

| | Ann. return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| SMA crossover (w/ costs) | 8.2% | 0.50 | −17.5% |
| Momentum (w/ costs) | 16.6% | 1.03 | −12.2% |
| Buy & hold | 17.6% | 0.97 | −18.8% |

## Multi-asset (protocol A: params frozen from SPY's train slice)

| | SMA Sharpe | SMA MDD | Mom Sharpe | Mom MDD | B&H Sharpe |
|---|---:|---:|---:|---:|---:|
| SPY | 0.50 | −17.5% | 1.03 | −12.2% | 0.97 |
| QQQ | 0.15 | −27.0% | 0.87 | −19.9% | 0.86 |
| TLT | −0.52 | −13.2% | −0.91 | −22.8% | −0.12 |
| EFA | 0.40 | −18.9% | 0.61 | −13.9% | 0.82 |
| GLD | 1.11 | −24.5% | 1.03 | −28.6% | 0.88 |

## Is it luck? (the part most backtests skip)

- **Paired moving-block bootstrap** (L=20, B=2000, seed 42): momentum's
  Sharpe-difference CI vs buy-and-hold is [−0.18, +0.30] on SPY and covers
  zero on **all five assets**. SMA's CI is significantly *below* zero on
  SPY/QQQ/EFA.
- **Deflated Sharpe** (Bailey & López de Prado): 0.02 (SMA, 11 trials) and
  0.19 (momentum, 4 trials) — after correcting for selection, the apparent
  skill is most likely an artifact of trying combos.
- **Expanding walk-forward** (6 folds, annual refit, 2019-12 → 2025-12/2026-01):
  pooled Sharpe 0.16 (SMA) and 0.55 (momentum) vs 0.68 for buy-and-hold on the
  same spans.
- **Cost sensitivity**: doubling costs to 10 bps moves nothing (the rules flip
  rarely). **Sensitivity heatmap**: the train winner is not the OOS winner.

## Figures

![Out-of-sample equity and drawdown](docs/figures/spy_equity_drawdown.png)

![Parameter sensitivity: train vs out-of-sample](docs/figures/sensitivity_heatmap.png)

## What we found

In this sample, simple trend rules **did not beat buy-and-hold out-of-sample**.
They reduced drawdown in some regimes (SMA halved the 2025-04 crash depth for
momentum) and were whipsawed in others (2022 bear: both lost to buy-and-hold).
The bootstrap and deflated-Sharpe corrections agree: the honest conclusion is
"no evidence of skill after costs and selection correction."

## Limitations

- One historical sample (2016→2026); a single regime set, no other eras.
- Small parameter grids; constraints applied (fast < slow).
- Constant 2% risk-free rate; misprices the cash leg in high-rate years.
- Close-to-close fills at the next close; no slippage, spreads, or taxes.
- Flat per-flip cost estimate (5 bps; 10 bps sensitivity shown).
- Data: `yfinance`, adjusted closes; Yahoo's terms limit it to personal
  research and education. No raw data is redistributed.

## Method references

- Moskowitz, Ooi & Pedersen (2012), *Time Series Momentum*.
- Hurst, Ooi & Pedersen (2017), *A Century of Evidence on Trend-Following*.
- Politis & Romano (1994), *The Stationary Bootstrap*; Politis & White (2004)
  (block length).
- Bailey & López de Prado (2014), *The Deflated Sharpe Ratio*.
- Harvey, Liu & Zhu (2016), *…and the Cross-Section of Expected Returns*.

## Repo map

`CONSTITUTION.md` (rules) · `PRD.md` (requirements) · `PLAN.md` (method &
decisions) · `TASKS.md` (work items) · `CHECKLIST.md` (gates) ·
`trendlab/` (package) · `tests/` (integrity tests) · `notebooks/demo.ipynb` ·
`docs/writeup.md` (+ PDF) · `docs/figures/`.

Regenerate everything with `python -m trendlab.report`; every number above is
produced by that one command.

## Related

The options wheel bot is a separate project:
[wheel-bot](https://github.com/Adityator235/wheel-bot).