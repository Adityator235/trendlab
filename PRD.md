# PRD — trendlab: an out-of-sample trend-following study

Version 0.1 · 2026-12-23 · Status: **draft, awaiting owner approval**
Governing documents: `CONSTITUTION.md` (rules), `PLAN.md` (method & architecture),
`TASKS.md` (work items), `CHECKLIST.md` (gates).

## 1. Background

A high-school student seeking research opportunities needs one compact, rigorous,
readable artifact that a professor can absorb in five minutes: a small Python
package with tests, an honest out-of-sample study, and a write-up. The existing
`spy_backtest.ipynb` (in the `Trading-Strat` zip) already has the right strategy /
engine split and real run outputs; this project turns it into a research-grade
repo and hardens its methodology.

## 2. Problem statement

Beginner backtests fail on look-ahead bias, ignored costs, and in-sample tuning.
A study that demonstrably avoids those failures — and says so in tests — is
itself the signal of maturity.

## 3. Research questions

- **Primary:** Do simple time-series-momentum / SMA rules improve risk-adjusted
  returns out-of-sample, after transaction costs, across liquid ETFs, versus
  buy-and-hold — and how sensitive is that answer to parameters, asset, and
  sub-period?
- **Secondary:** Is the out-of-sample Sharpe difference vs buy-and-hold
  statistically distinguishable from zero (block-bootstrap CI)?
- **Stretch:** How much of the apparent skill survives selection over the
  parameter grid (deflated Sharpe ratio)?

## 4. Goals

1. A tested, reproducible Python package (modules below) that regenerates every
   reported number with one command.
2. Expanding-window walk-forward evaluation plus the existing 70/30 baseline.
3. Multi-asset evaluation (SPY, QQQ, TLT, EFA, GLD) under two protocols
   (frozen params / per-asset tuning).
4. Risk-free-adjusted Sharpe; paired block-bootstrap CIs; sensitivity heatmap;
   sub-period breakdown including 2022.
5. README + 1–2-page write-up + email kit, all passing `CHECKLIST.md`.

## 5. Non-goals

- Live or paper **trading** automation (separate thread, separate repo).
- High-frequency or intraday data; alternative data; ML models.
- Beating the market. Honest null results are acceptable outcomes.
- Commercial use of any data (see Constitution Art. III).

## 6. Audience

Professors (quant finance / ML / statistics) reviewing the repo cold; the owner,
who must be able to explain every line in an interview.

## 7. Functional requirements

| ID | Requirement |
|----|-------------|
| FR-01 | Package `trendlab` with modules `data`, `strategies`, `engine`, `metrics`, `tune`, `bootstrap`, `plots`, `report`. |
| FR-02 | Strategy registry mapping name → (signal function, parameter grid, optional constraints). |
| FR-03 | Engine: one-day shift, per-flip transaction cost, daily strategy returns. |
| FR-04 | Metrics: annualized return, risk-free-adjusted Sharpe (configurable rf), max drawdown, volatility. |
| FR-05 | Expanding-window walk-forward with a minimum-train floor; per-fold and pooled out-of-sample results. |
| FR-06 | Multi-asset protocol A (params frozen from SPY train, primary) and protocol B (per-asset tuning, sensitivity). |
| FR-07 | Seeded moving-block bootstrap CIs on strategy Sharpe and on paired Sharpe difference vs buy-and-hold. |
| FR-08 | Parameter-sensitivity heatmap (fast × slow) and sub-period table (calendar years + named stress windows). |
| FR-09 | Tests: look-ahead perturbation, cost identity, metrics on a known series, engine determinism. |
| FR-10 | One-command runner (`python -m trendlab.report`) printing the summary table and writing figures. |
| FR-11 | Demo notebook regenerated from the package. |
| FR-12 | README with the three headline metrics, two charts, limitations, and citations. |
| FR-13 | 1–2-page write-up (markdown → PDF). |
| FR-14 | Email kit: five-sentence template + personalization notes (owner supplies the professor list). |
| FR-15 | Stretch: deflated Sharpe ratio accounting for the number of trials. |

## 8. Non-functional requirements

- Python ≥ 3.11; pinned `requirements.txt`; tests run offline on synthetic data.
- Full pipeline ≤ 5 minutes on a laptop; bootstrap seed fixed (default 42).
- Figures deterministic given the seed; raw Yahoo data never redistributed.

## 9. Success criteria

1. `pytest` green; one command regenerates every number in the README.
2. Look-ahead and cost tests fail if the invariant is broken (verified by
   intentionally breaking it once).
3. README passes the pre-email checklist in `CHECKLIST.md`.
4. Owner can explain every line of the package without notes.

## 10. Milestones

- **Phase 0** — security & hygiene (key rotation, clean repo init).
- **Phase 1** — core package + tests.
- **Phase 2** — rigor upgrades (walk-forward, multi-asset, bootstrap, heatmap).
- **Phase 3** — artifact (notebook, README, write-up).
- **Phase 4** — outreach kit (owner-dependent).

## 11. Risks & mitigations

| Risk | Mitigation |
|------|------------|
| Secrets leaked in the old GitHub snapshot | Constitution Art. IV; Phase 0 gate before any public step. |
| Overfitting to one sample | WF + multi-asset + bootstrap CI; limitations stated. |
| Constant rf misprices the cash leg in high-rate years (2022–23) | Configurable rf; notebook variant fetching ^IRX; limitation stated. |
| yfinance instability / terms | Cache with provenance; education-use-only notice; no redistribution. |
| Scope creep into the options bot | Constitution Art. V; separate repo later. |
| "Claude wrote it" ending the conversation | Owner must review and be able to explain every line (Art. II, success criterion 4). |

## 12. Open questions (owner decides)

1. Repo/package name: working name `trendlab` (alternatives: `tsm-study`, `trend-strategy-lab`).
2. rf source: constant 2%/yr default vs fetched ^IRX (affects tests vs realism).
3. Include a third strategy (e.g. breakout) purely to demo extensibility?
4. Professor shortlist and field targeting (quant / ML / stats) — needed for FR-14.

## 13. References (to re-verify before publishing; web search was unavailable on 2026-12-23)

- Moskowitz, Ooi & Pedersen (2012), *Time Series Momentum*, J. Financial Economics.
- Hurst, Ooi & Pedersen (2017), *A Century of Evidence on Trend-Following*.
- Politis & Romano (1994), *The Stationary Bootstrap*, JASA.
- Politis & White (2004), automatic block-length selection for block bootstrap.
- Bailey & López de Prado (2014), *The Deflated Sharpe Ratio* (selection-bias correction).
- Harvey, Liu & Zhu (2016), *…and the Cross-Section of Expected Returns* (multiple testing).