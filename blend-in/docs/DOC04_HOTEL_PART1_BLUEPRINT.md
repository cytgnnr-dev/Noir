# DOC04 - GRAND HOTEL - Part 1 of 2: Map Blueprint

Status: **Specified** (master data validated: 0 errors, 0 warnings). Not built, not playtested.
Part 2 (`DOC04_HOTEL_PART2_AREA_SHEETS_A.md`, `_B.md`) holds one data sheet per area (96 rooms incl. 28 guest rooms and 5 exterior zones).
Floor plans: `plans/HOTEL_B1.svg`, `HOTEL_GF.svg`, `HOTEL_F2.svg`, `HOTEL_F3.svg`, `HOTEL_F4.svg`.

## 1. Fantasy
An elegant five-level grand hotel on the afternoon of a gala: crystal chandelier in a 40-stud-high lobby, an imperial staircase, a ballroom upstairs, a glass-roofed pool and spa, and two guest floors. Staff hurry through service corridors underneath it all.

## 2. Dimensions

| Item | Value |
|---|---|
| Map bounds | X -230..200, Z -100..150 |
| Building | X -120..120, Z -80..80 (240 x 160) |
| Floors | B1 Y -16, GF Y 0 (lobby ceiling 40), F2 Y 24, F3 Y 40, F4 Y 56, roof 72 |
| Rooms | 96 (incl. 28 guest rooms, 2 suites, 5 exterior zones) |
| Doors | 131 (HD01-HD37 GF, HB01-HB17 B1, H201-H227, H301-H328, H401-H422) |
| Vertical links | 8: GRAND_W, GRAND_E (imperial stair), STAIR_A, STAIR_B, ELEV_G1-G3, ELEV_SVC |
| Objects | 394 rows / 437 instances (252 from the HT-STD room template) |
| Hiding spots | 106 instances (84 in guest rooms) |
| NPC waypoints / routes | 173 / 11 |

## 3. Area map

| Code | Area | Rooms | Floor |
|---|---|---|---|
| A | Driveway | HOT_X_DRIVE (escape V5) | EXT |
| B | Lobby | HOT_B_LOBBY (X -50..50, Z 10..80, ceiling 40), HOT_GAL (F2 gallery) | GF, F2 |
| C | Reception back | HOT_SCW, HOT_LUGGAGE, HOT_BELL | GF |
| E | Restaurant | HOT_E_REST (X -120..-50, Z 10..80) | GF |
| F | Kitchen | HOT_F_KITCHEN (X -120..-60, Z -48..10) | GF |
| H | Guest rooms | HOT_H_301-318 (F3), HOT_H_401-410 (F4) | F3, F4 |
| I | Suites | HOT_I_SUITE_W (411), HOT_I_SUITE_E (412) | F4 |
| J | Guest corridors | HOT_J_CORR3, HOT_J_CORR4 (Z -20..-10), ice nooks | F3, F4 |
| K | Elevator halls | HOT_K_HALL (X -30..30, Z -20..10), HOT_K_HALL2, guest elevators, vending | GF, F2 |
| L | Stairs | HOT_STAIR_A (X -60..-42), HOT_STAIR_B (X 42..60), Z -48..-20 | B1-F4 |
| M | Laundry | HOT_M_LAUNDRY | B1 |
| N | Staff | HOT_N_BREAK, HOT_LOCKERS | GF |
| O | Housekeeping | HOT_O_HKSTOR, HK closets F2-F4, chute rooms, service nooks | GF-F4 |
| P | Conference | HOT_P_CONF_A, HOT_P_CONF_B, HOT_P_BIZ, HOT_AV, F2 east corridor | F2 |
| Q | Ballroom | HOT_Q_BALLROOM, HOT_Q_FOYER, HOT_Q_PANTRY, F2 west corridor | F2 |
| R | Pool | HOT_R_POOL (X 50..120, Z 10..80) | GF |
| S | Spa | HOT_SPA_LOBBY, HOT_S_SPA (X 60..120, Z -48..10) | GF |
| T | Security | HOT_T_SEC | GF |
| U | Service | B1 garage, ramp, spine, mech, storage, linen, generator, waste, cold, wine; GF service corridor (Z -56..-48), receiving, engineering; service elevator | B1, GF |
| V | Exits | HOT_PLANT (V1), HOT_X_SVCYARD, HOT_X_EPAD, HOT_X_TERRACE, HOT_X_RAMPTOP | GF, EXT |

## 4. Circulation
- **Imperial staircase:** central flight (16 wide, 12 risers) from the lobby floor to a landing at Y 12 (Z ~40), then west and east flights (12 risers each) to the F2 gallery.
- **Cores:** Stair A (west) and Stair B (east) serve B1-F4; 3 guest elevators (GF-F4) at Z -32..-20; service elevator (B1-F4) at X -6..6, Z -48..-36.
- **North service strip** (Z -80..-56) on GF behind the GF service corridor (Z -56..-48): security, break room, lockers, engineering, plant, receiving.
- **Guest floors:** corridor Z -20..-10, south rooms Z -10..20 (30 deep), north rooms Z -48..-20 (28 deep). Room doors at room XMin + 15.
- **B1:** garage with ramp up to grade at X -200 (exit V3), laundry, mechanical and storage rooms along a service spine.

