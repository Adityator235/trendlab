"""Tiny .env reader so keys stay in an uncommitted file, not in code."""

import os


def load_env(path=".env"):
    # KEY=VALUE lines only; no dependencies, no surprises.
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip())