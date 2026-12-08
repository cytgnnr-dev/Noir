# BLEND IN - "Everyone looks innocent"

Development blueprint for a Roblox social-deception hide-and-seek game (8-12 players: 1 Hunter vs Survivors disguised among NPCs). Design, specification and a greybox prototype in `game/` (untested in Roblox; see `STATUS.md` and `game/README.md`).

## Documents (`docs/`)
| Doc | File(s) |
|---|---|
| DOC01 Game Design Document | `DOC01_GAME_DESIGN_DOCUMENT.md` |
| DOC02 Global Architecture & Technical Spec | `DOC02_ARCHITECTURE_TECH_SPEC.md` |
| DOC03 MEGA MALL Blueprint | `DOC03_MALL_PART1_BLUEPRINT.md`, `DOC03_MALL_PART2_AREA_SHEETS_A.md`, `_B.md` |
| DOC04 GRAND HOTEL Blueprint | `DOC04_HOTEL_PART1_BLUEPRINT.md`, `DOC04_HOTEL_PART2_AREA_SHEETS_A.md`, `_B.md` |
| DOC05 THE MUSEUM Blueprint | `DOC05_MUSEUM_PART1_BLUEPRINT.md`, `DOC05_MUSEUM_PART2_AREA_SHEETS_A.md` |
| DOC06 NPC & Pathfinding | `DOC06_PART1_NPC_PATHFINDING.md`, `DOC06_PART2_WAYPOINTS_MALL.md`, `_HOTEL.md`, `_MUSEUM.md` |
| DOC07 Gameplay & Objectives | `DOC07_GAMEPLAY_OBJECTIVES.md` |
| DOC08 UI, Audio, Animation | `DOC08_UI_AUDIO_ANIMATION.md` |
| DOC09 Object Inventory & Placement DB | `DOC09_PART0_INVENTORY_SCHEMA.md`, `DOC09_PART1_OBJECTS_MALL.md`, `PART2_OBJECTS_HOTEL.md`, `PART3_OBJECTS_MUSEUM.md` |
| DOC10 Roadmap | `DOC10_ROADMAP.md` |

Generated files (Part 2 area sheets, DOC06 Part 2, DOC09 Parts 1-3, `plans/*.svg`) must not be edited by hand.

## Data and tools
- `data/` - master data (CSV): maps, floors, rooms, doors, links, objects per map, waypoints, routes.
- `docs_src/notes_<MAP>.txt` - hand-written per-area notes (lighting, materials, sound, opportunities, technical).
- `tools/validate.py` - consistency checker. `python3 blend-in/tools/validate.py` -> must print `0 errors, 0 warnings`.
- `tools/gen_docs.py` - regenerates area sheets, waypoint docs, object inventory and SVG floor plans.
- `tools/gen_hotel_rooms.py` - expands the hotel room template.
- `tools/gen_ui_wireframes.py` + `ui/` - UI layout wireframes (PC and phone) for every screen in DOC08.
- `tools/gen_luau_data.py` - converts the CSV data into Luau map modules for the game (`game/src/mapdata`).
- `game/` - Roblox prototype (Rojo project, place file `game/build/BlendIn.rbxlx`).
- `plans/` - top-down floor plans per map and floor (north up, 10-stud grid).
