# 02 — STYLE BIBLE: THE PARADOX

One sentence: **"A dead-end suburb drawn like a cheap TV cartoon, lit like a horror film, where the impossible is just weather."**

---

## 1. Medium & rendering

- 2D digital, hand-drawn look. Characters: outline + flat fill + one hard cel shadow. No gradients, no soft airbrush, no rim glows on characters (exception: scene light colour from sci-fi sources, §6).
- Backgrounds: same outline language, but more texture (subtle dry-brush grain at 5–10 % opacity), more detail, atmospheric falloff.
- Forbidden: 3D/Pixar shading, anime eyes/hair/speed lines, glossy vector "corporate flat" art, Roblox/blocky bodies, photobashing, lens flares, chromatic aberration.

## 2. Line

| Element | Colour | Weight @ 1080×1920 |
|---|---|---|
| Character outer contour | `#1B1514` (warm near-black) | 4 px, swelling to 5 px on curves/weight-bearing sides |
| Character interior lines (folds, hair strands, nose, lids) | `#1B1514` | 2 px |
| Background props, foreground | `#1E1A22` | 3 px |
| Background far plane | coloured line (darkened fill colour), | 1.5–2 px |
| Sci-fi objects | coloured line, never black (e.g. fold edges in `#B8F25C`) | 3 px |

Lines have **slight wobble** (organic, not ruler-straight) and taper at open ends. Corners are slightly rounded. Never perfect circles — heads, eyes and pupils are always a little off-round.

## 3. Master palette

### Environment — "Gravel Bend at Night" (default look, ~70 % of scenes)
| Token | Hex | Use |
|---|---|---|
| `night.sky.top` | `#1C2233` | Upper sky |
| `night.sky.low` | `#2E2A45` | Horizon band |
| `night.cloud` | `#4E4156` | Clouds, smoke |
| `night.cloud.lit` | `#6E5675` | Clouds near light sources |
| `night.house` | `#3A3F52` | House siding, shadowed walls |
| `night.foliage` | `#23302E` | Trees, hedges |
| `warm.window` | `#F2B45A` | Lit windows, street lamps |
| `warm.window.core` | `#FFE1A1` | Lamp hotspots |

### Environment — "Gravel Bend by Day" (~30 %)
| Token | Hex | Use |
|---|---|---|
| `day.sky` | `#9FB6C7` | Washed-out overcast sky (never bright blue) |
| `day.siding` | `#C7B9A1` | Faded beige houses |
| `day.lawn` | `#8E9A5C` | Dry, yellowed grass |
| `day.asphalt` | `#6B6870` | Roads |

### Sci-fi accents (max. 2 per shot)
| Token | Hex | Meaning |
|---|---|---|
| `fold.green` | `#B8F25C` | **The Fold** — reality creasing (main signature) |
| `fold.green.deep` | `#5FAE3A` | Fold shadow side |
| `rift.violet` | `#B866D6` | Other-dimension light, the Doors |
| `rift.violet.hot` | `#F0A6D0` | Rift core |
| `watcher.bone` | `#D9D2C3` | The Watcher (eye-moon) |
| `alarm.orange` | `#FF7A2E` | Danger, Vern's equipment, warning signs |

### Skin tones (fill / shadow)
| Token | Fill | Shadow |
|---|---|---|
| `skin.a` | `#E8C4A0` | `#C89B7A` |
| `skin.b` | `#C9946A` | `#A2714F` |
| `skin.c` | `#8A5A3C` | `#6B422A` |
| `skin.d` | `#F0D3B8` | `#D3AE90` |

**Shadow rule:** every shadow = fill colour shifted toward `#3B2D55` (violet) at night, toward `#7A5A3A` (umber) by day. Never shade with grey or black.

## 4. Face construction — "The Paradox Face"

This is what makes characters recognisably *ours* and **not** a copy of another show.

- **Eyes:** almond/lemon shaped, slightly taller than wide, **never round**. Sclera off-white `#F4EFE4`. Pupil is a **short vertical oval** (not a dot), ~30 % of eye height, with **one small square highlight** top-right. Upper lid is a **thick 4 px line that overshoots** the eye on the outer corner as a small flick. Default lid position: **55 % closed** ("unimpressed"). Lower lid line only on tired/old characters.
- **Asymmetry:** every main character has **one fixed asymmetry** (listed in their sheet), e.g. one eye 10 % bigger, a crooked nose, a lopsided mouth corner. It never flips sides.
- **Noses:** each character a different geometric primitive (wedge, bulb, hook, triangle, button). Drawn with outline only, no fill change.
- **Mouths:** small at rest (narrower than the eye-to-eye distance), become **very** large when shouting/laughing — mouth interior `#3A1E24`, tongue `#B5586A`, teeth one flat off-white shape, never individual teeth (except Beans' gap).
- **Ears:** simple C-shapes, placed low (bottom aligned with mouth).
- **Eyebrows:** separate floating strokes, carry most of the acting.

## 5. Body construction

- Head height = 1/5 of body (adults), 1/4.5 for the short characters.
- Long necks, sloped narrow shoulders, long forearms, **hands 10–15 % oversized**, 4 fingers (3 + thumb).
- Simple shape language per character (see 03-characters) — every character must be identifiable **as a black silhouette at 120 px height**.
- Clothing: big simple shapes, max. 2–3 fold lines per garment, one logo/pattern max.

## 6. Lighting

- Two-light system: **ambient** (sets the shadow tint: violet at night, umber by day) + **key** (one dominant coloured source: warm window, green fold, violet rift, cold Watcher-light).
- Key light colours the shadow side of characters with a thin **rim stripe** (2–3 px) in the key colour — the only exception to "no glows".
- Weird light sources must visibly light the ordinary world (green on fences, violet on roofs). That contrast is the show's look.

## 7. Animation feel

- "Limited TV animation": holds on 2s and 3s for dialogue, smooth on 1s only for big physical comedy.
- Acting through **head tilts, eyebrows, lid position and hand gestures**, not full-body motion.
- Blinks: 2-frame close, 1 hold, 2-frame open; random 2–6 s.
- Comedy beats use **hard holds** (a 12–24 frame freeze on a deadpan face) and **smash cuts**.
- Mouth: 9 visemes (A, B, C, D, E, F, G, H, X — Rhubarb set) per head angle.

## 8. Vertical framing (9:16, 1080×1920)

- Safe area: top 220 px and bottom 420 px are covered by platform UI → no faces or subtitles there. Subtitles sit at y ≈ 1250–1450.
- Default shot: **medium close-up, one character**, eyes at upper third (y ≈ 640).
- Two-shot: characters **stacked diagonally** (one closer/lower, one further/higher), not side-by-side.
- The upper 25 % of the frame is the "weird zone": sky, Watcher, floating objects — the gag often lives there while characters ignore it.
- Establishing shots: tall vertical pans (tilt-down from sky weirdness to street).

## 9. Do / Don't checklist (for every frame)

- [ ] Outline warm near-black, wobbly, weighted?
- [ ] Exactly one shadow tone, tinted (not grey)?
- [ ] Eyes almond + vertical-oval pupil + overshooting lid?
- [ ] Character matches canon sheet (outfit, colours, asymmetry side)?
- [ ] Max. 2 sci-fi accent colours in shot?
- [ ] Ordinary setting + one impossible element?
- [ ] Faces and text inside 9:16 safe area?
- [ ] No anime, no 3D, no lab coats, no swirl portals, no dot-pupil round eyes.
