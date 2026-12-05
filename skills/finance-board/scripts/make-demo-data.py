#!/usr/bin/env python3
"""Make a believable, fully invented year of money for "Alex", a freelance designer.

Nothing here comes from a real person. Run it to get demo-data.json for the reference board
or for your own first build:

    python3 make-demo-data.py > demo-data.json

The output is the same every time (fixed seed), so screenshots stay comparable.
"""
import json
import random
from datetime import date, timedelta

random.seed(7)
TODAY = date(2026, 11, 18)
START = date(2025, 12, 1)

accounts = [
    {"id": "main", "bank": "Demo Bank", "name": "Main account", "use": "everyday", "currency": "EUR", "balance": 0},
    {"id": "work", "bank": "Demo Bank", "name": "Business account", "use": "business", "currency": "EUR", "balance": 0},
    {"id": "pot", "bank": "Demo Savings", "name": "Tax pot", "use": "tax", "currency": "EUR", "balance": 0},
]

clients = ["Northwind Studio", "Bluebird Apps", "Acme Retail"]
tx = []
income = []
n = 0


def add(day, account, amount, text, category, to_check=False, business=None, source="csv"):
    global n
    n += 1
    tx.append({
        "id": f"t{n}", "accountId": account, "bookedOn": day.isoformat(), "amount": round(amount, 2),
        "currency": "EUR", "description": text, "category": category, "toCheck": to_check,
        "business": business, "source": source,
    })


def days(start, end):
    d = start
    while d <= end:
        yield d
        d += timedelta(days=1)


# Monthly pattern: uneven client payments, fixed bills, everyday spending.
monthly_in = {  # invented: a slow winter, a busy spring, a quiet August
    1: 3200, 2: 4100, 3: 5200, 4: 6800, 5: 7400, 6: 6100,
    7: 4300, 8: 1900, 9: 4800, 10: 5600, 11: 3900, 12: 4500,
}
subs = [  # name, amount, day, category
    ("Studio rent", -950, 1, "rent"), ("Power and gas", -85, 6, "rent"), ("Mobile plan", -15, 9, "rent"),
    ("Music streaming", -11, 12, "rent"), ("Design app suite", -62, 3, "software"), ("AI assistant", -22, 14, "software"),
    ("Cloud storage", -3, 20, "software"), ("Gym", -45, 2, "health"),
]
shops = [
    ("Corner Market", "groceries", 18, 70), ("Fresh Grocer", "groceries", 25, 95),
    ("Noodle Bar", "eating", 12, 38), ("Cafe Lumen", "eating", 3, 9), ("Cinema Nova", "eating", 9, 24),
    ("City Metro", "transport", 2, 3), ("Ride app", "transport", 9, 26),
    ("Bookshop", "shopping", 12, 40), ("Online store", "shopping", 15, 120),
    ("Pharmacy", "health", 6, 28), ("Hair studio", "care", 25, 40),
]

for d in days(START, TODAY):
    m = d.month
    # Client payments: two or three a month on uneven days.
    if d.day in (4, 17, 26):
        share = {4: 0.45, 17: 0.35, 26: 0.20}[d.day]
        amt = round(monthly_in[m] * share / 10) * 10
        if amt:
            who = clients[(d.day + m) % 3]
            add(d, "work", amt, f"Payment from {who}", "income", business=True)
            income.append({"receivedOn": d.isoformat(), "client": who, "amountEur": amt})
    if d.day == 5:  # pay yourself: business to main, a transfer between own accounts
        add(d, "work", -2700, "To Main account", "transfer")
        add(d, "main", 2700, "From Business account", "transfer")
    for name, amt, dom, cat in subs:
        if d.day == dom:
            add(d, "main", amt, name, cat, business=cat == "software")
    # Move a fifth of each payment to the tax pot the next day (a transfer: left out of spending).
    for t in [t for t in tx if t["bookedOn"] == (d - timedelta(days=1)).isoformat() and t["category"] == "income"]:
        part = round(t["amount"] * 0.2, 2)
        add(d, "work", -part, "To Tax pot", "transfer")
        add(d, "pot", part, "From Business account", "transfer")
    # Everyday spending.
    for name, cat, lo, hi in shops:
        p = {"groceries": 0.18, "eating": 0.22, "transport": 0.25}.get(cat, 0.04)
        if random.random() < p:
            add(d, "main", -round(random.uniform(lo, hi), 2), name, cat)

# Tax payments from the pot: twice a year, invented amounts.
for day, amt in [(date(2026, 6, 30), -3400), (date(2026, 11, 30), -2600)]:
    if day <= TODAY:
        add(day, "pot", amt, "Tax office payment", "tax")

# A trip in May, a laptop in March, a refund (money back nets out), and three rows for the To check list.
add(date(2026, 5, 9), "main", -184.0, "Sky Air flight", "travel")
add(date(2026, 5, 10), "main", -312.0, "Harbour Hotel", "travel")
add(date(2026, 3, 21), "work", -1399.0, "Laptop store", "shopping", business=True)
add(date(2026, 10, 3), "main", -89.0, "Online store", "shopping")
add(date(2026, 10, 11), "main", 89.0, "Online store refund", "shopping")
add(date(2026, 11, 12), "main", -64.2, "PAYPAL *KX2 Media", "other", to_check=True)
add(date(2026, 11, 14), "main", -18.0, "Sq *Market Stall 22", "groceries", to_check=True)
add(date(2026, 11, 16), "main", -240.0, "Transfer to Sam Example", "other", to_check=True)
# New subscriptions that renew next week, for the weekly check.
add(date(2026, 10, 22), "main", -12.0, "Video editor app", "software")
add(date(2026, 10, 24), "main", -9.0, "Stock photos", "software")

tx.sort(key=lambda t: (t["bookedOn"], t["id"]))
for a in accounts:
    a["balance"] = round(sum(t["amount"] for t in tx if t["accountId"] == a["id"]) + {"main": 2400, "work": 3100, "pot": 1800}[a["id"]], 2)
    a["balanceAt"] = TODAY.isoformat()

out = json.dumps({
    "note": "Invented demo data for a made-up freelancer called Alex. No real person, bank or client.",
    "today": TODAY.isoformat(),
    "profile": {"name": "Alex", "work": "freelance", "currency": "EUR", "taxRate": 0.2, "savingsRate": 0.1, "monthEndGoal": 6000,
                "taxSchedule": [{"label": "2nd advance", "due": "11-30", "share": 0.4}, {"label": "Balance and 1st advance", "due": "06-30", "share": 0.6, "nextYear": True}]},
    "connection": {"bank": "Demo Bank", "validUntil": (TODAY + timedelta(days=9)).isoformat(), "syncedAt": TODAY.isoformat() + "T06:02:00"},
    "accounts": accounts,
    "income": income,
    "transactions": tx,
}, indent=1)
print(out)
# Also write demo-data.js beside the reference page, so board.html opens straight from disk.
import os
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reference")
with open(os.path.join(here, "demo-data.js"), "w") as fh:
    fh.write("window.DEMO = " + json.dumps(json.loads(out), separators=(",", ":")) + ";\n")
