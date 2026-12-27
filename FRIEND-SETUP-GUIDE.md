# Trading Bot Setup Guide

Everything you need to get both projects running on your own computer and test them end to end. Follow the parts in order. Every step tells you what you should see before you move on.

- **Time:** about 30–45 minutes
- **Needs:** a Windows PC, internet (except where marked), your Alpaca account
- **Money:** paper only — these bots can never touch real money (`paper=True` is hard-coded in both)

**One naming note:** on Aditya's computer the trendlab folder happens to be named `TradingBotRavi`. The project and repo are called **trendlab**. When you download it, you get a folder named `trendlab`. Same project.

---

## Part 1 — Install Python

These projects need Python 3.11 or newer (tested on 3.11.9).

1. Open **Command Prompt** (not PowerShell). Press the Windows key, type `cmd`, press Enter. Every command in this guide goes in that window. (Right-click pastes in Command Prompt.)
   - *Why not PowerShell?* PowerShell blocks the environment-activation script in Part 3 with a "running scripts is disabled" error. Command Prompt has no such problem.
2. In your browser, go to **python.org/downloads** and download Python (any version 3.11 or newer).
3. Run the installer. On the first screen, **check the box that says "Add python.exe to PATH"** — this is the single most skipped step; without it, none of the commands below will find Python. Then click **Install Now**.
4. When it finishes, close the window, open a **new** Command Prompt (so it picks up the new PATH), and check:

   ```
   python --version
   ```

   You should see:

   ```
   Python 3.11.9   (or whatever version you installed — must be 3.11 or newer)
   ```

   If Windows says `'python' is not recognized`, the PATH box was not checked — reinstall Python and check it this time.

---

## Part 2 — Get both projects onto your computer

Pick one option. Both end with two folders: `trendlab` and `wheel-bot`.

**Option A — git (if you have it).** In Command Prompt:

```
mkdir %USERPROFILE%\TradingBots
cd /d %USERPROFILE%\TradingBots
git clone https://github.com/Adityator235/trendlab.git
git clone https://github.com/Adityator235/wheel-bot.git
```

You should see cloning progress for each repo, ending at your prompt. Open File Explorer at `C:\Users\yourname\TradingBots` — you should see both folders.

**Option B — no git needed.**

1. In your browser, open **github.com/Adityator235/trendlab**, click the green **Code** button, click **Download ZIP**.
2. Do the same for **github.com/Adityator235/wheel-bot**.
3. Create a folder `C:\Users\yourname\TradingBots` (File Explorer → Documents → right-click → New → Folder → name it `TradingBots`).
4. Right-click each downloaded ZIP → **Extract All** → into that folder. You will get folders named `trendlab-main` and `wheel-bot-main` — rename them to `trendlab` and `wheel-bot`.

---

## Part 3 — Run trendlab: install, test, research

This part installs the project's exact library versions, proves the code works (20 automated tests), and runs the full research study.

1. Open Command Prompt and go into the trendlab folder:

   ```
   cd /d %USERPROFILE%\TradingBots\trendlab
   ```

   **From now on, always run commands from the project's top folder** (the one containing `README.md`). The bots read their keys and write their logs relative to that folder.

2. Create a private library bubble ("virtual environment") for this project and switch into it:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

   You should see nothing printed, but your prompt now starts with:

   ```
   (.venv) C:\Users\yourname\TradingBots\trendlab>
   ```

   The `(.venv)` at the start of the prompt means the bubble is active. If you close the window, you must run these two commands again next time.

3. Install the exact library versions this project was built and tested on (takes a few minutes):

   ```
   pip install -r requirements.txt
   ```

   You should see download progress, ending with:

   ```
   Successfully installed numpy-2.4.6 pandas-3.1.2 matplotlib-3.11.2 yfinance-1.9.0 pytest-9.0.2 alpaca-py-0.45.0
   ```

   If it says `No matching distribution found`, your Python is too old — go back to Part 1.

4. Run the test suite. This proves the code's fairness rules (no look-ahead, exact costs, hand-computed metrics) actually hold:

   ```
   python -m pytest tests bot/tests -q
   ```

   You should see:

   ```
   ....................                                                     [100%]
   20 passed in ~30s
   ```

   **Stop here if it is not "20 passed"** — copy the whole output and send it to Aditya before continuing.

5. Run the full research study on made-up (synthetic) prices. No internet needed for this one:

   ```
   python -m trendlab.report --offline
   ```

   You should see nine numbered sections of tables scroll past, ending with:

   ```
   == 9. Figures ==
     saved docs\figures\spy_equity_drawdown.png
     saved docs\figures\sensitivity_heatmap.png
   ```

   Takes up to a minute or two.

