"""One line per decision, so a human can audit what the bot did and why."""

import datetime


def log(path, msg):
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{stamp} {msg}\n")