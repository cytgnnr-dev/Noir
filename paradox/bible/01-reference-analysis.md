# 01 — Reference Analysis

Source: `reference/style-reference-poster.png` (1672×941, key art / poster composition).
The image defines the **visual language only**. None of its five figures are used as characters.

## What the reference actually does

| Area | Observation | Keep / Change |
|---|---|---|
| Linework | Dark brown-black outline (not pure #000), ~3–4 px at 1080p on figures, thinner (1–2 px) on interior folds, hair strands, background props. Line weight swells slightly at curves and corners. | **Keep.** |
| Colour fill | Flat fills, exactly **one** shadow tone per material (cel shade), hard-edged. Almost no gradients on characters. | **Keep.** |
| Highlights | Rare. Only on glasses, cans, wet surfaces. | **Keep.** |
| Faces | Large white sclera, heavy upper lid line, small dark pupils, lids half-closed on most characters → "bored / unimpressed" default. Small mouths, simple noses. | **Keep the attitude, change the construction** (see Style Bible §4 — the reference eye is too close to an existing show; our eye is built differently). |
| Proportions | Heads ~1/5–1/6 of body height, long necks, long forearms, narrow shoulders, slightly oversized hands. | **Keep.** |
| Backgrounds | Painterly but still outlined; more detail and texture than the characters; atmospheric perspective (darker/cooler further back), warm lit windows as focal accents. | **Keep.** |
| Palette | Night navy/teal-black sky, muted violet clouds, toxic green (title, UFO beam, energy), magenta-violet portal, warm orange windows/clock, muted tan skin tones. | **Keep** (formalised in Style Bible §3). |
| Sci-fi vs. normal | Ordinary suburb (power lines, wooden houses, chimneys) with impossible objects (eye moon, floating door + stairs, debris, UFO). The weird things are treated as background, not spectacle. | **Core principle of the show.** |
| Composition | Low-angle lineup, central hero framed by negative space, title top-left, tagline top-right. 16:9. | Our delivery is **9:16** → compositions must be rethought vertically (Style Bible §8). |

## Sampled colours (approximate, from the file)

| Name | Hex | Where |
|---|---|---|
| Title / beam green | `#73C959` | Logo, UFO beam |
| Portal violet | `#BE66C6` | Door portal |
| Portal hot core | `#E79BC2` | Portal centre |
| Sky navy | `#252B37` | Upper sky |
| Cloud violet | `#4E4156` / `#674F63` | Mid clouds |
| Mid skin tone | `#BA9D84` | Faces |
| Outline | `#161313`–`#2A1D16` | Linework |
| Warm window | `#B2814E` (lit area, darkened) | Windows, clock face |

## Risks identified

1. **Too close to an existing show.** The eye construction (round white + dot pupil + lid line), slack-jawed expressions and the overall palette read strongly as *Rick and Morty*. We keep the genre feel but change eye/mouth/nose construction, avoid lab coats, spiky light-blue hair, yellow tees, portal guns, green portal swirls as *the* signature effect. Our signature effect is a **fold** (paper-like creased geometry), not a swirl.
2. **AI drift.** Any generative model will drift on faces, outfits and colours between shots. The production system must therefore animate from **fixed, approved assets** (rig + palette), not regenerate characters per shot. See `06-production-pipeline.md`.
3. **Vertical format.** The poster's strengths (wide lineup) don't transfer to 9:16. Shots will be 1–2 characters, medium close-ups, vertical stacking of sky-weirdness above the characters.