6. (Optional) Run the same study on real market prices. Needs internet; the first run downloads price files and caches them in `data\cache`:

   ```
   python -m trendlab.report
   ```

   After this run, the two PNG figures in `docs\figures` may show as "modified" if you check with git — that is just the report re-rendering them. Harmless.

---

## Part 4 — Create your Alpaca paper keys

Both bots talk to your Alpaca **paper** (fake-money) account. You need a pair of API keys from it.

1. In your browser, go to **alpaca.markets** and log in with the Alpaca account you have.
2. Make sure you are in **Paper** mode — there is a Paper/Live toggle at the top of the dashboard. These bots only work with Paper keys.
3. Open the **API Keys** page (left-hand menu). Click **Generate New Key** (or use an existing paper pair). Give it any name.
4. **Copy the Key ID and the Secret Key immediately** — the secret is shown only once.

> **These keys are like passwords.** Never paste them into a chat, email, or screenshot. They only ever go into the `.env` file in Part 5, which stays on your computer (both repos refuse to commit it).

---

## Part 5 — Run the trendlab bot

The bot checks SPY's moving averages once, and either logs what it would do (dry-run, the default) or sends the order to your paper account (`--submit`).

1. **Dry-run first** — no keys needed. From the trendlab folder with the `(.venv)` bubble active (Part 3):

   ```
   python -m bot.bot
   ```

   **The screen stays empty — that is normal.** The bot never prints to the screen; it writes one line per decision to a log file. Needs internet the first time (it downloads SPY prices) — unless you ran the real-data report in Part 3 step 6, which caches the same prices. Open the log:

   ```
   notepad bot\bot.log
   ```

   You should see one line, something like:

   ```
   2026-12-26T20:03:11+00:00 2026-12-26: DRY-RUN would buy 1 SPY
   ```

   ...or, if the trend signal currently says "stay in cash":

   ```
   2026-12-26T20:03:11+00:00 2026-12-26: signal 0 == position 0, no trade
   ```

   **Both outcomes are normal** — they just mean the signal currently says buy, or says cash. Close Notepad.

2. **Paper run** — this needs your keys. Create the keys file from the template:

   ```
   copy .env.example .env
   notepad .env
   ```

   Notepad opens with two placeholder lines. Replace them with your real values — **no quotes, nothing between the `=` and the key**:

   ```
   ALPACA_KEY=paste-your-key-id-here
   ALPACA_SECRET=paste-your-secret-here
   ```

   Save (Ctrl+S) and close Notepad.

3. Now run it for real (on paper):

   ```
   python -m bot.bot --submit
   ```

   The screen stays empty — then `bot\bot.log` gains a line like:

   ```
   2026-12-26T20:10:02+00:00 2026-12-26: submitted buy 1 SPY
   ```

   Then check in your browser: alpaca.markets (Paper) → your account should show the order/position for 1 share of SPY.

   The order is a market order for 1 share that fills at the **next market open** — by design, not a bug. Run it on a weekend and it waits until Monday.

   - If you see `KeyError: 'ALPACA_KEY'`, the `.env` file is not in the folder you ran from — go back to the trendlab folder and redo step 2.
   - If Alpaca rejects the keys (401/403), they are wrong, have quotes around them, or came from the Live view instead of Paper — regenerate them in Part 4.

---

## Part 6 — Run wheel-bot

Same pattern, separate folder, separate library bubble. This bot sells options on paper: a cash-secured put when flat, a covered call once holding 100+ shares.

1. Leave the trendlab bubble and go into the wheel-bot folder:

   ```
   deactivate
   cd /d %USERPROFILE%\TradingBots\wheel-bot
   python -m venv .venv
   .venv\Scripts\activate
   ```

   You should see:

   ```
   (.venv) C:\Users\yourname\TradingBots\wheel-bot>
   ```

2. Install its libraries — the repo ships a requirements file with the exact versions its tests were run against (takes a few minutes):

   ```
   pip install -r requirements.txt
   ```

   You should see `Successfully installed ...` at the end.

3. Run its tests:

   ```
   python -m pytest wheel/tests -q
   ```

   You should see:

   ```
   ..........                                                               [100%]
   10 passed in ~3s
   ```

   **Stop here if it is not "10 passed"** — send the output to Aditya.

4. **Dry-run** (needs internet — it downloads a week of SPY prices every time):

   ```
   python -m wheel.wheel
   ```

   Screen stays empty — normal. The decision lands in the log:

   ```
   notepad wheel\wheel.log
   ```

   You should see a line like:

   ```
   2026-12-26T20:15:44+00:00 2026-12-26: DRY-RUN would sell_put SPY strike 585.0
   ```

   (Your strike number will differ — it is picked from the live options chain.) A fresh paper account is flat, so the wheel wants to sell a cash-secured put.

   `wheel\wheel.log` is checked into the repo, so running the bot makes git show it as modified. Harmless.

