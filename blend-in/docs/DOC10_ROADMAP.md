# DOC10 - Development Roadmap (with dependencies)

Status: **Designed**. Nothing below is started unless marked. Estimates assume 1 scripter + 1 builder/artist, part-time realistic ranges; they are estimates, not commitments.

## 1. Milestones

| ID | Milestone | Content | Depends on | Estimate | Exit criteria |
|---|---|---|---|---|---|
| M0 | Design data (DONE as Specified) | DOC01-DOC10, CSV master data, validator, generator, SVG plans | - | done | validate.py 0 errors on 3 maps (true today) |
| M1 | Tooling | MapBuilder Studio plugin (CSV/JSON -> walls with door gaps, floors, objects as boxes, waypoint folder); validator extensions: edge side-clearance (DOC06 6), sightline report | M0 | 1-2 weeks | MALL builds in Studio from data with 0 manual fixes; builder output re-validated |
| M2 | Core round loop | RoundService (all phases and timers), roles, spawns, win rules, disconnect rules, lobby at (0,1000,0), map vote, map clone/destroy | M1 (one map built as greybox) | 1-2 weeks | 8-player local server completes 10 rounds without errors |
| M3 | NPC system | NPCService (graph movement, routes, idles, links incl. escalator/elevator), client anim LOD | M1, M2 | 2-3 weeks | 32 NPCs on MALL, server NPC loop <= 1.5 ms/tick, 0 stuck NPCs in 10 min soak |
| M4 | Survivor mechanics | Interactions, idle actions, disguises, hides (45 s cap, capacity), suspicion meter, Exposed | M2, M3 | 2 weeks | All interact actions on MALL work; suspicion values match DOC01 5.4 |
| M5 | Hunter mechanics | Catch (range, LOS, false tag, lockout), search, cameras, Sprint Sense, holding room | M2, M4 | 1 week | Catch/false-tag rules verified by test script |
| M6 | Objectives MALL | MO01-MO12, seed selection rules, keycard, progress, exits K1-K5 | M4, M5 | 2 weeks | All 12 completable; selection constraints unit-tested |
| M7 | UI pass 1 | All screens in DOC08 (functional, placeholder art), mobile controls | M2-M6 | 1-2 weeks | Playable on phone emulator, all buttons >= 64 px |
| M8 | Vertical slice playtest | MALL only, greybox + key art (fountain, atrium), 3 sessions x 8-12 testers | M6, M7 | 1 week | Metrics collected (DOC07 7); go/no-go on core fun |
| M9 | GRAND HOTEL | Build from data, room template, elevators x4, HO01-HO12, exits V1-V5, routes | M8 (go) | 3 weeks | Same exit criteria as M6 + M3 for hotel |
| M10 | THE MUSEUM | Build from data, laser vault, launch smoke, objectives MU01-MU12, exits Q1-Q5 | M8 (go) | 3 weeks | Same exit criteria |
| M11 | Art & audio | Final meshes/materials per DOC03-05 notes, lighting, audio per DOC08 | M9, M10 (can start per map after its build) | 4-6 weeks | Budgets in DOC02 10 met on mid and low devices |
| M12 | Persistence & economy | DataService, coins/XP, lobby cosmetics, results screen rewards | M2 | 1 week | Session-locked saves, no data loss in leave/rejoin tests |
| M13 | Balance & polish | Tune timings, suspicion, hides using telemetry | M8-M11 | 2 weeks | Survivor win rate 45-55 % per map over >= 100 rounds |
| M14 | Release candidate | Security review, anti-exploit, moderation, thumbnails, icon | M13 | 1 week | No critical bugs; Roblox content maturity questionnaire done |

## 2. Dependency graph

```
M0 -> M1 -> M2 -> M3 -> M4 -> M5 -> M6 -> M7 -> M8 -> M9 --+
                 \                               \-> M10 -+-> M11 -> M13 -> M14
                  \-> M12 ------------------------------------------^
```

Critical path: M0 -> M1 -> M2 -> M3 -> M4 -> M5 -> M6 -> M7 -> M8 -> M9/M10 -> M11 -> M13 -> M14.

## 3. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| NPC cost on mobile servers | rounds lag | 24-NPC fallback; 10 Hz loop; no PathfindingService |
| Behaviour tells too easy (Hunter dominance) | Survivor win rate < 40 % | More NPC idle variety, crowd events, more hides on GF |
| Hide-heavy hotel floors (84 hides) | Hunter frustration | Cap per-floor hides active per round via seed (e.g. 50 % of guest room hides locked) - decision after M9 playtest |
| Escalator/elevator physics bugs | stuck players | Fallback: teleport-based elevator; escalator as moving stairs with fixed velocity |
| Scope (3 maps) | delay | M8 go/no-go before building maps 2 and 3 |
| IP / content moderation | takedown | All names, art, music original; reviewed in each map's consistency section |

## 4. Status tracking
See `STATUS.md`. A feature moves to **Implemented** only when code exists in the place file, and to **Tested** only after the exit criteria of its milestone are met and recorded.
