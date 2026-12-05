# Step 3: sorting

## Categories (start here, let the user change them)

| id | Label | Kind |
|---|---|---|
| rent | Rent & bills | spending |
| groceries | Groceries | spending |
| eating | Eating & fun (restaurants, bars, cinema, nights out) | spending |
| transport | Transport | spending |
| travel | Travel | spending |
| software | Software & AI | spending |
| services | Professional services (accountant, lawyer, coworking) | spending |
| health | Health & sport | spending |
| care | Personal care (hair, spa, beauty) | spending |
| shopping | Shopping | spending |
| other | Other | spending |
| tax | Tax | tax |
| income | Income | income |
| transfer | Between my accounts | transfer |

About a dozen is right: few enough to read at a glance, enough to see where money goes.

## Order of sorting

1. **The user's own rules** (from re-sorting a row and ticking "always"). Always win.
2. **Transfers.** A row is a transfer only when it is money between the user's own accounts: a payment to or from one of their `owner_names`, a move to their own savings or tax pot, a currency exchange or top-up leg, or a debit and a credit between two of their accounts within 3 days at the same amount (within 1.5% across currencies). A payment from a client, a friend paying back or a payment to a money-transfer service is **never** a transfer.
3. **Built-in rules:** words in the cleaned description → category. Write them for the user's country and banks (supermarket chains, transport companies, utilities, tax office), as regular expressions, with tests. Clean first: lowercase, drop card masks, long numbers, dates and filler words.
4. **AI guess, once per unknown merchant.** Send only the cleaned text, amount, currency and date; strip IBANs and any number longer than 6 digits. Ask for a category and "sure / not sure". Sure → filed. Not sure → filed with `to_check = true` and the guess shown with a "?" chip.

## To check

- A list at the top of Expenses: "To check: the sorter wasn't sure", each row with its guessed category and an **OK** button, or tap the chip to pick another. Re-sorting offers "Always sort <merchant> as <category>" (a new rule).
- Every change shows a toast with **Undo** for 5 seconds.
- The daily sync takes a second look at rows still To check (new rules may now match, the other leg of a transfer may have arrived).

## Money back

A refund (money in from a shop, same merchant as an earlier payment) stays in that payment's category as a positive amount, so it nets out of spending instead of counting as income.

## Business or personal

If the user splits them: a row's `business` is null until chosen; once they pick for a merchant, guess the same for its next rows. Expenses shows the split as two greys.
