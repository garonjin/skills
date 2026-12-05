# The look

The reference is a calm, mostly grey board where colour always means something. Match `reference/board.html` and the pictures in `reference/shots/`.

## Rules

- **Tokens only** (`reference/tokens.css`). No hex values in components. Light and dark both come from the same tokens.
- **Colour has one job each:** green = money in, savings, done. Amber = tax and warnings. Red = a real problem or "Urgent". Spending is grey (business darker, personal lighter), because spending is normal life, not an alarm. Blue only for count badges.
- **Font:** Geist (Google Fonts), tabular numbers for every amount. Four sizes: hero figure 40px, card figure 30px, body 14px, small 12.5px.
- **Cards:** 1px border, 14px radius, no shadows. Tiles inside a card: muted background, 10px radius, no border.
- **Money:** whole units everywhere (€2,460), formatted with the browser's number formatting (so lists show "-€62" for money out and a green "+€1,360" for money in); "€7.4k" on chart axes; the true minus sign "−" only in the small sums on the Free to spend card.
- **Charts:** bars with a thin total line and dots, labels above bars on desktop, every second month label on phones, the chosen month shaded behind its bar. Hover shows the exact amount.
- **One word per idea, everywhere:** "Free to spend", "Tax reserve", "Savings pot", "Recurring bills", "To check", "Usual month". Don't rename them per screen.
- **Phone (390px):** cards stack in one column, the tabs stay on one row, nothing wider than the screen.

## The compare loop

1. Build one screen.
2. `node scripts/shoot.js <your board's URL or file> my-shots`. The script opens `#overview`, `#tax`, `#income` and `#spending`, so give each screen that hash route (or adapt the script to your routes).
3. Open your picture and the reference one side by side (`reference/shots/<screen>-<desk|phone>-<light|dark>.png`). List every difference in layout, spacing, colour, words and order, fix them, shoot again.
4. Move on only when the differences left are the data itself.
