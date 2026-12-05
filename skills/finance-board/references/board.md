# Step 4: the board's screens and maths

Open `reference/board.html` (its script holds a working version of every sum below). Header: "Finance", one line under it with the next tax payment (if any), tabs **Overview · Tax · Income · Expenses**, a month switcher (‹ November ›) on every tab but Overview, and a sync line ("Synced 06:02 · 3 to check" from the last sync time, and on the right in amber "bank link ends in N days · Reconnect" when the link's `valid_until` is 14 days away or less; demo data: `connection`).

## Overview

**Balance card.** Total of all account balances (home currency) and "€X free to spend" beside it. One split bar and a legend:
- Tax reserve (amber): tax on money received this year not yet paid = money in this year × tax rate − tax paid this year. Skip for salaried users.
- Savings pot (green): savings rate × money in since the savings start.
- Recurring bills · next 30 days (dark grey).
- Free to spend (light grey) = balance − tax reserve − savings pot − bills ahead.
A Purpose / Bank switch shows the same bar by account instead. A folded "How the tax reserve adds up" shows the sum in words.

**Three cards:**
- *Month-end balance goal:* the goal, then "On track for 30 Nov" (green) or "€X short by 30 Nov at this pace" (amber), a thin bar, and the tax and savings lines. Projected month-end balance = balance − bills still due this month − what is left of this month's budget (assume it gets spent). On track when that is at or above the goal.
- *Free to spend:* the figure, one line saying what it is, then Balance − Tax reserve − Savings pot − Recurring bills as a small sum.
- *Daily budget:* free to spend ÷ days, "€X a day so far this month", and a 30 / 60 days switch. At 60 days the recurring bills in "free to spend" also cover 60 days.

**Recurring bills:** payments seen in at least 2 of the last 3 full months at a similar amount: ±20% for rent, software and services, ±5% for anything else (so a monthly café visit is not a bill). Due again on their usual day each month.

**Usual month** (budgets for uneven pay): average money in over the last 6 full months; average spending over the last 3 full months. A month counts as full only if the data covers it from the 1st.

**Weekly check** card at the bottom (`weekly-check.md`).

## Expenses

Filters on top: category, business and personal, accounts, and Import on the right. Then a card: "Spent in November", the big figure, "October: €X (−9%)" with a green dot when down and amber when up; **By month** stacked bars for 12 months (business dark grey, personal light grey, tax amber) with a total line and the chosen month shaded; four tiles: Business, Personal, Tax, To check. Then **By category**: a donut in greys with the total in the middle and the biggest categories listed beside it, click a slice or a row to filter the list. Then the payments: To check first, then the rest newest first, 20 shown and "Show all N".

## Income

"Money in, November", the big figure, last month beside it, stacked bars by source (shades of green) with a total line, and tiles: Payments (count), Usual month (6-month average), Year so far (with "X% goes to tax" when they pay it). Then the list of payments. Empty month: "No money came in during this period."

## Tax (only if they pay it themselves)

"To set aside each month" (usual month × rate), the next payment line (the tax reserve split over the payment dates from the interview; the demo uses 40% on 30 Nov and 60% on next 30 Jun, rounded to 10), bars by month: paid (solid amber), due (dashed amber outline), to set aside in coming months (pale amber); tiles: Reserve now, Owed this year, Paid this year; the list of payments with paid or due. A **Mark paid** button links a payment to its bank row.

## States to build (agents skip these unless told)

Empty (no data yet: one line and the Import button), loading, a month with no rows, a bank link expired (amber line with Reconnect), To check empty ("all sorted"), phone width (cards stack, tabs scroll, the month switcher drops under the tabs), dark mode.
