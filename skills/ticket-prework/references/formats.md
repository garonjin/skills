# Formats

Examples use a made-up client (Northwind Bikes) and made-up tickets.

## The ticket note (Step 4)

What the human sees in their list. Short enough to read in five seconds.

```text
Pre-work: FIX
The order export skips orders paid by bank transfer since Tuesday's change.
- Export filter checks payment_status = "paid"; transfers are "settled" (export script, line 42)
- 6 orders missed since Tue 14:10 (orders 1182 to 1190)
- Plan: widen the filter, re-run Tuesday onwards. Waiting for your go.
Open the session: <session link>
```

Rules: the recommendation in capitals first; one line on what happened; up to three bullets with something checkable in each; say "guess" when it is one; the session link last. No reply draft on the ticket: it lives in the session.

The only other state is `Pre-work started` (Step 1, with the link). A `blocked` ticket uses the same note as the others (`Pre-work: BLOCKED`), with the last bullet saying exactly what you need.

## The pre-work log

`prework-log.md` at the repo root, for every source (and the only place the note lives for email):

```markdown
Last run: 2026-12-08 05:41 UTC

| Date | Source | Ticket | Project | Session | Status | Note |
|---|---|---|---|---|---|---|
| 2026-12-08 | Gmail | "Export missing orders" | Northwind Bikes | <link> | ready: FIX | Export skips bank-transfer orders since Tue |
```

Status is `started`, `ready: <REC>` or `done`.

## The reply draft (`reply`, `clarify`)

In the session, as its own block, ready to copy:
- the sender's language and tone (the context file says how they like it);
- answer first, then the one or two facts it rests on;
- for `clarify`: only the questions that block you, each answerable in a word;
- no dates or promises the human didn't give, no internal names, no secrets, no sign-off (the human adds their own).

## The plan (`fix`, or `investigate` with a change in view)

```markdown
**Recommendation:** fix. **Cause:** <one line, with evidence>.

**What changes**
- <thing> → <new behaviour> (<where: file, field, automation, page>)

**What stays as it is**
- <the nearby things you checked and will not touch>

**How it's tested**
- <the check, on what data, before it goes live>

**What the client will see**
- <one line>

**Questions for you**
1. <either A or B>? I'd pick A because <reason>.
```

List what already exists before proposing anything new, so the plan says New / Change / Remove / Keep for each part. Keep it to one screen; link to longer evidence.

## Screenshots (after the go)

- Use the browser tool you have (Playwright, the Claude browser extension, or ask the human for one) and capture the real screen the client uses, at the size they use it (desktop, phone).
- Before and after where you can. Mark the changed part with a box or arrow (an SVG or canvas overlay on the page, or an image tool).
- Hide anything private that isn't the point: other customers' names, emails, amounts. Blur or crop.
- Name files `<ticket>-before.png`, `<ticket>-after.png`.

## The client comment (after the go)

```text
Hi <name>,

<What you asked, in one line.>
<What changed, in one or two lines.>
<Where to see it: link.> [screenshot]
<Anything they need to do, or "Nothing needed from you.">
```

Show it to the human first. Post it (ticket comment) or hand it over (email) only on their word.

## The time log row

```csv
date,project,ticket,minutes,description
2026-12-08,Northwind Bikes,1182,34,"Order export skipped bank transfers: cause found, filter fixed, re-ran exports"
```

Minutes run from the start of Step 2 to the end of the session. Leave out long waits for the human's go when you can tell them apart (the pre-work part and the build part can be two rows). The description is client-facing: what was done, in plain words.
