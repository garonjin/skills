# Skills from enjinn.tech

Free skills for your AI (Claude Code, Codex, Cursor or any agent that reads `SKILL.md`). Each folder under `skills/` is one skill: the instructions, plus reference designs, demo data and scripts, so your AI rebuilds the same thing you saw in the video instead of improvising it.

| Skill | What your AI builds | How-to |
|---|---|---|
| [finance-board](skills/finance-board/) | A private finance board: bank data in, every payment sorted, free to spend, tax set-aside, spending, income and a weekly check | enjinn.tech/howto |
| [envision](skills/envision/) | A calm page in your own Claude: say the life you want in five years, pick a moment, hear it as a guided scene read aloud, kept to listen again. The ready app: enjinn.tech/envision | enjinn.tech/howto/hear-your-life-5-years-from-now |
| [ticket-prework](skills/ticket-prework/) | Tickets researched before you wake up: a morning routine picks the requests, one session per ticket investigates read-only, recommends, plans and waits for your go, then drafts the client comment and logs the time | enjinn.tech/howto |

## Install

```bash
npx skills add garonjin/skills --skill envision
npx skills add garonjin/skills --skill finance-board
npx skills add garonjin/skills --skill ticket-prework
```

Or copy the folder into your project's `.claude/skills/` (or your agent's skills folder), or paste `SKILL.md` into a chat and keep the folder next to it.

## Privacy

Everything here is demo data for made-up people and companies. The skills tell your AI to keep your own data in your own accounts.

## Licence

Code (`.py`, `.js`, `.html`, `.css`): MIT, see `LICENSE`. Text and pictures: CC BY 4.0, see `LICENSE-CONTENT`. Made by Jin, enjinn.tech.
