# BITCH OF CONTENT — The TikTok Growth Guide

- `BITCH_OF_CONTENT.pdf` — finished ebook (A4, 50 pages)
- `BITCH_OF_CONTENT_TikTok_Cover_1080x1920.png` — promo image for TikTok (9:16)

## Rebuild
```
cd src
python3 build.py && node render.cjs book.html ../BITCH_OF_CONTENT.pdf
```
Requires Python 3 and Node with Playwright (Chromium). Fonts: Bodoni Moda, Anton, Inter (SIL OFL, licences in `src/fonts/`).

## Test website
`website/index.html` – single-file landing page (test only, no real checkout).
Rebuild: `python3 website/build_site.py website/cover.jpg` (reads quiz + captions from `src/part1.py` / `src/part4.py`, fills `website/template.html`).
