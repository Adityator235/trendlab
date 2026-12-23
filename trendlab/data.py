"""Price data with local cache + provenance sidecar (Constitution Art. III).

yfinance is used for personal research/education only; raw data is never
redistributed. Cached CSV + JSON sidecar records ticker, range, and download
date so every figure can name its data.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf

from . import config

CACHE_DIR = Path(__file__).resolve().parents[1] / "data" / "cache"


def load(ticker, start=config.START, end=None, force=False):
    """Adjusted closes for `ticker` as a pd.Series, cached with provenance."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    stem = f"{ticker}_{start}_{end or 'open'}"
    csv_path = CACHE_DIR / f"{stem}.csv"
    meta_path = CACHE_DIR / f"{stem}.json"

    if not force and csv_path.exists() and meta_path.exists():
        px = pd.read_csv(csv_path, index_col=0, parse_dates=True).iloc[:, 0]
        px.name = "Close"
        return px

    raw = yf.download(ticker, start=start, end=end, auto_adjust=True,
                      progress=False)["Close"]
    px = raw.squeeze().dropna()
    px.name = "Close"
    if px.empty:
        # Better a loud error here than a silent empty backtest downstream.
        raise ValueError(f"yfinance returned no rows for {ticker}")

    px.to_frame().to_csv(csv_path)
    meta = {
        "ticker": ticker,
        "start": start,
        "end": end,
        "downloaded_at": datetime.now(timezone.utc).isoformat(),
        "rows": int(len(px)),
        "source": "yfinance",
        "adjusted": True,
    }
    meta_path.write_text(json.dumps(meta, indent=2))
    return px


def load_frame(ticker, start=config.START, end=None):
    """Open+Close frame for the open-fill bot backtest. No cache: keep simple."""
    raw = yf.download(ticker, start=start, end=end, auto_adjust=True,
                      progress=False)
    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = raw.columns.get_level_values(0)
    return raw[["Open", "Close"]].dropna(how="all")