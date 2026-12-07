# The page

## Look

- Light only, lots of white space, a soft background glow (pale blue with a warm amber centre), one calm blue accent for the main button and picked chips.
- A serif for headings and the scene's lines (like Newsreader), a clean sans for everything else (like Geist or Inter).
- Rounded chips, rounded cards, a white text box with the mic and a round send arrow inside it.
- Phone first: one column, tap targets at least 44 px, no sideways scroll. On a wide screen, the same content centred, about 640 px wide (the two moment cards may sit side by side).
- The player: the current line large and centred, a round play/pause button, a thin progress bar with the time and "Skip intro", a slow breathing glow during the long quiet (in 4 s, out 6 s).

## Step 2 questions

"What makes you happy?" chips: Time with people I love · Being in nature · Slow mornings · Making things · Music · Good food · Moving my body · Travel · + Your own

The second question, by topic:

| Topic | Question | Chips |
|---|---|---|
| life | What would make that life feel right? | Calm · Freedom · People close by · Purpose · Adventure · Feeling secure |
| relationship | What makes you feel loved? | Kind words · Time together · A helping hand · A hug · Little surprises · Being listened to |
| friendships | What makes a friendship feel good? | Laughing a lot · Deep talks · Doing things together · Showing up for each other · Easy, no effort |
| career | What would make you proud? | Finishing something hard · Helping people · Being recognised · Learning · Freedom with my time · Earning well |
| home | What makes a place feel like home? | Light · Quiet · Plants · People over · Tidy and simple · Cozy |
| health | What does feeling well mean to you? | Energy · Strength · Sleeping well · A calm mind · No pain · Moving freely |

Answers are kept per topic, so the next visit starts prefilled.

## Saved data (personal storage, one key each)

| Key | Holds |
|---|---|
| `said` | the last Vision answer per topic |
| `you` | the step-2 answers per topic |
| `settings` | language, voice speed, last length |
| `scenes` | list of {id, date, topic, title, moment, minutes, lines, step} |

## Phones

- Start speech inside the Start listening or ▶ tap (iPhone blocks sound started later).
- Some phones keep web speech quiet on silent mode: if nothing is heard, show "No sound? Turn the ringer on or use headphones."
- Long text can stop on some browsers: speak one line per utterance, never the whole scene at once.

## A nicer voice (optional)

The built-in voice is free and fine to start. For a warmer voice:
1. Check first that the page may call outside services; if the artifact can't reach them, stay on the built-in voice.
2. Get a free API key from Google AI Studio (aistudio.google.com) and paste it into the page's Settings, never into the chat.
3. The page keeps the key in this device's storage only and calls Gemini text-to-speech once per line (a calm voice, slow pace), falling back to the built-in voice if a call fails.
