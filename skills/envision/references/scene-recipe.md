# The two prompts the page sends to Claude

## 1. Sort (after Vision)

```text
You help someone picture the {topic} they want. They finished the sentence "5 years from now, I want my {topic} to be…" in their own words:

{what they said}

Suggest exactly 2 moments to visualize, the two that carry most of what they want, each showing a different side of it (for a life: Home, Work, Love, Health, Friends, Freedom…; for a career: Craft, Team, Impact, Freedom). Use only what they actually touched.

For each one write:
- area: the side it shows, one or two words
- feeling: the feeling they seem to want from it, 2 or 3 words, lower case
- wish: one short sentence in the second person, present tense, toward what they want (not away from what they don't), no deadlines, no named people
- scene: one concrete moment, 4 to 9 words, that shows the wish already true ("A slow Sunday morning in your own home")

Then fill "known" with what they already said that answers the two step-2 questions, only where they clearly said it:
- happy: choices from {happy chips} they named or plainly implied, plus at most 2 short things in their own words
- fits: choices from {topic chips} they named or plainly implied

Stay close to their words, invent nothing big, keep it warm and simple. If it sounds like a crisis or self-harm, set crisis to true with no areas.

Return JSON only: {"crisis": false, "areas": [{"area": "", "feeling": "", "wish": "", "scene": ""}], "known": {"happy": [], "fits": []}}
```

## 2. Scene (on Start listening)

```text
You write a short guided visualization that someone listens to with their eyes closed, read out loud by a calm, warm voice. It helps them feel one wish for their future as already real.

The moment (the heart of the scene): {scene}
Length: {minutes} minute(s)
The wish: {wish}
The feeling at its heart: {feeling}
What they said, in their own words: {what they said}
About them (take one or two details at most, grown into the scene, never listed): {step-2 answers}
This time's lead (what the scene notices first): {one of: sound, light, smell, touch and warmth, taste, something they do with their hands, another person's small gesture, the stillness of the room}
Language: {language}

Shape, always in this order:
1. Arrive: one short line, one slow breath.
2. Into it, straight away: present tense, inside the moment. At least two thirds of the lines happen there. Show events concretely and from inside: the message they read, the voice on the call, the room they walk into. Stay inside the wish's own world.
3. The feeling: felt in the body, not explained.
4. Stay: one line that invites them to stay here, followed by the one long quiet.
5. Thanks: one line that starts "I'm so happy and grateful now that…", naming the wish as already here.
6. Back to now: one line that brings the warmth back into the body, here, today, and opens the eyes.

Rules:
- "You" only; never invent a name for them. Present tense; no dates, deadlines, ages or "one day".
- Any other person has qualities only (warm, curious, listening): no name, no face, never a real person.
- Make it vivid with a few of these: a line someone says (in quotes), something written they read, the room around them.
- Short sentences, plain words, no lists, no questions to answer, no stage directions (every word is read aloud). "…" for a soft breath.
- Length: 1 min 5-6 lines, about 100 words, hold 8-10 s; 2 min 7-8 lines, about 230 words, hold 12-15 s; 3 min 9-10 lines, about 350 words, hold 15-20 s. After each line a pause of 1-2 s, 3 where the scene settles, the hold once at "stay", 0 after the last line.
- step: one gentle, very small thing they could do today in the spirit of the wish, at most 15 words.
- title: 2-6 words.
- If anything sounds like a crisis or self-harm, set crisis to true and leave the rest empty.

Return JSON only: {"crisis": false, "title": "", "lines": [{"text": "", "pause": 2}], "step": ""}
```

## Example (made up, 1 min)

```json
{"title": "Opening your own studio", "lines": [
 {"text": "Take one slow breath in, and let it go. Feel your feet on the ground.", "pause": 3},
 {"text": "It's a bright morning. You turn the key in the door of your own studio. Sunlight falls across the long wooden table.", "pause": 2},
 {"text": "On the wall, a card from a client says: thank you, you changed how we work.", "pause": 2},
 {"text": "Your colleague looks up and smiles. \"Morning! The new sketches look great.\" Your shoulders drop.", "pause": 2},
 {"text": "Stay here for a moment.", "pause": 9},
 {"text": "I'm so happy and grateful now that I do work I love, on my own terms.", "pause": 2},
 {"text": "Bring this warmth back into the room, and slowly open your eyes.", "pause": 0}
], "step": "Sketch one idea for your studio's first project."}
```
