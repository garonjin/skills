# Step 1: the interview

Ask one question at a time, in plain words, and wait for the answer. Offer choices where you can. Write every answer to `finance-profile.md` in the user's project, with their own words in quotes. Don't ask what you can see in their data later (which shops, how much); ask what only they know.

## Questions

| # | Ask | Why it matters | Default if they skip |
|---|---|---|---|
| 1 | What should the board answer first when you open it? (How much can I spend? Am I keeping enough for tax? Where does the money go? Am I saving?) | Decides which card leads the Overview | Free to spend |
| 2 | How does money come in: a salary, clients paying you (freelance), or your own company? | Freelance money in is uneven, so budgets run on a **usual month** (average of the last 6 full months), never on what landed this month. A salary is steady: the usual month is the salary | Salary |
| 3 | Do you pay tax yourself, or is it taken before the money reaches you? | Withheld tax → no Tax tab and no tax reserve. Paid yourself → a set-aside rate and a Tax tab | Taken before |
| 4 | (If they pay it themselves) Which country, and do you know what share of money in goes to tax and social contributions? If not, shall I look up the usual rule for your situation and show you the working? | The set-aside rate. Look it up for their country and status, show the sources and the sum, and let them confirm or type their own rate. Never present it as tax advice | 25%, marked "your estimate" |
| 5 | (If they pay it themselves) When are the payments due, and how many a year? | The Tax tab's calendar and the "next payment" line | Twice a year |
| 6 | Which banks and accounts? What is each one for: everyday, business, savings or tax pot? | Accounts and their use; a tax pot's balance counts toward the reserve | One everyday account |
| 7 | How should the data come in: upload a file now and then, forward bank emails, or link the bank so it fills by itself? | Step 2's way in (`ways-in.md`). A bank link needs a server and an open-banking provider account; a file works tonight | File upload |
| 8 | What names does your bank use for you? (as on a transfer to yourself) | A payment to or from these names is a transfer, not income or spending | Their full name |
| 9 | Do you split spending into business and personal? | Shows the Business / Personal split on Expenses | No |
| 10 | How much of money in do you want to save each month, and what balance would you like at month end? | Savings pot and the month-end goal card | 10%, no goal |
| 11 | Shall the board give you a short weekly check with an AI? It sends a summary of your spending (no account numbers) to the AI you choose. | Step 5 on or off | Off |

## finance-profile.md shape

```
work: freelance            # salary | freelance | company
currency: EUR
tax: { pays_self: true, rate: 0.22, rate_source: "looked up, confirmed by user", due: ["06-30", "11-30"] }
accounts:
  - { name: Main, bank: <their bank>, use: everyday }
  - { name: Tax pot, bank: <their bank>, use: tax }
way_in: csv                # csv | email | bank_link
owner_names: ["A. Example", "Alex Example"]
business_split: true
savings_rate: 0.10
month_end_goal: 6000
weekly_check: true
first_question: "How much can I spend this month?"
```

Read it back to them as plain sentences and ask "Is this right?" before step 2.
