# CLAUDE.md — how we write code here

Repo: trendlab (honest backtest/research pipeline; planned: a daily Alpaca
paper-trading bot). Governing docs: CONSTITUTION.md · PRD.md · PLAN.md ·
TASKS.md · CHECKLIST.md.

## The rule that matters

Every line must be explainable by the owner at a whiteboard, at random.
If we can't explain it, we don't ship it. Code is simple but efficient —
a smart high-schooler wrote it, on purpose.

## Style

- Simple over clever. A plain loop beats a one-liner that needs a glossary.
  No libraries we don't need.
- Names that mean something here: `next_open_price`, not `df2`. Constants
  get a comment saying why that value.
- Comments say why, not what. One line of "because" per non-obvious move.
- Docstrings in our own words, short. No boilerplate.
- Handle the edges we actually hit (missing data, market closed, duplicate
  orders) with custom error messages that name the problem.
- Minimal imports; delete what we don't use.
- Don't premature-optimize: daily data is small; optimize only where it shows.

## What the work must solve

The bot addresses a real market issue — a trend/momentum inefficiency or
volatility control — and the README says which one, in plain words.

## Honesty (non-negotiable)

- We disclose AI assistance when pitching or listing, and claim only what
  we can explain ourselves.
- We do not disguise AI-written work as human (no detector-evasion tricks:
  deliberate formatting mess, leftover debug code, sub-optimal-on-purpose).
  Simple, personal, explainable code is the standard — not disguise.

## Planned bot (captured 2026-12-23, not built; plan-first per governance)

Alpaca paper only · run daily 8pm ET · market order for next open
(time_in_force="day", extended hours off) · SMA crossover on SPY, stocks
only · keys in uncommitted .env · dry-run + position limits +
duplicate-order protection + logging + tests · backtest assumes next-open
fills · computer on at run time · build/test/run now; outreach + public
launch held until after the Jan 16 BPA regional.