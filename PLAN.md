# PLAN — architecture, methodology, phases

Version 0.1 · 2026-12-23 · Status: **draft, awaiting owner approval**
Rules live in `CONSTITUTION.md`; work items in `TASKS.md`; gates in `CHECKLIST.md`.

## 1. Repository layout

```
trendlab/                      (repo root = this directory after Phase 0)
  CONSTITUTION.md  PRD.md  PLAN.md  TASKS.md  CHECKLIST.md  README.md
  requirements.txt
  trendlab/
    __init__.py
    config.py        # tickers, cost, rf, seeds, grid constants
    data.py          # yfinance download + local cache with provenance
    strategies.py    # pure 0/1 signal functions + STRATEGIES registry
    engine.py        # shift / costs / daily returns
    metrics.py       # ann. return, rf-adjusted Sharpe, MDD, vol
    tune.py          # train-split tuning + expanding walk-forward folds
    bootstrap.py     # paired moving-block bootstrap CIs
    plots.py         # equity/drawdown, sensitivity heatmap, sub-period figs
    report.py        # one-command runner: tables + figures + artifacts
  notebooks/demo.ipynb
  tests/
    test_lookahead.py  test_costs.py  test_metrics.py  test_engine.py
  docs/
    writeup.md       # 1–2 page PDF source
    email-kit.md
  data/cache/        # gitignored
```

Workspace clutter (`zipfile/`, `extracted/`) is gitignored in Phase 0 and may be
moved out entirely.

## 2. Module contracts

- `data.load(ticker, start, end=None) -> pd.Series` — adjusted closes, cached with
  a sidecar JSON (ticker, start, download date).
- `strategies.sma_crossover(px, fast, slow) -> pd.Series[int]` (0/1, aligned to
  `px`); likewise `momentum`, `buy_and_hold`. `STRATEGIES: dict[str, (fn, grid, constraint)]`.
- `engine.run_backtest(px, signal, cost) -> pd.Series[float]` — daily strategy
  returns; `pos = signal.shift(1).fillna(0)`; cost charged on `|Δpos|`.
- `metrics.summarize(r, rf=0.02/252) -> dict` — Ann. return, Sharpe, MDD, Vol.
- `tune.tune_split(strategy, grid, px, split)` and
  `tune.walk_forward(strategy, grid, px, min_train, test_len, refit)` → folds.
- `bootstrap.sharpe_ci(r, ...)` and `bootstrap.sharpe_diff_ci(r_a, r_b, ...)` —
  paired moving-block, `B=2000`, `L=20`, seeded.
- `report.main()` — prints summary table, saves `docs/figures/*.png`.

## 3. Methodology decisions

- **D-01 Execution timing.** Signal at close *t* → position held from close *t+1*
  (close-to-close accounting). Rejected alternative: trade at open *t+1* (needs a
  second price series and its own quality issues). Stated as a limitation.
- **D-02 Costs.** Flat 5 bps per position flip (matches existing notebook);
  sensitivity re-run at 10 bps. Rejected: volume/impact models (overkill at daily
  frequency on liquid ETFs).
- **D-03 Sharpe.** `(mean(r) − rf_daily) / std(r) · √252`, rf default 2%/yr
  constant, configurable. Rejected as default: fetched ^IRX (network dependency in
  tests); the notebook offers the ^IRX variant. Limitation: constant rf misprices
  the cash leg in 2022–23 when T-bills were ~4–5%.
- **D-04 Walk-forward.** Expanding window; first admissible fold requires
  `warmup(slow−1) + min_train(752)` days; refit annually; test chunk = next 252
  days; tune on all data before the fold, never inside it. The existing 70/30
  split is kept as the *baseline protocol* for continuity with the old notebook.
- **D-05 Multi-asset protocols.** A (primary): params tuned once on SPY's train
  slice, frozen for all five assets — tests generalization. B (sensitivity):
  per-asset tuning on each asset's own train slice. Both reported; A is the claim.
- **D-06 Bootstrap.** Moving-block (not stationary) for simpler, paired
  resampling: the same block start indices are drawn for strategy and buy-and-hold
  returns, so the difference CI preserves dependence. `L=20` (~one trading month);
  `B=2000`; seed 42. Politis & White (2004) automatic block length noted as the
  upgrade path.
- **D-07 Deflated Sharpe (stretch).** N trials = grid size × assets; formula per
  Bailey & López de Prado (2014); needs skew/kurtosis of the trial Sharpes.
  Optional; never blocks the main pipeline.
- **D-08 Look-ahead test.** Copy `px`; overwrite all prices after day *k* with
  random values; assert positions and returns before *k* are bit-identical; sweep
  several *k*.
