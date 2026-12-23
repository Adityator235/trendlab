# Do simple trend rules beat buy-and-hold out-of-sample? A small, honest study

**Question.** Do SMA-crossover and time-series-momentum rules improve
risk-adjusted returns after transaction costs, judged only on years they were
never tuned on, across five liquid ETFs (SPY, QQQ, TLT, EFA, GLD)?

**Method.** Daily adjusted closes from yfinance (2016→2026). A strategy is a
0/1 signal; the engine shifts it one day (no look-ahead), charges 5 bps per
flip, and compounds. Parameters are tuned on the first 70% of years only; the
last 30% (2023-09→2026-12) is evaluated once. Sharpe is risk-free-adjusted
(rf = 2%/yr). Luck is measured two ways: a paired moving-block bootstrap
(L=20, B=2000, seed 42) on the Sharpe difference vs buy-and-hold, and a
deflated Sharpe ratio that corrects for the 11/4 parameter combos tried.
Cross-checks: expanding walk-forward with annual refit, protocol A (params
frozen from SPY) vs protocol B (per-asset tuning), 10 bps cost sensitivity,
a train-vs-OOS sensitivity heatmap, and calendar-year + stress-window
breakdowns. All numbers regenerate with one command; nine tests guard the
invariants (look-ahead, costs, metrics, bootstrap coverage).

**Results.** Out-of-sample on SPY: SMA 8.2% ann. / 0.50 Sharpe / −17.5% MDD;
momentum 16.6% / 1.03 / −12.2%; buy-and-hold 17.6% / 0.97 / −18.8%. Momentum's
bootstrap CI on the difference vs buy-and-hold is [−0.18, +0.30] and covers
zero on all five assets; SMA's CI is significantly below zero on SPY/QQQ/EFA.
Deflated Sharpes are 0.02 (SMA) and 0.19 (momentum). Walk-forward (6 folds):
pooled Sharpe 0.16 / 0.55 vs 0.68 buy-and-hold. Regimes decide: 2022 bear
whipsawed both rules (−1.67 / −1.48 vs −0.79); the 2025-04 crash hurt SMA
(−2.95) and left momentum (+0.30). The heatmap shows the train winner is not
the OOS winner.

![Equity and drawdown](figures/spy_equity_drawdown.png)

**Conclusion.** In this sample the rules did not beat buy-and-hold on a
risk-adjusted, after-cost, after-selection basis. They traded return for
smaller drawdowns in trending regimes and lost in choppy ones. The honest
reading: no evidence of skill here, and the corrections say the apparent skill
is selection bias.

![Sensitivity](figures/sensitivity_heatmap.png)

**Limitations.** One historical sample; small grids; constant rf misprices the
cash leg in high-rate years; close-to-close fills with no slippage or taxes;
yfinance data is for personal research and education only.

**References.** Moskowitz–Ooi–Pedersen 2012; Hurst–Ooi–Pedersen 2017; Politis
& Romano 1994; Politis & White 2004; Bailey & López de Prado 2014; Harvey–Liu
& Zhu 2016.