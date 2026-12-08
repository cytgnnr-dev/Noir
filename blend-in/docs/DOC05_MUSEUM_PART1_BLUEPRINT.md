# DOC05 - THE MUSEUM (HALCYON MUSEUM) - Part 1 of 2: Map Blueprint

Status: **Specified** (master data validated: 0 errors, 0 warnings). Not built, not playtested.
Part 2 (`DOC05_MUSEUM_PART2_AREA_SHEETS_A.md`) holds one data sheet per area (40 rooms).
Floor plans: `plans/MUSEUM_B1.svg`, `MUSEUM_GF.svg`, `MUSEUM_UF.svg`.

## 1. Fantasy
A grand natural-history and science museum, the fictional HALCYON MUSEUM. A domed rotunda with the bronze statue THE WAYFARER leads to a towering dinosaur hall, an ancient-history hall, a dark space hall with the rocket AURORA V, and an interactive science hall. Upstairs: an art gallery and a restricted vault holding the gem HEART OF VELLMAR. School groups and tour guides fill the halls.

## 2. Dimensions

| Item | Value |
|---|---|
| Map bounds | X -170..170, Z -150..170 |
| Building | X -150..150, Z -110..110 (300 x 220) |
| Floors | B1 Y -16, GF Y 0 (Dino and Space halls to 40, rotunda dome to 64), UF Y 24, roof 40 |
| Rooms | 40 (incl. 5 exterior zones) |
| Doors | 62 (UD01-UD35 GF, UB01-UB13 B1, UU01-UU14 UF) |
| Vertical links | 5: GRAND_W, GRAND_E (lobby grand stairs, 24 risers), STAIR_W, STAIR_E (B1-UF), FREIGHT (B1-UF) |
| Objects | 117 rows / 171 instances |
| Hiding spots | 17 instances |
| NPC waypoints / routes | 175 / 11 |

## 3. Area map

| Code | Area | Rooms | Floor |
|---|---|---|---|
| A | Plaza | MUS_X_PLAZA (escape Q1) | EXT |
| B | Rotunda | MUS_B_LOBBY (X -50..50, Z 40..60 + X -30..30, Z 60..110), MUS_UF_MEZZ (UF, Z 40..60) | GF, UF |
| D | Dinosaurs | MUS_D_DINO (X -150..-50, Z -30..110), MUS_D_BALC (UF, X -62..-50) | GF, UF |
| E | Ancient history | MUS_E_ANCIENT (X 50..150, Z 10..110) | GF |
| F | Space | MUS_F_SPACE (X 50..150, Z -102..10) | GF |
| G | Art | MUS_G_ART (UF, X 50..150, Z 10..110) | UF |
| H | Science | MUS_H_SCIENCE (X -50..50, Z -30..40) | GF |
| I | Gift shop | MUS_I_GIFT (X -50..-30, Z 60..110) | GF |
| J | Cafe | MUS_J_CAFE (X 30..50, Z 60..110) | GF |
| K | Loading / deep storage | MUS_K_LOAD (X -150..-90, Z -110..-38), MUS_K_DEEP (B1) | GF, B1 |
| L | Restoration | MUS_L_RESTORE (X -90..-50, Z -110..-38) | GF |
| M | Security | MUS_GUARD (GF), MUS_M_SEC (UF, X -32..0, Z -58..-30) | GF, UF |
| N | Staff core | stairs W/E (X +-(32..50), Z -58..-30), first aid, staff corridors, lockers, freight (X -8..8, Z -86..-70), electrical, north service corridor (Z -110..-102), west spine (Z -38..-30), pump, B1 corridor, UF staff/north corridors, curator, offices, server | B1-UF |
| O | Archives | MUS_O_ARCHIVE, MUS_O_READING, MUS_O_COLD | B1 |
| P | Vault | MUS_P_VAULT (UF, X -50..50, Z -20..40) | UF |
| Q | Exits | MUS_X_DOCK, MUS_X_EPAD_E, MUS_X_EPAD_NE, MUS_X_EPAD_W | EXT |

## 4. Circulation
- **Public ring (GF):** rotunda -> Dino Hall (arch UD04, 16 wide) / Ancient Hall (arch UD05) / Science Hall (opening UD06, 30 wide); Science <-> Dino (UD08) and Science <-> Space (UD09); Space <-> Ancient (UD10, 20 wide); gift shop links lobby and Dino Hall.
- **To UF:** two grand stairs in the rotunda (foot Z 96, top Z 60, rise 24 over run 36) to the mezzanine; from there Dino balcony (UU01), Art Gallery (UU02), Vault (UU03, vault door, Restricted).
- **Staff core:** stairs W/E and freight elevator link B1, GF, UF behind the Science Hall.
- **Service:** west spine (loading, restoration, Dino Hall), north service corridor (restoration to Space Hall and exit Q4).

## 5. Exits

