# PRD — daily paper-trading bot

Version 0.1 · 2026-12-23 · **draft**

## Question

Can a simple daily trend rule be traded **on paper**, with the *same fill
timing* the backtest assumes, so live and backtest are comparable?

## Goal

Run once per trading day at 8pm ET. Compute the SMA-crossover signal on SPY
daily closes. If the signal flips, queue a market order (`time_in_force="day"`,
extended hours **off**) that fills at the **next open**.

## Market problem solved

A trend/momentum inefficiency: hold when the trend is up, sit in cash when it
is down. Stated plainly in the README.

## Non-goals

Options, intraday data, multiple assets at start, live money, cloud scheduler
(optional later).

## Requirements

- Keys from an uncommitted `.env`.
- Dry-run mode (default) that logs intended orders without submitting.
- Position limits (start: 1 position, SPY only).
- Duplicate-order protection (one order per date+action).
- Logging of every decision.
- Tests for timing, limits, dedup, and dry-run.
- **Backtest fill timing = next open**, matching live (not next-close).

## Success

Dry-run produces the intended orders; a paper run matches backtest timing;
the owner can explain every line.