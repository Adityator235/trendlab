# The paper-trading bot

A tiny, explainable bot that runs the researched SMA-crossover rule against a
real **paper** account. It solves a market problem in plain words:
**trend/momentum inefficiency** — hold when the trend is up, sit in cash when
it is down — and it never touches real money.

## How it works (one breath)

1. Once a trading day after the close, read the SMA-crossover signal on SPY.
2. Volatility control: if recent realized vol is too hot, sit in cash.
3. If the signal flips, queue a market order (day, extended hours off) that
   fills at the next open.
4. Guard rails: dry-run by default, position limit, duplicate-order stop, and
   a log line for every decision.

To run it on a schedule, see `SCHEDULING.md`.

## Run it

```
python -m bot.bot            # dry-run: logs what it would do
python -m bot.bot --submit   # send to the paper broker (needs .env keys)
```

## Backtest that matches live

`bot/backtest.py` assumes entry at the NEXT open (not the close that produced
the signal), so the backtest and the live bot agree on timing. On real data:
`from trendlab import data; df = data.load_frame("SPY")`.

## Limits

Paper only. One asset. Daily data. No slippage or taxes.
See `bot/CONSTITUTION.md`.