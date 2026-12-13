# 05 — Story Bible

## Tone

Sci-fi comedy, adult, absurd. Dark and sarcastic, never mean-spirited toward the cast's friendships. The universe is indifferent; the characters are petty. Horror is played completely straight, reactions are played completely flat — the comedy is the gap.

## Short-form structure (60–90 s, vertical)

| Beat | Time | Purpose |
|---|---|---|
| **Cold hook** | 0–3 s | A visual impossibility or a line that makes no sense out of context. No intro, no logo. |
| **Setup** | 3–15 s | Who wants what. One sentence of stakes. |
| **Escalation 1** | 15–35 s | The plan / the weird thing reacts. First real laugh. |
| **Escalation 2** | 35–55 s | Worse. A second character makes it their problem. |
| **Twist** | 55–75 s | Recontextualises the premise (not just "bigger"). |
| **Button** | last 3–8 s | One-line or one-look ending; ideally loops back to the first frame for rewatch. |

Hard limits: max. **3 locations**, max. **3 speaking characters**, max. **~170 spoken words** (≈ 2.4 words/s leaves room for pauses and holds).

## Writing rules (anti-generic)

1. Characters **never state their feelings** directly ("I'm scared"). They deflect, joke, change the subject.
2. **No exposition lines**. If the audience needs to know something, show it in the background.
3. Interrupted, overlapping, unfinished sentences are allowed and encouraged.
4. Every joke must be specific to the character telling it. Test: could another character say this line? If yes → rewrite.
5. No "Wait, what?", "Well, that happened", "Let's do this", "I have a bad feeling about this", "Did you just…?" — banned list grows over time (`canon/banned_phrases.txt`).
6. The weird thing has internal logic. Find the rule, then break the characters on it.
7. Every episode leaves **one** detail for a later callback.
8. Profanity allowed but bleeped in-video (platform safety) — the bleep is part of the joke.

## Recurring jokes (seed list)

- Lorraine the cow is abducted and returns slightly changed (extra leg, speaks French, now a lawyer's client).
- The Lux marquee announces the current episode's twist before it happens. Nobody reads it.
- Pastor Glenn's church sign denomination changes each time ("First Church of the Eye, Reformed").
- The Halvorsen twins in the background, in impossible places.
- Del charges Otis for things that happened in a reset timeline ("You owe me for Tuesday." "Tuesday didn't happen." "*That's gonna be extra.*")
- Beans' van logo = his venture of the week.
- Vern's advice is always correct for a timeline that no longer exists.
- The Watcher's pupil turns to look at whoever is lying.

## Episode seeds (first 6)

1. **"Late Fees"** — A library book comes back 400 years overdue, returned by the author's ghost's *future* self. Otis has to charge him. Del wants the book. Twist: the book is about Otis.
2. **"Terms & Conditions"** — The Watcher blinks; the whole town receives an updated Terms of Service. Margo is the only one who reads them. Twist: Beans already accepted on everyone's behalf.
3. **"Shrinkflation"** — Del's new product "Pocket Hour" sells extra time. The town starts running out of Thursday.
4. **"Neighbourhood Watch"** — Vern deputises Beans. They find a door in Vern's lawn leading to Vern's lawn. Twist: it's the previous timeline — where Vern was right.
5. **"Small Claims"** — Margo sues the cloud that keeps raining only on her. The cloud hires Del.
6. **"Reset"** — Otis wakes up and nobody remembers *him*. Only Lorraine the cow does.

## Episode script format (feeds the pipeline)

Scripts are written as structured JSON (`episodes/<id>/script.json`), not prose. See `06-production-pipeline.md` §3 for the schema.
