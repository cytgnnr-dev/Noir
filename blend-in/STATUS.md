# BLEND IN - Status

Definitions: **Designed** = described in a design document. **Specified** = exact data/rules exist (dimensions, coordinates, IDs) and pass the validator where applicable. **Implemented** = exists in a Roblox place as working code/geometry. **Tested** = implemented and verified against the milestone exit criteria (DOC10).

| Item | Designed | Specified | Implemented | Tested |
|---|---|---|---|---|
| Game rules, roles, phases, win logic (DOC01) | Yes | Yes | Prototype (`game/`) | No |
| Architecture, remotes, collision groups, streaming (DOC02) | Yes | Yes | No | No |
| MEGA MALL layout + objects (DOC03, data) | Yes | Yes (validator 0 errors) | Greybox built at runtime from data | No |
| GRAND HOTEL layout + objects (DOC04, data) | Yes | Yes (validator 0 errors) | Greybox built at runtime from data | No |
| THE MUSEUM layout + objects (DOC05, data) | Yes | Yes (validator 0 errors) | Greybox built at runtime from data | No |
| NPC system, waypoints, routes (DOC06, data) | Yes | Yes (505 waypoints, 33 routes validated) | Prototype (route walking, no LOD/anim set) | No |
| Objectives 3 x 12 (DOC07) | Yes | Yes (all IDs mapped to objects) | Prototype (all 36 as holds, no minigames) | No |
| UI, audio, animation (DOC08) | Yes | Partly (screens specified, 22 layout wireframes in `ui/`; no final art, no audio/animation assets) | No | No |
| Object database (DOC09, data) | Yes | Yes | No | No |
| Roadmap (DOC10) | Yes | n/a | No | No |
| Data validator `tools/validate.py` | Yes | Yes | Yes (Python tool, runs) | Partly: reports 0 errors on current data; error detection was checked by injecting faults during development, no automated test suite |
| Doc/plan generator `tools/gen_docs.py` | Yes | Yes | Yes (Python tool, runs) | Partly: output reviewed by sample; no automated tests |
| Floor plans `plans/*.svg` | Yes | Generated from data | n/a | Visual spot check of MUSEUM_GF only |

A playable greybox prototype exists in `game/` (Rojo project + `game/build/BlendIn.rbxlx`); details and the list of missing features in `game/README.md`. It was checked offline only (parse, lint, build) and has **never been run in Roblox Studio**, so nothing is Tested.
