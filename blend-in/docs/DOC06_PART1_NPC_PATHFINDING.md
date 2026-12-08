# DOC06 - NPC & Pathfinding - Part 1 of 2: System Specification

Status: **Specified**. Part 2 (`DOC06_PART2_WAYPOINTS_<MAP>.md`, generated) lists every waypoint, link and route. Not implemented, not tested.

## 1. Goals
1. NPCs must be indistinguishable from well-behaved Survivors: same rig, same outfits palette, same speeds, same animations.
2. NPCs must make each area feel alive with area-specific behaviour (eat, browse, dance, look at exhibits).
3. Cheap enough for 32 NPCs + 12 players on mobile-class servers and clients.

## 2. Population per map

| Map | NPCs (normal / low-end) | Role mix (normal) |
|---|---|---|
| MEGA MALL | 32 / 24 | 22 shoppers, 3 STAFF, 2 JANITOR, 3 food-court workers (counter idles), 2 mall security staff (dark uniform, not a Survivor disguise) |
| GRAND HOTEL | 32 / 24 | 18 guests, 3 HOUSEKEEPER, 3 CHEF/waiters, 2 SPA_GUEST, 2 SWIMMER, 2 bell/reception staff, 2 security |
| THE MUSEUM | 32 / 24 | 20 visitors (incl. 2 school groups of 5 kids), 3 DOCENT, 2 GUARD, 2 CONSERVATOR, 2 cafe/gift staff, 3 office staff |

Every disguise role a Survivor can take has at least 2 NPCs wearing it on that map (otherwise the disguise would be a tell).

## 3. Appearance
- R15 rig, default proportions (BodyTypeScale 0, ProportionScale 0) - players are forced to the same scale in rounds.
- Palette (ReplicatedStorage/Assets/NPCOutfits): 12 skin tones, 10 hair, 16 shirts, 12 pants; role outfits replace shirt/pants (+ 1 hat for CHEF/GUARD).
- Survivors and NPCs draw from the same palette with the round seed; no two characters within 20 studs of a spawn share shirt + pants.
- No names, no nametags (`Humanoid.DisplayDistanceType = None` for everybody incl. players), no health bars.

## 4. Waypoint graph (data format)
`data/waypoints.csv`: `Map, WPID, Floor, X, Z, Room, Tags, Links`.
- Y is derived: floor Y + 3 (HumanoidRootPart height).
- Links are bidirectional unless prefixed `>` (one-way, e.g. escalator direction).
- Tags drive behaviour: `Idle`, `Look`, `Browse`, `Sit`, `Eat`, `Read`, `Work`, `Queue`, `Order`, `Dance`, `Swim`, `Staff`, `Stair`, `Elevator`, `Escalator`, `Exit`, `Inside`.
- Validated (validate.py): inside room with 1-stud margin; not inside a blocking object (except `Sit`/`Inside`); each edge sampled every 0.25 studs stays inside the two rooms, crosses walls only through doors (0.9-stud margin), keeps 1-stud radius from colliding objects; floor changes only on edges whose rooms share a link.

Counts: MALL 157 waypoints / 11 routes, HOTEL 173 / 11, MUSEUM 175 / 11 (current data).

## 5. Routes
`data/routes.csv`: `Map, RouteID, Name, Sequence` - a closed or open sequence of adjacent waypoints. Each NPC gets a route weighted by role (staff roles only get staff routes) and a random start index. At the end of an open route the NPC reverses. Route list per map: see Part 2.

## 6. Movement controller (server, NPCService)
- Network owner: server (`SetNetworkOwner(nil)` on all parts).
- Tick: 10 Hz for all NPCs in one loop (no per-NPC threads).
- `Humanoid:MoveTo(nextWaypointPos)`; WalkSpeed 12 (staff in a hurry 14, kids 13).
- Arrival radius 2 studs; then pick next sequence item.
- Idle at tagged waypoints: chance by tag (Look 60 % for 4-10 s, Browse 50 % 5-12 s, Sit/Eat 70 % 15-40 s, Dance 100 % 20-60 s, Work 80 % 8-20 s, Idle 30 % 3-8 s).
- Lateral offset (0-1 stud, random per NPC) so crowds do not walk on a single line. Only on edges where a clearance check finds >= 2.5 studs free on both sides (validator extension planned in DOC10 M1); otherwise 0. The current validator guarantees only 1 stud around the edge centreline.
- Stuck detection: if moved < 1 stud in 3 s, teleport to the previous waypoint (outside of any player's camera view check: only if no player within 40 studs has line of sight), else wait and retry.
- Players blocking: NPCs pause up to 2 s, then side-step 2 studs (no physics push).

## 7. Vertical links
| Link type | NPC behaviour |
|---|---|
| Stair | Walk the edge; Humanoid climbs (stairs are real step parts). |
| Escalator | Walk onto the conveyor at the foot landing waypoint; idle (no walking) while the conveyor carries them; resume at the top waypoint. Only UP escalators from GF, DOWN from UF. |
| Elevator | Wait at the hall waypoint until the cab is at the floor and doors open; enter; server moves cab; exit at target floor. Max 6 per cab. Players ride the same cabs. |
| Grand stairs (hotel, museum) | Treated as stairs. |

## 8. Crowd events

| Event | Trigger | Behaviour | Duration |
|---|---|---|---|
| PA announcement | MO10 | 50 % of mall NPCs path to entrance hall waypoints | 20 s |
| Cinema reopen | MO11 | 6 nearest UF NPCs go to cinema lobby | 20 s |
| Slideshow | HO08 | conference + F2 NPCs gather in conference B | 20 s |
| Gala | HO07 | ballroom NPCs switch to Dance permanently | rest of round |
| Fog / smoke | HO02, MU03 | NPCs in the room slow to 8 and keep walking | 15-20 s |
| Kids gather | MU02 | school group goes to dig pit | 20 s |
| False tag panic | Hunter catches an NPC | NPCs within 30 studs flee away from the Hunter at 18 for 6 s, then resume routes | 6 s |
| Evacuation | Final phase starts | 70 % of NPCs path to the nearest open exit's inside waypoint, then idle at the door (they never leave) | 45 s |

## 9. Client side (NPCAnimLOD)
- Animations are played by the client on NPC Animators (server only sets an `Action` attribute).
- LOD by distance to camera: < 60 studs full rate; 60-150 studs 15 fps stepping; > 150 studs frozen pose; > streaming radius not present.
- Footstep sounds only within 40 studs.

## 10. Performance budget
- Server: NPC loop <= 1.5 ms per tick for 32 NPCs (target), measured in DOC10 M3.
- No runtime PathfindingService calls (graph is precomputed and validated).
- NPC models: 15 parts + 4 accessories max.

## 11. Failure modes and mitigations
| Risk | Mitigation |
|---|---|
| NPCs piling in doors | Door clearance 3 studs (validated); waypoints at door centres; lateral offset 0 in corridors. |
| NPC stuck on a prop moved by art | Validator must be rerun after any object change; stuck teleport. |
| NPC behaviour too regular (tell for Hunter) | Random idle durations, random route start, random skip of optional idle. |
| Survivors identified by not idling | Same idle prompts for players at the same objects. |