## 5. Exits

| Exit | Door | Inside room | Escape zone | Zone centre |
|---|---|---|---|---|
| V1 | HD37 | HOT_PLANT | HOT_X_EPAD | (130, 5, -68) |
| V2 | HD36 | HOT_RECEIVING | HOT_X_SVCYARD | (-140, 5, -70) |
| V3 | HB17 | HOT_U_RAMP (B1 ramp) | HOT_X_RAMPTOP | (-215, 5, 68) |
| V4 | HD12 | HOT_E_REST | HOT_X_TERRACE | (-140, 5, 45) |
| V5 | HD01-HD03 | HOT_B_LOBBY | HOT_X_DRIVE | (0, 5, 144) |

## 6. Spawns
- Hunter: HOT_T_HUNTER (-35, 2.5, -63) in HOT_T_SEC (GF north strip).
- Survivors: S01 lobby (-30,50), S02 restaurant (-95,55), S03 pool (62,55), S04 spa (85,-25), S05 elevator hall (20,-12), S06 ballroom F2 (-80,45), S07 business lounge F2 (95,-20), S08 corridor F3 (-100,-15), S09 room 310 (11,4), S10 corridor F4 (40,-15), S11 suite 411 (-100,-15), S12 suite 412 (100,-15). Same-floor minimum 60 studs.

## 7. Landmarks
1. **Crystal chandelier** above the lobby (0, 33, 62).
2. **Imperial staircase** - three flights, burgundy runner, gold rails.
3. **Glass-roofed pool AZURE** with underwater lights.
4. **Ballroom CRYSTAL HALL** - dance floor and stage on F2.

## 8. Hiding spots (106 placed, 64 active per round)
Seeded occupied-room rule (DOC07 1.1): 14 of 28 guest rooms are locked each round, leaving 42 guest-room hides + 22 others active.
Guest rooms: bathroom pod, wardrobe, under bed in each of 28 rooms (84). Others: walk-in cooler, sauna, HK carts (GF storage, F3 corridor), steamer trunk, locker bank, receiving pallets, banquet carts, suite beds and wardrobes (4), laundry cart, B1 crates, wine rack.

## 9. Objectives
HO01 generator (B1), HO02 pool pump (plant), HO03 fuse engineering -> AV rack (F2), HO04 master key (3 candidates: reception key board, HK closet F4, suite 411 safe), HO05 kitchen gas main, HO06 CCTV loop, HO07 gala music, HO08 conference slideshow, HO09 rota code -> receiving keypad, HO10 laundry steam valve, HO11 garage gate, HO12 linen chute drop. Full specs in DOC07.

## 10. Hunter vs Survivor flow analysis
- **Hunter strong points:** F2 gallery (lobby + staircase overview), guest corridors (long sightlines, 10 wide), elevator halls (arrivals), cameras.
- **Survivor safe zones:** restaurant tables, ballroom dance floor (after HO07), pool loungers with SWIMMER disguise, spa beds with SPA_GUEST disguise.
- **Choke points:** imperial staircase, elevator doors, single-door guest rooms (dead-ends), the B1 ramp.
- **Vertical spread:** objectives on B1, GF, F2 and F4 force floor changes; elevators are shared with NPCs, stairs are fast but echo.

## 11. Lighting and audio theme
Late afternoon (ClockTime 17, warm low sun through windows and the pool glass roof), warm interior lighting, chandelier as key light; staff areas cool fluorescent. Ambience: lobby piano, ballroom music (after HO07), pool water reverb, B1 machinery hum.

## 12. Consistency review (GRAND HOTEL)

| Check | Method | Result |
|---|---|---|
| Rooms, doors, reachability from HOT_B_LOBBY, 5 exits | validate.py | Pass (V1-V5 listed) |
| Objects in rooms / floors / ceilings / overlaps / door clearance | validate.py | Pass |
| Waypoints, edges, links, routes | validate.py | Pass |
| Every room has notes (template notes shared by HOT_H_*) | gen_docs.py | Pass |
| Objectives HO01-HO12 all present in data | grep of objects_hotel.csv | Pass (HO02, HO03 install, HO04 A and HO12 were added in this review) |
| Spawn spacing | measured | Same-floor minimum 60 studs. OK. |
| Hide balance | count | 106 placed, 84 in guest rooms. Resolved by design: occupied-room rule locks 14 rooms per round -> 64 active hides (DOC07 1.1). Exact number of locked rooms remains a playtest tuning value. |
| No third-party IP | manual | Pass (all names invented). |

Fixes applied during review: sofa, coffee table and armchairs re-placed; bell rack, rota board, HK shelf, luggage shelf, ice machines, corridor consoles, HK cart, suite safe moved to clear doors/edges; room template armchair/desk/chair moved to depth 13 (overlapped the bed in north rooms); route names without commas.

Known limits: the imperial stair is modelled as 4 solid stair parts (exact step geometry is a build task); ramp physics and elevator timing untested.