- **D-09 Cost test.** `returns(cost) − returns(0) == −cost · |Δpos|` exactly,
  per day.
- **D-10 Metrics test.** Synthetic constant-return series with hand-computed
  Sharpe/MDD/ann-return.
- **D-11 Sensitivity.** Heatmap of train-Slice and OOS-Slice Sharpe over the
  fast × slow grid; flat plateaus are the honest story if present.
- **D-12 Sub-periods.** Calendar-year table + named windows: 2022 bear and the
  2025-04 drawdown visible in the existing `results.png`.

## 4. Phases & exit criteria

| Phase | Contents | Exit criterion |
|-------|----------|----------------|
| 0 | Key rotation; clean `git init`; .gitignore; clutter moved | No secret anywhere in repo; `git log` clean |
| 1 | Modules + tests + runner | pytest green; one-command table |
| 2 | WF, multi-asset, bootstrap, heatmap, cost sensitivity | All PRD FR-05…FR-08 implemented & tested |
| 3 | Notebook, README, write-up PDF | Pre-email checklist passes |
| 4 | Email kit (owner-dependent) | Template + shortlist delivered |

## 5. Decision log

| # | Date | Decision |
|---|------|----------|
| 1 | 2026-12-23 | Build on the existing notebook's strategy/engine split, not a rewrite. |
| 2 | 2026-12-23 | Paired moving-block bootstrap over stationary bootstrap. |
| 3 | 2026-12-23 | Protocol A (frozen params) is the primary multi-asset claim. |
| 4 | 2026-12-23 | Web research attempted 2026-12-23; search tool unavailable — references to be re-verified pre-publish. |
| 5 | 2026-12-23 | T-001 (key rotation) is an owner action and does not block local Phase 1 code; it remains the gate before any push/public step. |
| 6 | 2026-12-23 | Clutter handled by gitignore (not a move); delete `zipfile/` + `extracted/` before first push. |
| 7 | 2026-12-23 | rf-adjusted Sharpe is ON from Phase 1. Real-data numbers now differ from the old notebook: rf subtraction, test window extended to 2026-12-23, train/test boundary shifted (SMA train winner moved 20/100 → 50/150). |
| 8 | 2026-12-23 | `tests/test_bootstrap.py` added (not in original §1 test list): a CI is validated by coverage rate over 50 no-skill simulations, because a single draw proved unstable (one seed landed ~3σ from zero). |
| 9 | 2026-12-23 | Sub-period and walk-forward tables slice RETURNS from full-series signals; short slices lose SMA warmup. NaN Sharpe = rule in cash all window (a finding, not an error). |
| 10 | 2026-12-23 | Walk-forward pooled table added to the runner to satisfy FR-05 (6 folds/strategy, annual refit). |
| 11 | 2026-12-23 | `requirements-dev.txt` (nbconvert, ipykernel, fpdf2) for artifact regeneration; fpdf2 2.9 API (FPDF class, explicit XPos/YPos cursors); `test_tune_guard.py` added to make the T-013 tuning-isolation AC a test, not a comment. |

## 6. Changelog

- **v0.1 (2026-12-23)** — initial plan, constitution, PRD, tasks, checklist.
- **v0.2 (2026-12-23)** — Phase 0 + Phase 1 complete: repo initialized with
  secrets-free `.gitignore`; package `trendlab` (config, data, engine, metrics,
  strategies, tune, report) + 6 tests green; look-ahead test verified against a
  cheating no-shift engine; real-data baseline run succeeded (SPY through
  2026-12-23). Numbers moved vs old notebook per decision log #7.
- **v0.3 (2026-12-23)** — Phase 2 complete: `bootstrap.py` (paired moving-block
  CIs), `plots.py` (equity/drawdown + sensitivity heatmap), protocols A/B,
  cost sensitivity, sub-period table, deflated Sharpe, pooled walk-forward
  table; 9 tests green; figures in `docs/figures/`. Headline honest findings:
  momentum's Sharpe-difference CI vs B&H covers 0 on all five assets; SMA is
  significantly WORSE on SPY/QQQ/EFA; DSR 0.02/0.19 says selection bias likely
  explains the apparent skill; heatmap shows train winner ≠ OOS winner.
- **v0.4 (2026-12-23)** — Phase 3 complete: executed `notebooks/demo.ipynb`
  (outputs embedded), README with headline tables/figures/limitations,
  `docs/writeup.md` + 2-page PDF, guard test added (10 tests green), pre-email
  gate (CHECKLIST C) checked end to end.