# DOC03 - MEGA MALL - Part 1 of 2: Map Blueprint

Status: **Specified** (master data validated: 0 errors, 0 warnings). Not built, not playtested.
Part 2 (`DOC03_MALL_PART2_AREA_SHEETS_A.md`, `_B.md`) holds one data sheet per area: floor plan, doors, every object, hiding spots, objectives, NPC waypoints, routes, lighting, materials, sound, Hunter/Survivor opportunities, technical notes.
Floor plans: `plans/MALL_GF.svg`, `plans/MALL_UF.svg` (generated from data, north up, 10-stud grid).

## 1. Fantasy
A bright, busy two-level shopping mall on a sunny afternoon. A glass skylight floods the central atrium; the PRISM FOUNTAIN and the hanging SKY BALLOONS sculpture are visible from everywhere. Survivors shop, eat and browse; the Hunter watches from balconies and bridges.

## 2. Dimensions

| Item | Value |
|---|---|
| Map bounds | X -300..200, Z -170..170 |
| Building | X -160..160, Z -140..120 (320 x 260) |
| Floors | GF Y 0 (ceiling 20), UF Y 20 (ceiling 40), roof 40, atrium skylight 48 |
| Rooms | 59 (incl. 5 exterior zones) |
| Doors | 80 (MD01-MD56 GF, MU01-MU24 UF) |
| Vertical links | 6: ESC_S_UP, ESC_S_DN, ESC_N_UP, ESC_N_DN, STAIR_N, ELEV |
| Objects | 208 rows / 342 instances |
| Hiding spots | 22 instances |
| NPC waypoints / routes | 157 / 11 |

## 3. Area map (area codes)

| Code | Area | Rooms (IDs) | Floor |
|---|---|---|---|
| A | Entrance | MALL_A_VEST, MALL_A_HALL, MALL_BLOOM, MALL_BOOKS, MALL_X_PLAZA | GF |
| B | Central atrium | MALL_B_ATRIUM (X -40..40, Z -60..80), MALL_B_NLAND, MALL_WC_N, MALL_ELEV | GF |
| C | Clothing THREADLINE | MALL_C_CLOTH (X -110..-40, Z 0..64), MALL_C_STOR | GF |
| D | Electronics VOLTEDGE | MALL_D_ELEC (mirror of C), MALL_D_STOR | GF |
| E | Food court | MALL_E_FOOD (X 40..160, Z -84..0), kitchens MALL_E_K1-K5 (Z -100..-84), MALL_PETS | GF |
| F | Supermarket FRESHWAY | MALL_F_SUPER, MALL_F_STOR, MALL_F_OFFICE | GF |
| G | Upper floor | balconies, bridges N/C/S, lounge, north landing, 8 stores (STRIDE, LUMEN HOME, NEONBYTE, CLOUD NINE, GLOW, VELVET, STARLIGHT, TINY TOWN) | UF |
| H | Security & office | MALL_H_SEC (X -40..-10, Z -100..-76), MALL_OFFICE | UF |
| I | Service | MALL_SVC (Z -110..-100), MALL_I_STOR (X -40..60, Z -140..-110), waste, lockers, mech, freight, janitor, MALL_X_DOCK | GF |
| J | Parking side | MALL_J_LOBBY (X -160..-110, Z 40..120), MALL_W_PASS, MALL_WC_W, MALL_X_PARK | GF |
| K | East wing | MALL_E_PASS, MALL_K_EXITE, MALL_TOYS, MALL_WC_E, MALL_STAIR_N, MALL_X_YARD, MALL_X_EPAD | GF |

## 4. Circulation
- **Atrium spine:** entrance hall (Z 80..112) -> atrium (Z -60..80) -> food court (east) / supermarket (west) / storage (north via service).
- **Escalators:** south pair at X -7..-1 (up) and 1..7 (down), incline Z 18..53, foot landing Z 53..57; north pair incline Z -25..10, foot landing Z -29..-25. All arrive on the centre bridge (UF).
- **Stair core north** (2 flights x 10 risers) and **glass elevator** (12 x 12) at the north landing.
- **UF ring:** west balcony, east balcony (X +-(20..40)), bridges N / C (Z 10..18) / S connect them across the void.
- **Service loop:** service corridor (8 wide) links kitchens, storage, lockers, mech, freight, janitor; staff-only.

## 5. Exits

| Exit | Door(s) | Inside room | Escape zone | Zone centre |
|---|---|---|---|---|
| K1 | MD35 | MALL_K_EXITE | MALL_X_EPAD | (170, 5, 72) |
| K2 | MD56 | MALL_I_STOR | MALL_X_DOCK | (10, 5, -160) |
| K3 | MD23 | MALL_F_SUPER | MALL_X_YARD | (-175, 5, -40) |
| K4 | MD21 | MALL_J_LOBBY | MALL_X_PARK | (-230, 5, 165) |
| K5 | MD01-MD03 | MALL_A_VEST | MALL_X_PLAZA | (0, 5, 150) |

