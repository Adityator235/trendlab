# Scheduling the bot

The bot decides once a day, after the close. The computer must be on at run
time. Dry-run has no side effects; `--submit` places the paper order.

## Windows Task Scheduler

Run once a trading day (e.g. 8pm ET):

```
schtasks /Create /TN "trendlab-bot" /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 20:00 ^
  /TR "python -m bot.bot --submit"
```

## cron (Linux / Mac)

```
0 20 * * 1-5  cd /path/to/repo && python -m bot.bot --submit
```

Run `python -m bot.bot` (no flag) any time to see what it *would* do.