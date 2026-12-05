# Data model

Plain tables; names are suggestions. Every table has `user_id` and row-level security so a user only ever reads their own rows. Dates are `YYYY-MM-DD` strings; money is a number with 2 decimals; money out is negative.

| Table | Columns | Notes |
|---|---|---|
| `accounts` | id, bank, name, use (`everyday`, `business`, `savings`, `tax`), currency, iban_last4, balance, balance_at, connection_id, bank_from | The demo data uses the same values. `use = tax` balances count toward the tax reserve |
| `bank_connections` | id, bank, country, status (`pending`, `active`, `expired`, `error`), valid_until, synced_at, last_error | Only for a bank link. The provider session lives in a server-only column the app can't read |
| `transactions` | id, account_id, booked_on, amount, currency, amount_home, description, counterparty, category, to_check, business (true, false or null), pending, source (`csv`, `email`, `bank`), dedupe_key (unique per account) | One row per real payment, never twice |
| `categories` | id, label, group, kind (`spending`, `income`, `transfer`, `tax`) | Seeded from `sorting.md`; the user can rename and add |
| `rules` | id, match (text), category | Made when the user re-sorts a row and ticks "always"; they win over everything else |
| `income` | id, received_on, source (client or employer), amount_home, transaction_id | Money in for the Income tab. Filled from rows sorted `income`, or typed by hand. A freelancer's invoices can link here later |
| `tax_payments` | id, due_on, amount, label, for_year, paid_on, transaction_id | The Tax tab's calendar. Only if the user pays tax themselves |
| `profile` | currency, work, tax_rate, savings_rate, month_end_goal, owner_names[], savings_start, weekly_check_state (json) | One row per user, from `finance-profile.md` |
| `fx_rates` | day, currency, rate | Central bank reference rates, working days only |
| `patterns` | id, title, detail, first_found, confirmed_weeks | The weekly check's growing list |

## Rules worth keeping

- Write the sorter once and use it in the import, the sync and the app; a test fails if copies drift.
- A transfer between two of the user's accounts is two rows (out and in) both with category `transfer`; neither counts as spending or income.
- Deleting a bank link deletes its connection, never the rows already brought in (offer that separately as Undo).
