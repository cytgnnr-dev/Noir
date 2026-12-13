# THE PARADOX — Series Development

Original 2D adult animated sci-fi comedy. Vertical shorts (9:16, 60–90 s), English.

> *Somewhere between reality and chaos.*

## Status

| Step | Deliverable | Status |
|---|---|---|
| 1 | Reference analysis | ✅ `bible/01-reference-analysis.md` |
| 2 | Style bible | ✅ `bible/02-style-bible.md` |
| 3 | Five original characters | ✅ `bible/03-characters.md` + `canon/characters/*.json` |
| 4 | Character reference sheets | 🟡 AI concept sheets v1 in `sheets/` (review: `sheets/REVIEW-v1.md`) — **need approval + cleanup** |
| 5 | Locations / world | ✅ written (`bible/04-world.md`), 🔲 artwork |
| 6 | Reusable scene & animation assets (rigs, BGs) | 🔲 |
| 7 | Automated episode pipeline | 📝 designed (`bible/06-production-pipeline.md`), 🔲 not built |

Story/tone rules and episode seeds: `bible/05-story-bible.md`.

## Canon rules

- `canon/` is the single source of truth. Docs explain, JSON decides.
- A character design changes only by an explicit canon update (new version + changelog), never per episode.
- AI concept images are **references**, not canon, until approved and frozen.
