# Constitution — trendlab research repo

Version 1.0 · 2026-12-23 · Status: **draft, awaiting owner approval**
This document outranks convenience, speed, and flattering results. When any other
document conflicts with this one, this one wins. Amendments require a commit that
edits this file plus a dated entry in the `PLAN.md` changelog with rationale.

## Article I — Research integrity

1. **No look-ahead.** Any information used at time *t* must have been available by
   *t*. Signals are computed on data through *t* and executed at the next day's
   close (one-day shift). A test must prove this, not a comment.
2. **Train/test separation.** Parameters are tuned only on training slices. The
   out-of-sample slice is evaluated, not consulted, during development. If the test
   slice is ever touched for any reason, the event is logged in the `PLAN.md`
   changelog and the affected result is re-labeled in-sample.
3. **Report what is found.** Null and negative results are findings, not failures.
   No cherry-picking windows, no dropping losing strategies, no rounding up.
4. **Reproducibility.** Every number that appears in the README or write-up must be
   regenerable from committed code and the committed pipeline with one command and
   fixed seeds.
5. **Cite methods.** Every non-obvious statistical choice names its source in
   `PLAN.md` (see its References section).

## Article II — Engineering

1. **Strategy/engine split.** A strategy is a pure function of the price history
   returning a 0/1 signal Series. The engine owns shifting, costs, and returns.
   No strategy contains execution logic; the engine knows no strategy details.
2. **Tests are the contract.** Correctness-critical invariants (look-ahead, cost
   accounting, metric values, determinism) are covered by tests before a feature
   counts as done.
3. **Small named modules.** One responsibility per module. No mega-files.
4. **Pinned dependencies.** `requirements.txt` is pinned. Adding a dependency
   requires a rationale in the changelog.
5. **No silent numeric change.** Any change that alters a reported number requires
   a changelog entry and a full pipeline re-run.

## Article III — Data & licensing

1. `yfinance` data is used for **personal research and education only** (Yahoo's
   terms). No redistribution of raw Yahoo data, no commercial use.
2. Data is cached locally with provenance (ticker, start date, download date).
   Adjusted closes are the single source of returns; dividends/splits are never
   double-counted.
3. No paid data sources in this repo.

## Article IV — Security

1. **Secrets never enter the repo.** No `config67.py`-style files, ever. Keys come
   from environment variables or an untracked local config.
2. The Alpaca **paper** keys currently present in the `Trading-Strat` zip / GitHub
   snapshot are considered compromised: rotate them before any public activity,
   and purge them from repo history or take the repo private.
3. **Paper trading only.** This project contains no live-trading code path, ever.

## Article V — Scope

1. This repo is the research artifact. The options/spread bot (`WheelStrat`
   thread) is a separate project and must not leak into this repo.
2. New features require a PRD change and a PLAN amendment before implementation.

## Article VI — Communication

1. The README and write-up state limitations as prominently as results.
2. Claims scale to evidence: "out-of-sample across five ETFs in one historical
   sample" is not "beats the market".
3. Methods borrowed from the literature are credited by name.

## Amendments

Edit this file in a commit together with a dated `PLAN.md` changelog entry stating
what changed and why. The history of this file is part of the repo's public record.