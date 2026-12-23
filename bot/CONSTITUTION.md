# Bot constitution — Alpaca paper-trading bot

Version 0.1 · 2026-12-23 · **draft, awaiting owner approval**
These rules outrank convenience. The root `CLAUDE.md` style rules apply here too.

## I. Paper only

Never live, never real money. `paper=True` is hard-coded, not a flag we flip.

## II. Plan before build

No code without a task in `TASKS.md`. Governance first.

## III. Explainable

Every line must be defensible by the owner at a whiteboard (root CLAUDE.md).
Simple over clever; comments say why.

## IV. No silent change

Any numeric or behavioral change is logged in the `PLAN.md` changelog.

## V. Secrets live in `.env` only

Never committed. `.gitignore` covers it. Keys are read from the environment.

## VI. Honest disclosure

AI-assisted work is disclosed when pitched or listed; we claim only what we
can explain ourselves.

## VII. Hold (clarified 2026-12-23)

The BPA hold covers the **professor outreach** and the **public/production
launch**, which happen after the Jan 16 regional. Building, testing,
dry-running and paper-running the bot are fine before that.