5. **Paper run** — same two keys as Part 4 (same paper account):

   ```
   copy .env.example .env
   notepad .env
   ```

   Paste your `ALPACA_KEY` and `ALPACA_SECRET` (no quotes), save, close. Then:

   ```
   python -m wheel.wheel --submit
   ```

   The screen stays empty — then `wheel\wheel.log` gains a line like:

   ```
   2026-12-26T20:18:09+00:00 2026-12-26: submitted sell_put SPY
   ```

   > **This options path is the least-tested part of either bot** — the code's own comments say to verify it against Alpaca's docs before the first real run. If Alpaca returns an error (about eligibility, buying power, or contracts), copy the full error text from the screen or the log and send it to Aditya. That is expected territory, not something you did wrong.

---

## Part 7 — Optional: schedule the daily run

The plan is for the bot to run once per trading day at 8pm ET, with the computer on and awake. The scheduled time below is your PC's local clock — for paper testing, any weekday evening time works.

1. In your `trendlab` folder, create a file named `run-bot.bat` containing exactly these three lines (Notepad → paste → File → Save As → filename `run-bot.bat` → "Save as type: All files" → save into the trendlab folder):

   ```
   @echo off
   cd /d "%~dp0"
   .venv\Scripts\python.exe -m bot.bot --submit
   ```

   The `%~dp0` line makes the task run from the right folder no matter where Windows triggers it.

2. Schedule it (Command Prompt):

   ```
   schtasks /Create /TN "trendlab-bot" /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 20:00 /TR "%USERPROFILE%\TradingBots\trendlab\run-bot.bat"
   ```

   You should see:

   ```
   SUCCESS: We were able to create the task.
   ```

3. Test the schedule immediately, then inspect the log:

   ```
   schtasks /Run /TN "trendlab-bot"
   notepad %USERPROFILE%\TradingBots\trendlab\bot\bot.log
   ```

   To remove the schedule later: `schtasks /Delete /TN "trendlab-bot" /F`

---

## Part 8 — If something goes wrong

| What you see | What it means / what to do |
|---|---|
| `'python' is not recognized` | Python was installed without "Add to PATH". Reinstall from python.org and check the box — or try `py` instead of `python` in every command. |
| `running scripts is disabled on this system` when activating | You are in PowerShell. Close it and use Command Prompt (`cmd`) instead — Part 1, step 1. |
| `No matching distribution found` during pip install | Python is too old. `python --version` must say 3.11 or newer. |
| A yfinance / network error during the report or a bot run | No internet, or Yahoo is briefly down. Retry later. `--offline` and the tests never need internet. |
| Nothing appears on screen after running a bot | Normal — bots log to a file, not the screen. Open `bot\bot.log` or `wheel\wheel.log` in Notepad. |
| `KeyError: 'ALPACA_KEY'` | The `.env` file is missing, or you ran the command from the wrong folder. `.env` must sit in the project's top folder, and you must run commands from there. |
| Alpaca says invalid credentials (401/403) | Keys wrong, quoted, or from the Live view. Regenerate paper keys (Part 4); no quotes in `.env`. |
| wheel-bot `--submit` errors (eligibility, buying power, contracts) | The least-tested path. Copy the full error text and send it to Aditya. |
| Tests are red | Stop and send the output to Aditya before going further. |
| A figure shows as "modified" in git | Harmless re-render from running the report. Ignore. |

---

## Part 9 — You are done when…

- `python -m pytest tests bot/tests -q` says **20 passed** (in the trendlab folder)
- `python -m pytest wheel/tests -q` says **10 passed** (in the wheel-bot folder)
- `python -m trendlab.report --offline` runs to the end and saves two figures
- Each bot's dry-run wrote a line to its log file
- After `--submit`, the order is visible in your Alpaca **Paper** dashboard

## The rules

- **Paper only.** Both bots hard-code `paper=True`; there is no live-trading path. They can never touch real money.
- **`.env` never leaves your computer.** It is on both repos' do-not-commit lists. Never paste keys into chat, email, or a screenshot.
- **If a key ever leaks:** revoke it in the Alpaca dashboard and generate a new one. (The old keys from the Trading-Strat snapshot are already considered leaked — that is why you are making your own.)
- **If anything looks off, stop and send the exact text to Aditya.** These repos are built so every line can be explained.

---

Repos: [github.com/Adityator235/trendlab](https://github.com/Adityator235/trendlab) · [github.com/Adityator235/wheel-bot](https://github.com/Adityator235/wheel-bot)

Questions about any step: send Aditya the exact command and the exact output.