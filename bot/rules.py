"""Turn a price history into the bot's 0/1 target (1 = hold, 0 = cash).

Two filters, each explainable on its own:
  * trend: hold when the fast SMA is above the slow SMA.
  * volatility control: sit in cash when recent realized vol is too hot.
"""

from trendlab.strategies import sma_crossover

FAST = 50
SLOW = 200
VOL_WINDOW = 21
MAX_DAILY_VOL = 0.03


def realized_vol(px, window=VOL_WINDOW):
    # std of daily returns over the last `window` days
    return float(px.pct_change().tail(window).std())


def vol_ok(px, window=VOL_WINDOW, max_daily_vol=MAX_DAILY_VOL):
    # Volatility control: too hot -> cash.
    return realized_vol(px, window) <= max_daily_vol


def target_position(px, fast=FAST, slow=SLOW,
                    vol_window=VOL_WINDOW, max_daily_vol=MAX_DAILY_VOL,
                    vol_control=True):
    trend = int(sma_crossover(px, fast, slow).iloc[-1])
    if vol_control and not vol_ok(px, vol_window, max_daily_vol):
        return 0
    return trend