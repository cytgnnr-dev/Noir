# DOC01 - BLEND IN - Game Design Document

**Tagline:** *Everyone looks innocent.*
**Status of this document:** Designed + Specified. Nothing is implemented, nothing is tested (see `STATUS.md`).
**Platform:** Roblox (PC, mobile, console, tablet). **Players:** 8-12 per server (1 Hunter, 7-11 Survivors). **Session:** ~5 min per round.

---

## 1. Concept

BLEND IN is a social-deception hide-and-seek game. One **Hunter** searches a crowded public building for **Survivors** who look identical to the ~32 AI **NPCs** walking around. Survivors win by blending in, completing objectives and escaping. The Hunter wins by reading behaviour: who moves wrong, who stops too long, who goes where NPCs never go.

Pillars:
1. **Behaviour is the only tell.** Survivors use the same R15 bodies, outfits and animation set as NPCs. There are no nametags, no outlines and no audio cues unique to players (until the Survivor is Exposed, see 5.4).
2. **Every room tells you how to act.** Each area has its own NPC behaviour: eating in food courts, dancing in ballrooms, looking at exhibits in museums. Survivors who copy the local behaviour are safe.
3. **Pressure over time.** Objectives force Survivors to leave safe crowds; the final escape forces everyone to move at once.
4. **Readable, fair catches.** The Hunter must commit to a tag. Wrong tags cost time and create chaos that helps Survivors.

## 2. Target audience and comparable feel

- Roblox players aged 9-16 who enjoy hide-and-seek, murder-mystery and social-deduction games.
- Short rounds, instant rejoin, clear win/lose screens.
- Original setting and characters only. No third-party characters, brands, logos, music or artwork. All in-world brand names are invented for this game (e.g. THREADLINE, VOLTEDGE, SLICE ORBIT, HALCYON MUSEUM).

## 3. Roles

| Role | Count | Goal | Spawn |
|---|---|---|---|
| Hunter | 1 | Catch Survivors; prevent escape. Wins if fewer than half escape. Wears a distinct dark long coat (always recognisable). | Security room of the map (holding room). Screen blacked out and doors locked during the hiding phase. |
| Survivor | 7-11 | Complete objectives, escape. Team wins if more than half escape. | 12 spawn points per map, shuffled by the round seed. |
| NPC | 32 (24 on low-end servers, see DOC02 10) | Walk named routes, idle at interactables. Not controlled by players. | NPC spawn points (restrooms, staff rooms, reception). |

Hunter selection: random among players who did not hunt in the previous 2 rounds; players can opt out in settings (opt-out ignored if everyone opts out).

## 4. Round structure (timings are fixed)

| # | Phase | Duration | What happens |
|---|---|---|---|
| 1 | Lobby | 20 s | Players in lobby at (0, 1000, 0). Countdown starts at 8 players (min), skips to 5 s at 12 players. Cosmetic locker, tutorial board. |
| 2 | Map selection | 10 s | Vote between 3 maps (MEGA MALL, GRAND HOTEL, THE MUSEUM). Ties broken by random. Map is cloned from ServerStorage/Maps to Workspace at origin (0,0,0). Seed generated. |
| 3 | Hiding | 30 s | Survivors spawn and move; NPCs already walking. Hunter in holding room, screen black, cannot move out (door locked). Survivors see objective list. |
| 4 | Main | 180 s | Hunter released. Objectives active. Escape progress bar fills. If progress reaches 100 %, the main phase ends early. |
| 5 | Final escape | 45 s | Exits open. All 5 exits if progress = 100 %, otherwise 1 random exit. Alarm, lights flash, NPCs evacuate toward exits (crowd cover). |
| 6 | Results | 10 s (not part of the 5 phases asked; added for UI) | Win screen, stats, rewards. Then back to lobby. |

Total round time: 20 + 10 + 30 + 180 + 45 (+10) = 285-295 s.

## 5. Core mechanics

### 5.1 Movement (identical to NPCs)
- WalkSpeed 12 (NPC speed). Sprint 20 (hold Shift / mobile sprint button) - sprinting raises suspicion.
- JumpPower standard; jumping raises suspicion (NPCs never jump).
- No crouch. Sitting only on seats.

### 5.2 Blending actions
Survivors trigger the same idle actions NPCs use, via ProximityPrompts on interactables (Sit, Eat, Browse, Look, Read, Dance, Play, Order, Work, Swim, LieDown). Each action plays the identical animation the NPC uses.

### 5.3 Disguises (role props)
Uniform racks and prop pickups change the Survivor's outfit to an NPC role outfit:

| Role | Where | Effect |
|---|---|---|
| STAFF | Mall lockers (MALL_LOCK_UNIFORM_01) | Staff doors give no suspicion. |
| JANITOR | Mall janitor cart (push) | Staff doors free while pushing cart; speed 10. |
| CHEF | Hotel kitchen (HOT_F_UNIFORM) | Kitchen/pantry free. |
| HOUSEKEEPER | Hotel HK storage (HOT_O_UNIFORM) | Guest rooms and service areas free. |
| SPA_GUEST | Hotel spa robes (HOT_S_ROBES) | Spa and pool natural. |
| SWIMMER | Hotel pool towels (HOT_R_TOWELS) | Swim in pool without suspicion. |
| GUARD | Museum guard post (MUS_GUARD_UNIF) | Staff areas free; can walk guard routes. |
| DOCENT | Museum lockers (MUS_LCK_UNIF) | Staff areas free. |
| CONSERVATOR | Museum restoration (MUS_L_COAT) | Restoration, archives free. |

