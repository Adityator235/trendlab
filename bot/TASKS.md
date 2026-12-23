# Bot tasks

Version 0.1 · 2026-12-23 · `[ ]` open · `[x]` done

- [x] **B-001** `.env` loading + `.gitignore` entry; keys never committed.
- [x] **B-002** `broker.py` paper client (hard-coded `paper=True`).
- [x] **B-003** `rules.py`: SMA-crossover signal -> target position (reuse
  `trendlab.strategies`).
- [x] **B-004** `safety.py`: dry-run, position limit, duplicate-order protection.
- [x] **B-005** `bot.py` daily runner + decision logging (dry-run verified).
- [ ] **B-006** Open-fill backtest mode so backtest matches live timing.
- [~] **B-007** Tests: timing, limits, dedup, dry-run (limits/dedup/dry-run
  done; timing test still open).
- [ ] **B-008** README section: market problem + timing, in plain words.