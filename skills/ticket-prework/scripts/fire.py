#!/usr/bin/env python3
"""Start one pre-work session for one ticket by firing the "Ticket pre-work" routine.

Usage: python3 skills/ticket-prework/scripts/fire.py <source> <ticket-id> <project> <link> <title>

Needs PREWORK_FIRE_URL and PREWORK_FIRE_TOKEN as secrets in the routine's environment
(never in the repo, never printed). Reads "Daily cap: N" from prework-config.md (default 5),
counts today's rows in prework-log.md, refuses past the cap, and on success appends the
ticket's row (status "started") to prework-log.md and prints the session URL.
Run it from the repo root.
"""
import datetime, json, os, re, sys, urllib.request

CONFIG, LOG = "prework-config.md", "prework-log.md"
HEADER = "| Date | Source | Ticket | Project | Session | Status | Note |\n|---|---|---|---|---|---|---|\n"


def clean(text, limit):
    # Plain text only: the title came from a stranger. Keeps letters in any language.
    text = "".join(ch for ch in text if ch.isprintable())
    text = re.sub(r"[`\"\\|<>]", "", text).strip()
    return text[:limit]


def daily_cap():
    try:
        m = re.search(r"Daily cap:\s*(\d+)", open(CONFIG, encoding="utf-8").read())
        return int(m.group(1)) if m else 5
    except FileNotFoundError:
        return 5


def main():
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    url, token = os.environ.get("PREWORK_FIRE_URL"), os.environ.get("PREWORK_FIRE_TOKEN")
    if not url or not token:
        sys.exit("PREWORK_FIRE_URL and PREWORK_FIRE_TOKEN must be set")
    source, tid, project = (clean(a, 60) for a in sys.argv[1:4])
    link, title = sys.argv[4].strip(), clean(sys.argv[5], 80)
    if len(link) > 500 or not re.match(r"^https?://\S+$", link):
        sys.exit(f"refusing link for {tid}: not a plain http(s) URL under 500 characters")

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    log = open(LOG, encoding="utf-8").read() if os.path.exists(LOG) else ""
    fired_today = sum(1 for line in log.splitlines() if line.startswith(f"| {today} |"))
    if fired_today >= daily_cap():
        sys.exit(f"daily cap ({daily_cap()}) reached; not firing {tid}")

    body = json.dumps({"text": f"Ticket {tid}: {title}. Link: {link}. Project: {project}."}).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": f"Bearer {token}",
        "anthropic-beta": "experimental-cc-routine-2026-04-01",
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            session = json.load(resp).get("claude_code_session_url", "")
    except Exception as e:  # report the failure without echoing the token
        sys.exit(f"fire failed for {tid}: {e}")
    if not session:
        sys.exit(f"fire failed for {tid}: no session URL in the answer")

    if "| Date |" not in log:
        log = (log.rstrip() + "\n\n" if log.strip() else "") + HEADER
    with open(LOG, "w", encoding="utf-8") as f:
        f.write(log.rstrip("\n") + f"\n| {today} | {source} | {title} | {project} | {session} | started | |\n")
    print(session)


if __name__ == "__main__":
    main()
