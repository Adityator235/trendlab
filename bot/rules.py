"""Turn a price history into the bot's 0/1 target (1 = hold, 0 = cash)."""

from trendlab.strategies import sma_crossover

FAST = 50
SLOW = 200


def target_position(px, fast=FAST, slow=SLOW):
    # The decision is made on the most recent close, so we read the last
    # signal on that close. Reuses the researched strategy, not a copy.
    return int(sma_crossover(px, fast, slow).iloc[-1])