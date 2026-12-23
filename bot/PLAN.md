# Bot plan

Version 0.1 · 2026-12-23 · **draft**

## Layout (proposed)

```
bot/
  bot.py       # the daily runner: load signal -> decide -> order (or dry-run)
  broker.py    # thin Alpaca wrapper (paper hard-coded)
  rules.py     # signal -> target position (reuses trendlab strategies)
  safety.py    # dry-run, position limits, duplicate-order protection
  log.py       # decision logging
  tests/       # timing, limits, dedup, dry-run
```

## Timing (the part that must match)

Decide at 8pm ET on today's close; submit a market order with TIF=day and
extended hours off. Alpaca queues it for the next trading day's open. Because
the price can gap overnight, the **backtest must buy at the next open**, not at
the close that produced the signal. (The research engine used close-to-close
fills; the bot backtest adds an open-fill mode so the two agree.)

## Safety

Dry-run is the default. Position limit 1 (SPY). One order per (date, action).
Every decision is logged.

## Changelog

- v0.1 (2026-12-23) — initial plan captured from owner + friend notes.