One disguise per Survivor at a time. Taking a disguise takes 2 s (visible animation). NPCs of the same role exist on each map, so a disguise is not a tell by itself.

### 5.4 Suspicion meter (Survivor only, server-tracked)
0-100, decays 4 per second when no suspicious action is happening.

| Action | Suspicion |
|---|---|
| Sprint | +12 / s |
| Jump | +15 each |
| In Staff area without matching disguise | +6 / s |
| In Restricted area (even with keycard) | +10 / s |
| Standing still > 12 s outside an idle action | +5 / s |
| Doing an objective | +3 / s |
| Bumping into the Hunter | +20 |

At 100 the Survivor is **Exposed** for 5 s: a faint red shimmer visible only to the Hunter, and the meter resets to 50. The Survivor sees their own meter (HUD), the Hunter does not.

### 5.5 Hiding spots
Interactable Hide objects (fitting rooms, lockers, crates, mascot, under beds, sauna, ball pit, linen carts, etc.). Entering takes 1 s, leaving 1 s. Max stay 45 s, then auto-exit (prevents stalling). A spot holds one Survivor; exception: locker banks (Mall, Hotel, Museum) expose 3 usable lockers each, so they hold up to 3. The Hunter can search a spot (2 s): if occupied, the Survivor is caught. Searching an empty spot costs the 2 s only. NPCs never use hiding spots, so hides are high-risk/high-reward.

### 5.6 Hunter tools
| Tool | Input | Rule |
|---|---|---|
| Catch | Click/tap target within 6 studs | Survivor: caught (becomes spectator). NPC: **false tag** - Hunter stunned 3 s, NPCs within 30 studs panic and scatter for 6 s. 3 false tags within 30 s lock Catch for 10 s. |
| Search hide | Hold E / button 2 s at a hide | See 5.5. |
| Cameras | Security console in the holding room | 6 fixed CCTV views per map. Disabled for 30 s by the CCTV objective. |
| Sprint Sense | Ability, cooldown 45 s | 1 s pulse: Survivors within 40 studs who sprinted in the last 3 s flash briefly. |
| Speed | WalkSpeed 14, sprint 22 (no suspicion) | Slightly faster than Survivors to keep pressure. |

### 5.7 Objectives and escape progress
- Each map has 12 objectives (see DOC07). Each round the seed activates **R + 2** of them, where R = 5 if S <= 8 else 6 (S = Survivors at round start).
- Each completed objective adds 100 / R % to the escape progress bar (capped at 100 %).
- Progress 100 % => main phase ends immediately, final phase opens **all 5 exits**.
- Main phase timer runs out with progress < 100 % => final phase opens **1 random exit**.

### 5.8 Winning
E = Survivors escaped, S = Survivors at round start.
- E > S/2: Survivors win. E < S/2: Hunter wins. E = S/2: Draw.
- Survivors still inside at the end of the final phase count as caught (trapped).
- Hunter disconnects: round void (no win/loss, rewards for time played).
- Survivor disconnects: removed from S if before main phase; counts as caught after.

## 6. Maps (summaries, full blueprints in DOC03-DOC05)

| Map | Footprint (building) | Floors | Theme | Exits |
|---|---|---|---|---|
| MEGA MALL | 320 x 260 studs | GF (Y0), UF (Y20), roof 40, skylight 48 | Two-level mall with atrium, food court, supermarket, cinema | K1-K5 |
| GRAND HOTEL | 240 x 160 studs | B1 (-16), GF (0, lobby to 40), F2 (24), F3 (40), F4 (56), roof 72 | Luxury hotel with lobby, ballroom, pool, spa, guest floors | V1-V5 |
| THE MUSEUM | 300 x 220 studs | B1 (-16), GF (0, halls to 40, rotunda 64), UF (24), roof 40 | Natural history + science + art museum | Q1-Q5 |

## 7. Progression and rewards
- Coins per round: +20 participation, +30 win, +10 per objective, +25 per escape; Hunter +20 per catch, +40 win.
- XP levels unlock cosmetic emote variants and lobby items. **Cosmetics never appear in a round** (all players must look like NPCs); they show only in the lobby and on the results screen.
- No paid advantage. Optional purchases: lobby cosmetics, results-screen poses (all non-gameplay).

## 8. Social and safety
- Text chat limited to lobby and results; during rounds chat goes to spectators only (prevents callouts by caught players - ghosting). Voice chat is not used in rounds.
- Roblox TextChatService filtering applies everywhere.
- Report button on results screen.

## 9. Accessibility
- Colour-blind safe palette for HUD (progress = blue/orange, not red/green only).
- All audio cues important for gameplay (objective completion, exit open) also have a HUD icon.
- Subtitle-style event feed for alarms and announcements.
- Mobile: large buttons (min 64 px), auto-interact on proximity prompts.

## 10. Out of scope (v1)
Custom characters in rounds, multiple Hunters, map editor, ranked mode, trading.

## 11. Open design questions (to resolve in playtest, see DOC10)
1. Is 45 s max hide time too short for 180 s main phase? (Data: track hide usage.)
2. Is Sprint Sense too strong on maps with long corridors (hotel F3/F4)?
3. Is R+2 active objectives enough choice at 11 Survivors?
