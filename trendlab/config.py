"""Central constants. Every magic number in this repo lives here (PLAN.md §2)."""

START = "2016-01-01"          # earliest price data
TICKERS = ["SPY", "QQQ", "TLT", "EFA", "GLD"]   # multi-asset set (FR-06)
PRIMARY_TICKER = "SPY"        # protocol A tunes params here only

COST = 0.0005                 # 5 bps per position flip (D-02)
COST_HIGH = 0.0010            # sensitivity re-run (T-023)

RF_ANNUAL = 0.02              # constant risk-free rate; see D-03 limitation
TRAIN_FRAC = 0.7              # baseline 70/30 protocol (D-04)
SEED = 42                     # bootstrap seed (D-06)
BLOCK_LEN = 20                # moving-block length, ~1 trading month (D-06)
BOOT_B = 2000                 # bootstrap resamples (D-06)

MIN_TRAIN = 752               # expanding walk-forward min train, ~3y (D-04)
TEST_LEN = 252                # walk-forward test chunk, ~1y (D-04)
TRADING_DAYS = 252