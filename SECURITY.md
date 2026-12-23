# SECURITY.md

How secrets are handled in this repo. Read this before you run `--submit`.

## What we trade

**Paper only.** The bot never touches real money; `paper=True` is hard-coded in
`bot/broker.py`, not a flag we flip. There is no live-trading code path here.

## Where keys live

- Real keys go in a local `.env` (see `.env.example` for the format).
- `.env` is gitignored and is **never committed or pushed**.
- The only tracked key-related file is `.env.example`, which holds placeholders.

## The rules

1. Never commit a key. Never paste one into chat, email, or docs.
2. If a key ever leaks, revoke it immediately and issue a new one.
3. The old `Trading-Strat` snapshot leaked paper keys. Treat those as burned
   and rotate them even though the new repo never contained them.

## How to rotate (Alpaca paper)

1. Log in at alpaca.markets with the account that owns the paper keys.
2. Open the Paper view, then API Keys.
3. Revoke the old pair (identify it by its `PKED…` prefix).
4. Create a new paper key; copy the secret immediately (shown once).
5. Paste the new values into your local `.env`.

## Running

```
python -m bot.bot            # dry-run: no keys needed, logs intended orders
python -m bot.bot --submit   # paper broker: needs keys in .env
```