| Exit | Door | Inside room | Escape zone | Zone centre |
|---|---|---|---|---|
| Q1 | UD01 (grand doors 12 x 14) | MUS_B_LOBBY | MUS_X_PLAZA | (0, 5, 150) |
| Q2 | UD32 (roll-up 12 x 14) | MUS_K_LOAD | MUS_X_DOCK | (-120, 5, -130) |
| Q3 | UD35 | MUS_E_ANCIENT | MUS_X_EPAD_E | (160, 5, 62) |
| Q4 | UD27 | MUS_N_SVC | MUS_X_EPAD_NE | (160, 5, -106) |
| Q5 | UD34 | MUS_D_DINO | MUS_X_EPAD_W | (-160, 5, 40) |

## 6. Spawns
- Hunter: MUS_M_HUNTER (-16, 26.5, -40) in MUS_M_SEC (UF).
- Survivors: S01 lobby (-14,88), S02 gift (-40,100), S03 cafe (40,100), S04 Dino (-75,70), S05 Dino (-130,60), S06 Science (0,30), S07 Ancient (100,40), S08 Space (75,-20), S09 Art UF (125,40), S10 mezzanine UF (0,50), S11 Dino balcony UF (-57,80), S12 Space (130,-20). Same-floor minimum 28.6 studs (S01/S02).

## 7. Landmarks
1. **THE WAYFARER** statue under the oculus (0, 9, 75).
2. **T-REX APEX** (-100, 11, 55) - roars every 60 s.
3. **BRACHIOSAURUS TITAN** (-115, 19, 5) - 38 studs tall, neck toward the balcony.
4. **Rocket AURORA V** (100, 19, -50) - 38 studs tall in the dark Space Hall.
5. **HEART OF VELLMAR** gem in the laser vault (UF).

## 8. Hiding spots (17)
Giant plush T-rex (gift), mirror light maze (science), space station module (space), return capsule CINDER (space), replica tomb alcove (ancient), dino egg nest (dino), open art crate (art), first aid curtain cot, locker bank, loading bay crates x3, deep storage crates x4, mummy crate.

## 9. Objectives
MU01 breaker reset, MU02 fossil dig, MU03 launch simulation, MU04 restore painting -> hang in gallery, MU05 calendar stone, MU06 CCTV loop, MU07 archive records search (gives MU09 code), MU08 drain sump, MU09 loading bay keypad, MU10 vault heist, MU11 plasma orb charge, MU12 gift shop till keycard. Full specs in DOC07.

## 10. Hunter vs Survivor flow analysis
- **Hunter strong points:** mezzanine (whole rotunda), Dino balcony (whole Dino Hall from above), Art Gallery quietness (footsteps), cameras.
- **Survivor safe zones:** Dino Hall exhibits (look idles, roar cover), Science Hall stations, cafe tables, Space Hall darkness (+ smoke during MU03).
- **Choke points:** grand stairs, arches UD04/UD05, staff stair doors, vault door.
- **Risk/reward:** MU10 (vault) and MU06 (security) are next to the Hunter spawn on UF; B1 objectives (MU07, MU08) need staff disguise.

## 11. Lighting and audio theme
Interior museum lighting, daylight only through the oculus (ClockTime 11). Each hall has its own colour: warm white (rotunda), amber (ancient), deep blue/black (space), cool white (science). Audio: rotunda reverb, jungle bed + T-rex roar, low synth drone (space), quiet gallery.

## 12. Consistency review (THE MUSEUM)

| Check | Method | Result |
|---|---|---|
| Rooms, doors, reachability from MUS_B_LOBBY, 5 exits | validate.py | Pass (Q1-Q5 listed) |
| Objects in rooms / floors / ceilings / overlaps / door clearance | validate.py | Pass |
| Waypoints (175), edges, links, routes (11) | validate.py | Pass |
| Waypoint graph connected | separate BFS check | Pass (all 175 reached) |
| Every room has notes | gen_docs.py | Pass |
| Objectives MU01-MU12 present | grep | Pass |
| Spawn spacing | measured | Same-floor minimum 28.6 studs (S01 lobby / S02 gift): acceptable, they are in different rooms. |
| Hide balance | count | Was 13 (lowest of all maps); 4 public hides added in this review -> 17. Still lower than the mall; compensated by dense NPC crowds. Playtest item. |
| No third-party IP | manual | Pass (statue, gem, rocket, artworks and artists are invented; dinosaurs are real species = generic). |

Fixes applied during review: grand stair parts trimmed to stay inside the lobby union (X 22..29.5, Z 60.5..96); lobby benches moved to the north band at X +-40; locker bank moved to the west wall (it blocked door UD24); guard desk, breaker panel, fossil jackets moved (blocked doors UD18, UD25, UB10); third loading crate moved off the spine; balcony binocular moved to X -51.5 (blocked the balcony waypoint edge); cafe seat and Space Hall east waypoints moved off tables/module.

Known limits: dome, skeleton meshes and laser grid are art/scripting tasks with no validation beyond footprints.