All exit doors have Access = Locked until the final phase (see DOC01 5.7).

## 6. Spawns
- Hunter: MALL_H_HUNTERSPAWN (-25, 22.5, -83) in MALL_H_SEC (UF), facing the door; holding room during hiding phase.
- Survivors (shuffled): S01 clothing (-60,40), S02 electronics (60,40), S03 supermarket (-110,-20), S04 food court (90,-10), S05 toys (135,110), S06 florist (-75,95), S07 books (75,95), S08 atrium (-30,-20), S09 STRIDE UF (-75,40), S10 VELVET UF (75,-5), S11 lounge UF (0,95), S12 arcade UF (-100,-78). Spawns are spread over 12 rooms on both floors. Measured minimum distance: 25 studs in 3D (S01 GF below S09 UF); same-floor minimum is given in section 12.

## 7. Landmarks (orientation)
1. **PRISM FOUNTAIN** (0, 6, -46) - atrium north, faceted glass prism with cycling underwater light.
2. **SKY BALLOONS** - five hot-air balloon sculptures hanging in the atrium void.
3. **Food court kitchen row** - five coloured brand counters along Z -84.
4. **Cinema marquee STARLIGHT** - UF, dark until MO11.

## 8. Hiding spots (22)
Fitting cabins x5 (clothing), garment boxes (clothing stockroom), pallets x2 (supermarket stockroom) and x4 (central storage), mascot BRICKY BEAR (toys), crate (storage), locker bank (lockers), dumpster (waste), showroom bed (LUMEN HOME), play structure + ball pit (TINY TOWN), photo booth SNAPPY (food court), VR demo booth (electronics), cereal display tower (supermarket). Exact IDs per room in Part 2.

## 9. Objectives
MO01 generator, MO02 fire panel, MO03 parking ticket, MO04 barrier, MO05 keycard (4 candidate spots), MO06 CCTV loop, MO07 gas valve, MO08 package delivery, MO09 receipt code, MO10 PA announcement, MO11 arcade fuse -> cinema fusebox, MO12 router. Full specs in DOC07.

## 10. Hunter vs Survivor flow analysis
- **Hunter strong points:** centre bridge (sees all escalator arrivals and both balconies), west/east balcony railings (atrium overview), north bridge telescope (zoom), cameras in MALL_H_SEC.
- **Survivor safe zones:** food court seating (Sit+Eat), supermarket aisles (browse), clothing racks, arcade (dark + loud).
- **Choke points:** escalator landings, vestibule (K5), dead-end exit corridor (K1), service corridor doors.
- **Risk/reward:** UF objectives (MO06, MO10, MO11) are close to the Hunter spawn; GF service objectives (MO01, MO07, MO08) need staff disguise or speed.

## 11. Lighting and audio theme
Daylight ClockTime 14, skylight with ShadowMap; warm interior accents. Global ambience: mall walla bed (-14 dB), store-specific music zones (in-store only), fountain 3D source. Final phase: alarm + red rotating beacons at exits.

## 12. Consistency review (MEGA MALL)

| Check | Method | Result |
|---|---|---|
| Rooms inside bounds, no overlap per floor | validate.py | Pass (0 errors) |
| Every door on a wall shared by both rooms | validate.py | Pass |
| All rooms reachable from MALL_B_ATRIUM; 5 exits reachable | validate.py BFS | Pass (K1-K5 listed) |
| Objects inside their room, on floor, below ceiling | validate.py | Pass |
| No overlapping colliding objects | validate.py (3D AABB) | Pass |
| 3-stud door clearance | validate.py | Pass |
| Waypoints and edges (walls only at doors, 1-stud NPC radius, links for floor changes) | validate.py | Pass |
| Routes use existing edges | validate.py | Pass |
| Every room has area notes | gen_docs.py | Pass |
| No third-party IP | manual name review | Fixed: kitchen 3 renamed to SLICE ORBIT (previous name matched a film brand). |
| Spawn spacing | measured | Same-floor minimum 57 studs (S01/S06); 3D minimum 25 studs (S01 GF / S09 UF). OK. |
| Hide balance | count | Was 19 with only 6 on public GF (5 fitting cabins + mascot); 3 public GF hides added in balance pass 2 -> 22 total, 9 on public GF. Playtest item. |

Fixes applied during review (history): bridge door widths reduced to 9/7/9; railings shortened; telescope, mop sink, receipt printer, trash bins, headphone bar, PA console moved to clear doors/edges; atrium column count corrected to 6 per side; service waypoints moved off objects.

Known limits (honest): validator checks 2D footprints + heights, not visual quality, sightlines or fun. Escalator physics and the glass elevator are untested concepts.
