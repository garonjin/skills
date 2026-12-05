# Step 5: the weekly check (optional)

A short list on the Overview, under the cards, with three tabs: **Suggestions** (with a count badge), **Patterns**, **Resolved**. Each item has a circle to tick it off; ticking shows Undo.

## Rules

- **At most five open items.** Urgent first, then by rank. Ticking one lets the next in.
- **Never repeat the cards above.** No "you have €X free to spend", no tax reminders that the Tax tab already shows. Add up, don't repeat.
- **No generic tips** ("you spent 20% more on leisure"). Each item names something concrete: the merchant, the date, the amount, and what to do.
- **Ids hold the situation** (`subs-week-2026-11-16`, `trend-eating-2026-11`), so a ticked item comes back only when the situation is new.

## Kinds

1. **Subscriptions this week:** one item listing what renews in the next 7 days and is new (first charge in the last 60 days) or went up in price; max 5 lines, then "and N more". A subscription is a charge in Software & AI (or a merchant the user marked as one); it renews a month after its last charge, so a new one with a single charge counts too. Urgent only when one renews within 2 days. Never suggest cancelling something the user said they keep on purpose (ask in the interview).
2. **To check:** "N payments wait for a category".
3. **Trends:** a spending category up more than 15%, last 3 full months against the 3 before, only if it was at least 50 a month before; the 2 biggest rises. (Falls are good news and stay off the list.)
4. **Insights:** the merchant outside recurring bills with the most money in the last 3 full months, the busiest day, a usual place.
5. **Patterns** (their own tab): links between money and the user's life that hold over weeks, such as "spending rises in the three days after a client pays". Each has the date first found and how many weekly checks confirmed it. Drop one that stops holding for 4 weeks.

## The AI part

Rule-based items need no AI. For patterns and wording, once a week send the AI a summary: totals by category and week, merchant names, dates, the bills list. Never account numbers, never balances unless the user agreed, never other people's names from transfer descriptions. Show the user the exact summary the first time ("This is what gets sent"). Keep the answers in `patterns` and the ticked state in the profile.
