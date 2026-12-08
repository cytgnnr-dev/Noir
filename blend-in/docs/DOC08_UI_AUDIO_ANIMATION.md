# DOC08 - UI, Audio, Animation

Status: **Specified**. Not implemented, not tested. All UI is built with ScreenGuis, scale-based sizes, UIAspectRatioConstraint and a 16-px safe-area inset (mobile notches).

## 1. Visual language
- Font: Gotham SSm (Roblox built-in `Enum.Font.GothamSSm`) / BuilderSans for body.
- Colours: Survivor blue #2F80ED, Hunter red #E74C3C, progress orange #F2994A, neutral panel #1B1E24 at 85 % opacity, text #FFFFFF / #B8BDC4.
- Iconography: simple line icons (original). No third-party icon packs.

## 2. Screens

### 2.1 Lobby (20 s)
| Element | Position | Content |
|---|---|---|
| Round timer | top centre | "Next round in 00:20" + player count "9 / 12" (min 8) |
| Role chance | top right | "Hunter chance: 11 %" + opt-out toggle |
| Locker button | bottom left | opens cosmetic locker (lobby-only cosmetics) |
| How to play | bottom right | 4-card carousel (Blend, Objectives, Hide, Escape) |
| Currency | top left | coins + level bar |

### 2.2 Map vote (10 s)
Three cards (map art, name, floors, "Players liked: x %"), vote count bar on each, timer ring. Tie result banner "Random pick: GRAND HOTEL".

### 2.3 Role reveal (part of hiding phase start, 3 s overlay)
Full-screen card: "YOU ARE A SURVIVOR - Blend in. Complete objectives. Escape." or "YOU ARE THE HUNTER - Find them. Don't tag the innocent." Uses role colour.

### 2.4 Survivor HUD (Hiding, Main, Final)
| Element | Position | Behaviour |
|---|---|---|
| Phase + timer | top centre | "HIDING 0:30" / "MAIN 2:59" / "ESCAPE 0:45"; red pulse last 10 s |
| Escape progress bar | under timer | 0-100 %, segments = R; orange fill; tick animation on completion |
| Objective list | right side, collapsible | active objectives: name, room name, status icon (open / done); tap = waypoint arrow for 5 s (cooldown 15 s) |
| Suspicion meter | bottom centre above hotbar | eye icon with ring 0-100; ring turns red > 70; "EXPOSED" flash at 100 |
| Interaction prompt | world-space ProximityPrompt (custom style) | action name + hold ring |
| Disguise badge | bottom left | current role icon (STAFF, CHEF...) |
| Emote wheel | button bottom right (mobile) / key G | 8 local idle emotes allowed (wave, look at phone, stretch, check watch, sit on floor - only where NPCs do) |
| Sprint button | mobile bottom right | hold; shows suspicion warning tooltip first time |
| Event feed | top left | short lines: "Objective done: Reset the router", "A survivor was caught (7 left)", "EXITS OPEN" |
| Minigame panel | centre | per objective type (sequence, timing bar, dial, slider, keypad, rings) |

### 2.5 Hunter HUD
| Element | Position | Behaviour |
|---|---|---|
| Phase + timer, progress bar | top centre | same as survivor (Hunter sees progress) |
| Survivors left | top right | "Survivors: 8 / 10 - Escaped: 1" |
| Active objective names | right | names only, no locations; Loud pings appear as world icons for 3 s |
| Catch button | mobile bottom right (big) / left click | cooldown ring 1.5 s; locked state after 3 false tags |
| Search prompt | world prompt at hides | hold 2 s |
| Sprint Sense | button / key Q | cooldown 45 s ring |
| Cameras | console prompt in holding room; UI: 6 thumbnails + one large view, "LOOPED" static when MO06/HO06/MU06 active | |
| Hiding phase | full black overlay with "Survivors are hiding... 0:30" and ambience audio only | |

### 2.6 Spectator (caught survivors)
Free camera limited to the map bounds, or follow cam cycling living players; chat to spectators only; "You were caught by the Hunter in <room name>".

### 2.7 Final escape banner
Full-width banner "EXITS OPEN" with list of open exits (names like "Main entrance", "Loading dock") and arrows (survivors only); alarm audio.

### 2.8 Results (10 s)
Winner banner (SURVIVORS WIN / HUNTER WINS / DRAW), stats table (escaped, caught, objectives, false tags), coins/XP earned, "Play again" auto-countdown, report button.

### 2.9 Settings
Graphics quality override (Auto / Low / High), master/music/SFX volume, camera sensitivity, hunter opt-out, reduce flashing lights (disables strobe/alarm flashes), colour-blind mode (adds patterns to progress segments).

## 3. Audio

### 3.1 Mix structure (SoundGroups)
`Master > Music (-6 dB), Ambience (-10 dB), SFX (0 dB), UI (-4 dB), Voice-less announcements (0 dB)`. Ducking: alarms duck Ambience by 6 dB.

### 3.2 Per-map ambience
| Map | Bed | Spot sources |
|---|---|---|
| MEGA MALL | mall walla, light music | fountain, escalators, food court clatter, arcade, store music zones |
| GRAND HOTEL | lobby piano, soft walla | chandelier tinkle, ballroom music (HO07), pool water, kitchen, B1 machinery |
| THE MUSEUM | large-hall reverb walla | T-rex roar (60 s), space drone, science stations, gallery silence |

### 3.3 Gameplay SFX (all original, created in-house or from Roblox licensed library)
Footsteps per material (marble, carpet, tile, metal, wood, concrete), hide enter/exit, search, catch (stinger), false tag (crowd gasp), objective complete chime, loud objective sound (generator, gate, music), exit alarm, countdown ticks last 10 s, escape whoosh.

### 3.4 Music
Original short loops: lobby theme (90 s), tension layer that adds a percussion stem in the final phase. No licensed or copyrighted tracks.

## 4. Animation

### 4.1 Shared set (NPC and Survivor identical)
Walk, run (sprint), idle x3 variants, sit, eat (sitting), browse (hand reach), look (head tilt + point), read (book/phone), dance x3, work (generic hands), push cart, swim, lie down, wave, phone check, stretch.

### 4.2 Interaction animations
Hold-interaction loop (hands forward), valve turn, keypad type, carry box / fuse / painting / bag (upper body override), hide enter (crouch-in 1 s), hide exit, take uniform (2 s).

### 4.3 Hunter
Same base set. The Hunter wears a distinct dark long coat (fairness: Survivors must be able to recognise the threat). Extra: catch lunge (0.4 s), search (2 s), stunned (3 s), Sprint Sense pulse (VFX ring).

### 4.4 Rules
- All animations authored in-house (Animation Editor / Moon), uploaded to the group; IDs stored in `ReplicatedStorage/Assets/Animations`.
- Survivor emotes limited to the shared set; default Roblox emote menu disabled in rounds (`StarterGui:SetCoreGuiEnabled(EmotesMenu, false)`).

## 5. Consistency notes
- HUD shows room *names* (from `rooms.csv` Name column) for objectives; these must stay player-readable.
- Every Loud objective in DOC07 has a world icon for the Hunter and an event-feed line for everyone (accessibility: audio cue + visual).
