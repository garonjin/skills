---
name: finance-board
description: Build your own personal finance board, a private web app that brings in your bank data, sorts every payment, and shows what is free to spend, what to set aside for tax, where the money goes and a short weekly check. It starts by interviewing you, then copies a working reference design so it looks the same as in the video. Use when someone says "build me a finance board", "finance dashboard like the one in the video", or /finance-board.
---

# Finance board

You (the AI) build the user a private finance board, step by step, with them. The method and the look come from a real board built in Enjinn OS; its data was never copied here. Everything in this folder is demo data for a made-up freelancer called Alex: no real person, bank or client.

What the user ends up with: four screens (Overview, Tax, Income, Expenses) and a weekly check, filled from their own bank data, light and dark, desktop and phone.

## Ground rules (read before step 1)

- **Their data stays theirs.** Bank access is read-only. Data lives in their own database (default: their own Supabase project) behind their own sign-in, never in a shared sheet, a public repo or a chat log. Never print account numbers; keep only the last 4 digits of an IBAN.
- **Never commit secrets.** Bank keys and AI keys go in the host's secret store or `.env.local` (git-ignored). Check `.gitignore` before the first commit.
- **Copy the look, don't invent it.** `reference/board.html` is a working page on demo data. Match its layout, parts, words and states. Style only through the tokens in `reference/tokens.css`.
- **Ask, don't assume.** Tax, money in and what counts as "business" depend on the person. Step 1 finds out; nothing in this skill assumes a country or a tax regime.
- **One screen at a time**, each checked against the reference pictures before the next.

### Step 1 — Interview

Interview the user before writing any code, one question at a time, and write the answers to `finance-profile.md` in their project. Questions and why each matters: `references/interview.md`. The answers decide:
- salaried, freelance or company (how money in, tax and "usual month" work),
- country and how they pay tax (a rate to set aside, or "no tax card" for salaried people whose tax is withheld),
- which banks and which way in (file, email or bank link),
- what they want the board to answer first, their savings rate and a month-end balance goal.

Then agree the stack. Default: Next.js + Supabase + Tailwind, deployed on Vercel (what the original runs on). Another stack is fine; the data model and the look carry over. A non-technical user who wants a result tonight can start with one local HTML file and a CSV (see the end of `references/ways-in.md`).

**Milestone:** `finance-profile.md` written and the user says it's right.

### Step 2 — Bank data

Bring in the transactions the way the interview chose: CSV or file upload, bank emails, or an open-banking link such as Enable Banking. All three write the same rows. How each works, and the rules that stop a row coming in twice: `references/ways-in.md`. Tables: `references/data-model.md`.

Start the user on demo data if they want to see the board first: `scripts/make-demo-data.py` writes a year for Alex.

**Milestone:** a year (or what they have) of their rows in the database, no row twice, balances matching their bank app.

### Step 3 — Sort

Give every row a category, and leave out money moving between their own accounts. Order: their own rules, then transfers, then built-in rules, then an AI guess for unknown merchants; a guess the sorter isn't sure of goes to **To check**. Categories, rules, transfers, money back and what may be sent to an AI: `references/sorting.md`.

**Milestone:** fewer than 5% of rows To check, and every transfer between their own accounts left out of spending.

### Step 4 — Build board

Build the four screens from `reference/board.html` (open it in a browser first, every tab, light and dark, and at phone width), with the maths in `references/board.md` and the look rules in `references/look.md`. After each screen, run the compare loop in `references/look.md` (screenshots of your build against `reference/shots/`). Fix what differs before moving on.

**Milestone:** all four screens on their own data, matching the reference pictures in light, dark and phone.

### Step 5 — Weekly check

Optional; ask first, because it needs an AI key and sends a summary to the AI. A short list, at most five open items, that never repeats what the cards already say: subscriptions renewing next week worth a second look, a category drifting up, rows To check, and patterns that grow over the weeks. Rules and what gets sent: `references/weekly-check.md`.

**Milestone:** the first weekly check on their data, and the user ticks one item off.

## When it's done

Tell the user what was built, where it runs, how the data gets in each day, what is still manual (a bank link must be renewed about every 180 days), and how to undo a bad import.

## Files

Only have this file, copied from a web page? The rest of the folder is public at https://github.com/garonjin/skills/tree/main/skills/finance-board: read it there, or install the whole skill with `npx skills add garonjin/skills --skill finance-board`.

- `references/`: interview, ways in, data model, sorting, board maths, weekly check, look.
- `reference/board.html` + `tokens.css` + `demo-data.js`: the working reference page (open it straight from disk; `demo-data.js` is `demo-data.json` wrapped as `window.DEMO = …` because a page opened as a file can't fetch JSON). `reference/shots/`: its pictures.
- `scripts/make-demo-data.py`: Alex's demo year. `scripts/shoot.js`: screenshots for the compare loop (needs Playwright).

Made by Jin, enjinn.tech. Code under MIT, text and pictures under CC BY 4.0 (see the repo's LICENSE files).
