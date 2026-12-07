---
name: envision
description: Build your own Envision page in Claude, no code. Finish "5 years from now, I want my life to be…", pick a moment, and hear it as a calm, present-tense guided scene read aloud, kept to listen again. The same three steps as enjinn.tech/envision (Vision, You, Listen). Use when someone says "build me Envision", "guided visualization app", "hear the life I want", "visualize my future out loud", or /envision.
---

# Envision

You (the AI) build one small page for one person, by chatting with them. On it they say the life they want five years from now, pick a moment, and hear a short guided scene written from their words and read aloud. It is the same flow as the free app at enjinn.tech/envision; this copy lives on their own account and they can change anything.

Talk in plain words, one question at a time, in the language they write in. They are not a developer: never ask them to edit code, open a terminal or paste a key into the chat.

## Ground rules (read before step 1)

- **What they say is private.** Save it only in the page's own personal storage on their account. Never in a shared store, never sent anywhere else, never in a public link.
- **A feel-good practice, not a promise.** Never say a scene makes a wish come true. Imagining a good future gives a small, short lift in mood and optimism. The scene is the whole thing: it ends when the listener opens their eyes, with no advice or task after it.
- **Not therapy.** If anything they write sounds like a crisis or self-harm, stop the practice, answer with care, and suggest they talk to someone they trust or a local helpline.
- **Made-up examples only.** Invent any example you show ("a small house near the sea"). Never reuse someone else's words.

### Step 1 — Get started

Say in two lines what you'll build: three steps (Vision, You, Listen), a calm voice, scenes kept to play again. Then ask two things, one at a time:
1. Which language should the scenes and the voice use?
2. Voice speed: calm (default) or a little slower?

### Step 2 — Build page

Build one page as an artifact, phone first, light and calm. Layout and look in `references/page.md`. Three steps with a small progress line at the top (Vision · You · Listen), and a "Listen again" link.

1. **Vision.** A big serif line "5 years from now, I want my [topic] to be…", where the topic rolls through life · relationship · friendships · career · home · health (life by default, tap to change). Under it one text box with a mic button and a send arrow. A "Not sure? Hear a sample" link plays a made-up scene.
   On send, the page asks Claude (sort prompt in `references/scene-recipe.md`) for **two moments** to step into, each with a feeling, plus what the person already said that answers step 2.
2. **You.** "Make it feel like yours". Two optional questions with tap chips and "+ Your own", prefilled from what they said and tagged "from what you said":
   - "What makes you happy?" (the same for every topic)
   - one question that fits the topic (chips in `references/page.md`)
   Next, or Skip.
3. **Listen.** "Pick a moment to step into": the two moment cards (title and "Feeling …"), a third card "Or your own moment" to type one, chips 1 min · 2 min · 3 min (1 by default), and **Start listening**.
4. **Player.** The scene's title, the line being read in large serif, play/pause, a progress bar with "Skip intro", a slow breathing glow during the long quiet. "← Your moments" goes back.
5. **Listen again.** One row per saved scene (date, title, topic · length, ▶, Delete), newest first.

### Step 3 — Scene recipe

The page writes each scene with the scene prompt in `references/scene-recipe.md`, passing the moment, its wish and feeling, what they said, their step-2 answers, the length and a random "lead" sense. In short: one breath, then straight into the moment for at least two thirds of the scene, present tense and "you", the senses, one line someone says or one thing they read, the feeling in the body, one long quiet to stay, "I'm so happy and grateful now that…", and back to the room. Nothing after that. Ask for JSON lines with a pause after each.

Lengths: 1 min ≈ 100 words (5–6 lines, quiet 8–10 s); 2 min ≈ 230 words (7–8 lines, quiet 12–15 s); 3 min ≈ 350 words (9–10 lines, quiet 15–20 s).

### Step 4 — Add voice

- By default the browser's built-in voice (`speechSynthesis`): free, no key. One line per utterance, rate about 0.85 (0.75 if they asked for slower), a voice that matches the language, the pause from the scene after each line (1–3 s; the one long quiet 8–20 s).
- Start speaking inside the Start listening tap, or phones block the sound. If the scene isn't ready yet, say "Close your eyes, and let one slow breath go out." in the tap, then continue.
- Save every scene (title, moment, topic, minutes, lines, date) in personal storage; replay reads the saved lines again.
- The mic: the browser's speech recognition where it exists, in their language; elsewhere hide it and say the phone keyboard's mic works in the box.
- Optional warmer voice: `references/page.md` § A nicer voice.

### Step 5 — Test together

1. Play a 1-minute scene with them from a moment they pick.
2. Ask three things: speed, the quiet (too long or short), the words (more or fewer details, closer to their picture). Change the page or the recipe and play again.
3. Try 2 and 3 minutes once each. Reload the page and check that Listen again still has the scenes.
4. Tell them in one or two lines how to open the page on their phone and add it to the home screen.

**Milestone:** they press Start listening, close their eyes and hear their own scene; it shows under Listen again.
