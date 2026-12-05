# Step 2: three ways in

All three write the same rows into `transactions` (`data-model.md`). Build the one the interview chose; the others can come later.

## 1. CSV or file upload (works tonight)

- An **Import** button on Expenses takes the bank's CSV export (or an Excel file saved as CSV).
- Banks differ: detect the columns from the header (date, amount, or money in / money out, description, currency, balance). Ask the user once to confirm the mapping and save it per bank.
- Parse dates in the bank's format, amounts with either decimal comma or point, money out as negative.
- **Never twice:** a row's key is `date + amount + cleaned description + its count among identical rows in the same file`, so two real coffees of the same price on the same day both stay and a re-import adds nothing.
- Show "Added 214, skipped 37 already there" after each import, with Undo (delete the rows of that import).

## 2. Bank emails

- Many banks send an email per card payment or a monthly statement PDF. The user forwards them to an address the app reads (an inbound-email service or a mailbox the app can read with their permission).
- Read only emails from the bank's own sender addresses. Pull date, amount, merchant and currency; a statement PDF becomes rows like a CSV.
- Same key rule as CSV. A card email for a payment that later arrives in a CSV or bank link is the same row: match on amount and merchant within 5 days and keep one.

## 3. Open-banking link (fills by itself)

- An open-banking provider (for example Enable Banking, which has a free personal mode; GoCardless Bank Account Data and others work the same way) lets the user approve **read-only** access in their bank's own app. Consent lasts about 180 days, then they reconnect.
- Pieces: a server function that starts the link and returns the bank's approval URL; a return page the bank sends the user back to; a server function that syncs; a daily schedule (for example 04:00) that runs the sync.
- Store the provider session server-side only; the browser never sees it. Keys stay in the server's secret store.
- **Never twice:** use the bank's own entry id; else its transaction id; else date + amount + text + count. Pending card payments get their own key, are replaced on every sync, and a category chosen on a pending row carries to its booked twin (same amount and merchant within 5 days).
- **Read budget:** banks limit unattended reads (often 4 a day per account). One sync = one read for transactions (all pages) + one for the balance. When the limit hits, say "Bank read limit reached, next try tomorrow" and keep the link active.
- First sync from 1 January of this year (or as far back as the bank allows); later syncs from 5 days before the newest row. Remember the first day the bank gave (`bank_from`): CSV rows before it, bank rows from it, so the two never overlap.
- Remind the user 14 days before the link ends, and show "link ends in N days · Reconnect" on the board.

## Currencies

Keep each row in its own currency and add a euro (or home currency) value from the central bank's reference rate of that day (or the last working day before it). Leave it empty until a rate is known rather than guessing.

## The one-file start (non-technical users)

One HTML file that reads a CSV with a file picker, keeps rows in the browser (IndexedDB, or localStorage for a small history), and draws the board from `reference/board.html`. No server, no bank link, no weekly check. Tell the user clearly that the data lives only in that browser.
