# DOC09 - Object Inventory & Placement Database - Part 0: Schema and Index

Status: **Specified**. The database is the set of CSV files in `data/`. Parts 1-3 (`DOC09_PART1_OBJECTS_MALL.md`, `DOC09_PART2_OBJECTS_HOTEL.md`, `DOC09_PART3_OBJECTS_MUSEUM.md`) are generated tables of every object row. Not implemented, not tested.

## 1. Files

| File | Rows describe | Key |
|---|---|---|
| `data/maps.csv` | map bounds and building bounds | Map |
| `data/floors.csv` | floor levels (Y, height) per map | Map + Floor |
| `data/rooms.csv` | room rectangles (union by RoomID) | Map + RoomID (+ row) |
| `data/doors.csv` | openings in shared walls, exits | Map + DoorID |
| `data/links.csv` | vertical connections (stairs, escalators, elevators) | Map + LinkID |
| `data/objects_mall.csv`, `objects_hotel.csv`, `objects_museum.csv` | every placed object | Map + ObjID |
| `data/waypoints.csv` | NPC waypoint graph | Map + WPID |
| `data/routes.csv` | NPC routes | Map + RouteID |
| `tools/gen_hotel_rooms.py` | expands hotel room template HT-STD (output pasted into objects_hotel.csv) | - |

## 2. Object schema (`objects_*.csv`)

| Column | Type | Meaning |
|---|---|---|
| Map | MALL / HOTEL / MUSEUM | |
| ObjID | string, unique per map | Instance name in Studio (`Model.Name`); attribute `ObjID` |
| Room | RoomID | Room the object belongs to (validator checks the footprint is inside it) |
| Name | text | Human-readable description (quote the field if it contains commas) |
| Category | enum | Fixture, Furniture, Prop, Display, Hide, Objective, Interactive, Spawn, NPCSpawn, EscapeZone, Stair, Escalator, Water, Railing, WallDecor, Light, Signage, Facade, Ceiling, Hanging, Exterior, Decal |
| SizeX, SizeY, SizeZ | studs | Bounding box before rotation |
| X, Y, Z | studs | Centre position (Y = centre height) |
| RotY | degrees | 0 = front faces -Z; footprint swaps X/Z at 90/270 |
| Material | Enum.Material name | e.g. Marble, Wood, Glass, Metal, SmoothPlastic, Fabric, Neon, ForceField |
| Color | hex | Base colour |
| Collide | Y / N / P | Y solid; N non-colliding; P pass-through for players, NPC-avoid (water, pendulum) |
| Interact | action list `A|B` | ProximityPrompt actions |
| Script | handler name | Server handler module (e.g. Obj_Generator, Hide_Locker, SeatController) |
| Count | int | Number of instances (row expansion) |
| StepX, StepZ | studs | Offset between expanded instances |
| Notes | text | Objective IDs, exits, variants |

Instance naming after expansion: `<ObjID>` for Count = 1, `<ObjID>#<n>` (1-based) for Count > 1 (used by the validator and the planned MapBuilder, DOC10 M1).

## 3. Category rules (validator)

| Rule | Categories |
|---|---|
| Footprint must be inside the room (0.5 inset) | all except Railing, WallDecor, Light, Signage, Facade, Ceiling, Hanging, Exterior, Decal |
| Must stand on the floor (warning if floating) | Collide Y and category Prop, Furniture, Fixture, Interactive, Hide, Objective |
| Overlap check (3D AABB) | all Collide Y objects |
| Door clearance (3 studs each side, 8 high) | all except Escalator |
| Blocks NPC edges (1-stud radius) | Collide Y or P that start below floor + 3 |

## 4. Totals (current data)

| Map | Object rows | Instances | Hide | Objective-category | Spawns (incl. Hunter) |
|---|---|---|---|---|---|
| MEGA MALL | 208 | 342 | 22 | 15 | 13 |
| GRAND HOTEL | 394 | 437 | 106 | 16 | 13 |
| THE MUSEUM | 117 | 171 | 17 | 14 | 13 |

(Objective-category counts include exit push-bars and multi-step objective parts; objective IDs are listed in DOC07.)

## 5. Change procedure
1. Edit the CSV.
2. Run `python3 blend-in/tools/validate.py` until it reports `0 errors, 0 warnings`.
3. Run `python3 blend-in/tools/gen_docs.py` (regenerates Parts 1-3, area sheets, waypoint docs and SVG plans; fails if a room has no notes). Hand-written docs (PART0, PART1 blueprints, DOC01/02/07/08/10) are never touched by the generator.
4. Commit data + generated docs together.
