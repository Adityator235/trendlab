# TASKS — trendlab

Version 0.1 · 2026-12-23 · Status checkboxes: `[ ]` open · `[~]` in progress · `[x]` done
Estimates are hours of focused work. Dependencies block start until met.

## Phase 0 — security & hygiene (gate before anything public)

- [ ] **T-001** Rotate Alpaca paper keys in the dashboard; make the old
  `Trading-Strat` GitHub repo private or purge `config67.py` from its history.
  *Owner action required.* AC: old keys rejected; no secret in public history. Deps: —
- [x] **T-002** `git init` this directory as the new repo; `.gitignore` covering
  secrets, `data/cache/`, `zipfile/`, `extracted/`, `__pycache__`. AC: `git status`
  shows no secret and no workspace clutter. Deps: T-001 (parallelized per decision
  log #5 — local init is not a public step).
- [x] **T-003** Move `zipfile/` and `extracted/` outside the repo (or leave ignored
  and delete before first push). Chosen: leave ignored (decision log #6); delete
  before first push. AC: repo tree matches `PLAN.md` §1. Deps: T-002.

## Phase 1 — core package + tests

- [x] **T-010** `config.py` + `data.py` with cache + provenance sidecar.
  AC: two loads of SPY identical; cache written with metadata. Deps: T-002. ~1h
- [x] **T-011** `engine.py` (shift, per-flip cost, returns) + `metrics.py`
  (rf-adjusted Sharpe). AC: unit tests below pass. Deps: T-010. ~1h
- [x] **T-012** `strategies.py`: `sma_crossover`, `momentum`, `buy_and_hold` +
  registry with constraint filters. AC: signals are 0/1, aligned, warmup-NaN-free.
  Deps: T-011. ~1h
- [x] **T-013** `tune.py`: train-split tuning + index guard so tuning can never
  see test rows; expanding walk-forward fold generator. AC: guard test passes.
  Deps: T-011. ~2h
- [x] **T-014** Tests: `test_lookahead.py` (D-08), `test_costs.py` (D-09),
  `test_metrics.py` (D-10), `test_engine.py` (determinism). AC: pytest green;
  each test verified to fail when the invariant is broken (look-ahead verified
  against a no-shift cheating engine, 2026-12-23). Deps: T-011–T-013. ~2h
- [x] **T-015** `report.py` runner printing the summary table (baseline 70/30
  protocol first). AC: one command, offline-capable. Deps: T-014. ~1h

## Phase 2 — rigor upgrades

- [x] **T-020** Multi-asset protocols A & B (SPY, QQQ, TLT, EFA, GLD). ~2h Deps: T-015
- [x] **T-021** `bootstrap.py` paired moving-block CIs (L=20, B=2000, seed 42).
  AC: CI of a no-skill synthetic case covers 0 — tested as a 50-simulation
  coverage rate, since a single draw proved unstable (decision log #8). ~2h
  Deps: T-015
- [x] **T-022** Sensitivity heatmap + sub-period table (2022, 2025-04 windows).
  ~1.5h Deps: T-020
- [x] **T-023** Cost sensitivity re-run at 10 bps. ~0.5h Deps: T-020
- [x] **T-024** Stretch: deflated Sharpe ratio (D-07). ~2h Deps: T-021

## Phase 3 — artifact

- [x] **T-030** `notebooks/demo.ipynb` regenerated from the package (executed,
  outputs embedded, no errors). ~1h Deps: T-023
- [x] **T-031** README: headline metrics, two charts, limitations, citations. ~1h Deps: T-030
- [x] **T-032** `docs/writeup.md` → PDF (2 pages, figures embedded; fpdf2 2.9). ~2h Deps: T-031
- [x] **T-033** Run `CHECKLIST.md` pre-email gate end to end (section C checked;
  guard test `test_tune_guard.py` added to make the tuning-isolation AC real).
  ~0.5h Deps: T-032

## Phase 4 — outreach (owner-dependent)

- [ ] **T-040** Owner supplies professor shortlist + field (quant/ML/stats).
- [ ] **T-041** `docs/email-kit.md`: five-sentence template + personalization notes.
  Deps: T-040, T-033.

## Standing rule

Any task that changes a reported number adds a dated line to the `PLAN.md`
changelog (Constitution Art. II.5).