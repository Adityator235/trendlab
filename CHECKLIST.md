# CHECKLIST — gates for trendlab

Run these in order. Any unchecked box blocks the stage named in its header.

## A. Before writing code (Phase 0)

- [ ] Alpaca paper keys rotated; old GitHub snapshot private or history purged.
- [ ] New repo initialized; `.gitignore` covers secrets, caches, workspace clutter.
- [ ] No secret file (`config67.py`-style) anywhere in the working tree.
- [ ] Constitution, PRD, PLAN, TASKS, CHECKLIST committed and owner-approved.

## B. Before every commit

- [ ] `pytest` green.
- [ ] No new unpinned dependency without a changelog rationale.
- [ ] Any number that moved has a `PLAN.md` changelog entry.
- [ ] Strategy functions still pure 0/1 signal producers (no engine logic inside).

## C. Before publishing results (Phase 3)

- [x] Look-ahead test present and verified to fail when broken (2026-12-23).
- [x] Cost identity test present and verified to fail when broken.
- [x] Metrics verified against a hand-computed series.
- [x] Tuning code provably cannot index test rows (guard test, T-013 AC).
- [x] Bootstrap seed fixed; CI reported for Sharpe and Sharpe difference.
- [x] Walk-forward folds documented (min train, refit cadence, test length).
- [x] Multi-asset results reported under protocol A with protocol B as sensitivity.
- [x] Cost sensitivity (5 vs 10 bps) reported.
- [x] Sub-period table includes 2022 and the 2025-04 stress window.
- [x] Limitations stated in README as prominently as results (regime, grid size,
      constant rf, yfinance terms, no slippage/taxes).
- [x] Every statistical method cited by name.

## D. Before sending any email (Phase 4)

- [ ] Owner can explain every line of the package without notes.
- [ ] README renders on GitHub: metrics table, two charts, limitations.
- [ ] Email is five sentences: who you are; one specific thing from their recent
      work; what you built; the link; one concrete ask.
- [ ] No fabricated numbers anywhere in the email or repo.
- [ ] Sent to 15–25 well-matched professors, not three.

## E. Security standing gate (every phase)

- [ ] No keys, tokens, or account numbers in tracked files.
- [ ] Paper trading only; no live code path exists.