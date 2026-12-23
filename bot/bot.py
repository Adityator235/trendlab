"""The daily runner: read the signal, apply guard rails, place (or log) one order."""

from . import log as botlog
from .rules import target_position

SYMBOL = "SPY"
QTY = 1


def decide(px, broker, safety_obj, date, dry_run=True, log_path="bot/bot.log"):
    pos = target_position(px)
    current = broker.position(SYMBOL)
    if pos == current:
        botlog.log(log_path, f"{date}: signal {pos} == position {current}, no trade")
        return None

    action = "buy" if pos == 1 else "sell"
    held = {SYMBOL: current} if current else {}
    ok, reason = safety_obj.check(SYMBOL, action, date, held)
    if not ok:
        botlog.log(log_path, f"{date}: skipped {action} - {reason}")
        return None

    if dry_run:
        botlog.log(log_path, f"{date}: DRY-RUN would {action} {QTY} {SYMBOL}")
        return {"dry_run": True, "side": action}

    broker.submit(SYMBOL, QTY, action)
    botlog.log(log_path, f"{date}: submitted {action} {QTY} {SYMBOL}")
    return {"dry_run": False, "side": action}


def main():
    # Runnable entry: dry-run unless --submit is given. Paper-only always.
    import argparse
    import datetime as _dt
    import os

    from trendlab import data
    from . import env
    from .broker import FakeBroker, PaperBroker
    from .safety import Safety

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--submit", action="store_true",
                    help="send the order to the paper broker (default: dry-run)")
    args = ap.parse_args()

    env.load_env()
    date = _dt.date.today().isoformat()
    px = data.load(SYMBOL)

    if args.submit:
        key, secret = os.environ["ALPACA_KEY"], os.environ["ALPACA_SECRET"]
        broker = PaperBroker(key, secret)
    else:
        broker = FakeBroker()

    decide(px, broker, Safety(), date, dry_run=not args.submit,
           log_path="bot/bot.log")


if __name__ == "__main__":
    main()