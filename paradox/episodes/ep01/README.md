# EP01 — "That's Gonna Be Extra"

Cast: **Otis** and **Del** (the only characters with approved v2 sheets so far).
Setting: Gas-N-Go-Away, 3 a.m. The giant eye in the sky blinks; Otis is sure reality reset. Del remembers too, and she sells old Tuesdays.

## Files
| File | What |
|---|---|
| `ep01_clean.mp4` | Finished picture, 1080×1920, 24 fps, **no audio** → import into CapCut, add voices/music/SFX |
| `ep01_guide_with_subtitles.mp4` | Same with speaker-coloured subtitles burned in, as a guide for recording the lines |
| `ep01_dialogue.srt` | Subtitles with exact timing (CapCut: Text → Import captions) |
| `ep01_script_and_cues.md` | Full dialogue with timecodes + sound-effect cue list |
| `tools/` | Generator: `episode.py` (shot list + dialogue), `bg.py` (backgrounds), `chars.py` (character parts + blinks), `render.py` |

## How it is animated
Cut-out animation from the v2 sheets (cut out → 4× upscaled with Real-ESRGAN anime): expression swaps per shot, automatic blinks,
head bob while a character speaks, breathing, camera push-ins, shake/glitch/flash effects, slide-in walk.

**Limits (honest):** no lip-sync (no mouth shapes exist yet), no real walk cycles, backgrounds are drawn in code (flatter than the poster's painted look).
Fix path: mouth-shape set (9 visemes) + painted backgrounds once image credits are available.

## Re-render
```
python3 tools/extract.py ../../sheets/v2/otis_4.jpg build/raw/otis   # once per sheet
python3 tools/upscale.py RealESRGAN_x4plus_anime_6B.pth "build/raw/*.png" build/parts
python3 tools/render.py            # needs: pillow numpy scipy torch spandrel, ffmpeg with libass
```
