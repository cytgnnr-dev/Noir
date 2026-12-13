# 06 — Production Pipeline (design)

Status: **design only.** Built after the visual identity (sheets, rigs, backgrounds) is approved.

## 1. The key decision: rig-based, not frame-by-frame AI generation

Requirement: *a character must look identical in every shot.*
Current image/video generators (incl. those with reference images) **cannot guarantee that** — faces, hair, colours and outfit details drift from shot to shot, and errors accumulate across an episode. A whole AI-generated episode will look like "a collection of unrelated AI cartoon videos", which is exactly what we must avoid.

Therefore:

- **AI is used once, upstream**, to help design characters and backgrounds. Every asset is then **cleaned up / redrawn by hand (or vectorised and corrected) and frozen** as canon.
- **Episodes are animated from those frozen assets** using a cut-out rig (layered parts: head turns, eyes, lids, brows, 9 mouth visemes, arm/hand poses, bodies), like professional TV cut-out pipelines (Toon Boom Harmony / Moho / Spine style).
- Consistency is then **guaranteed by construction**: a character can only be built from approved parts.

AI video generation may later be used for *isolated* FX shots (rift clouds, debris, Fold effects) where drift doesn't matter.

## 2. Architecture

```
idea / seed
  │
  ▼
[1] WRITER      Claude API → script.json (beats, shots, dialogue, actions)
  │             + critic pass (banned phrases, word count, "could another char say this?")
  ▼
[2] HUMAN GATE  approve / edit script            (optional, recommended)
  ▼
[3] VOICE       ElevenLabs TTS, one fixed voice_id per character → line WAVs
  │             + timestamps (word level) for subtitles & timing
  ▼
[4] LIP-SYNC    Rhubarb Lip Sync → viseme track per line (A–H, X)
  ▼
[5] LAYOUT      script.json + audio durations → timeline.json
  │             (shot list, camera, character poses/expressions per beat)
  ▼
[6] RENDER      Renderer (Remotion/React or Python+Skia) composes:
  │             background layers + character rigs + visemes + blinks
  │             + camera moves + FX overlays  → 1080×1920 @ 24 fps
  ▼
[7] AUDIO MIX   dialogue + SFX library + music bed (ducked under dialogue), −14 LUFS
  ▼
[8] SUBTITLES   from word timestamps, burned in, safe area, max 2 lines, word highlight
  ▼
[9] QC          automated checks + human review → MP4 (H.264, 1080×1920)
```

## 3. `script.json` schema (draft)

```json
{
  "id": "ep001",
  "title": "Late Fees",
  "logline": "…",
  "shots": [
    {
      "shot": 1,
      "location": "L07_library",
      "bg_variant": "night",
      "framing": "MCU",
      "characters": [
        {"id": "otis", "pose": "stand_hold_book", "angle": "3q_left", "expression": "deadpan"}
      ],
      "camera": {"move": "push_in", "amount": 0.08},
      "fx": ["watcher_skylight"],
      "lines": [
        {"char": "otis", "text": "This is four hundred years overdue.", "delivery": "flat, tired"}
      ],
      "sfx": ["page_flip"],
      "hold_after": 0.6
    }
  ],
  "music": "mus_night_drone_01"
}
```
Every `id`, `pose`, `expression`, `location`, `fx`, `sfx`, `music` must exist in the asset registry — the writer can only use what exists. That is the second consistency guarantee.

## 4. Asset registry (what has to be built before episode 1)

Per character:
- Head: 5 angles (front, ¾ L, profile L, ¾ back, back); right side = mirrored **only where the asymmetry allows** (asymmetric features are redrawn, not mirrored).
- Eyes: open / 55 % lid (default) / closed / wide / squint; pupils as separate layer (8 directions).
- Brows: 8 shapes (neutral, raised, one-up, angry, sad, worried, smug, shocked).
- Mouths: 9 visemes × 3 head angles + 6 expression mouths (smile, grin, frown, scream, smirk, grimace).
- Bodies: 8–10 key poses (stand, stand arms crossed, point, shrug, sit, walk cycle 8 frames, run cycle 6 frames, character-specific signature pose).
- Hands: 10 shapes (open, fist, point, hold, thumb, phone…).

Per location: wide / medium / reverse, vertical 1080×1920 (+20 % bleed for camera moves), layered (sky, far, mid, near, foreground), night + day where needed.

FX: Fold crease, rift door, Watcher, abduction beam, debris float, glitch transition, smash-cut flash.

Audio: 5 character voices (fixed voice IDs + settings), SFX library (~80), 6–10 music beds (original/licensed), bleep.

## 5. Automated QC

- Every shot references only registered assets (schema validation).
- Dialogue: word count ≤ 170, banned-phrase list, max 3 speakers.
- Timing: total 60–90 s; no line > 6 s without a cut or reaction.
- Subtitles inside safe area; no overlap with faces (face bbox known from rig).
- Audio: loudness −14 LUFS integrated, true peak ≤ −1 dBTP.

## 6. Tooling choices (proposed)

| Step | Tool | Why |
|---|---|---|
| Writing | Claude API (latest model) | structured JSON output, critic loop |
| Voices | ElevenLabs (connected) | consistent voice IDs, word timestamps |
| Lip-sync | Rhubarb Lip Sync (open source) | deterministic visemes |
| Rig / assets | Layered PNG/SVG from Krita/Clip Studio/Illustrator; optional Moho/Toon Boom | hand-quality lines |
| Render | Remotion (React → MP4) | code-driven, versionable, deterministic |
| Mix / encode | ffmpeg | standard |

## 7. Honest limits

- The **one-time asset build** (rig parts, backgrounds) is the bulk of the work and needs art cleanup by a human (or many correction rounds). AI concept images are a starting point, not final assets.
- Lip-sync and cut-out animation will look like TV limited animation (that's the style), not feature-film full animation.
- Fully hands-off episodes are possible technically; a human approval gate at script and final-cut stage is strongly recommended for quality.
