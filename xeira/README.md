# THE XEIRA METHOD

- `THE_XEIRA_METHOD.pdf` — finished ebook (A4, 67 pages)
- `XEIRA_TikTok_Cover_1080x1920.png` — promo image for TikTok (9:16)

## Rebuild
```
cd src
python3 build.py && node render.cjs book.html ../THE_XEIRA_METHOD.pdf
pdftoppm -r 200 -png -f 1 -l 1 -singlefile ../THE_XEIRA_METHOD.pdf cover_page
node promo.cjs promo.html ../XEIRA_TikTok_Cover_1080x1920.png
```
Requires Python 3 and Node with Playwright (Chromium). Fonts: Cormorant Garamond and Inter (SIL OFL, see `src/fonts/OFL.txt`).
