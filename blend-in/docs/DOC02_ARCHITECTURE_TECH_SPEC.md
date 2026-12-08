# DOC02 - Global Architecture & Technical Specification

Status: **Specified**. No code exists yet. Everything here is a plan to implement (see DOC10).

---

## 1. Master coordinate system and units

| Rule | Value |
|---|---|
| Unit | 1 stud. All dimensions in this project are studs. |
| Axes | Roblox default: +Y up, +X east, -Z north, +Z south. Plans are drawn north-up. |
| Map origin | (0, 0, 0) = top surface of the ground-floor slab, centre of the building grid. Every map is authored around its own origin and cloned to Workspace at (0,0,0). |
| Lobby | Separate model at (0, 1000, 0) (never overlaps a map). |
| Floor levels | `data/floors.csv`. MALL GF 0 / UF 20 / roof 40 / skylight 48. HOTEL B1 -16 / GF 0 / F2 24 / F3 40 / F4 56 / roof 72. MUSEUM B1 -16 / GF 0 / UF 24 / roof 40 (rotunda dome 64). |
| Rooms | Axis-aligned rectangles measured to **wall centrelines** (`data/rooms.csv`). Interior walls 1 thick, exterior walls 2 thick. A room may be a union of several rectangles (same RoomID on several rows). |
| Object position | Part **centre** (CFrame position). Y in the CSV is the centre height, so a part standing on floor F has Y = F + SizeY/2. |
| Rotation | RotY in degrees. 0 = the object's front faces -Z (north); 90 = faces west; 180 = south; 270 = east. Footprint X/Z swap at 90/270. |
| Standard dimensions | Door 5 x 8; double door 10 x 8; shopfront 16 x 12; stair rise 1 / tread 1.5 / width 8; escalator width 6, rise 20 over run 35, landing 4; railing height 3.5; elevator shaft 12 x 12 (museum freight 16 x 16); corridors: mall 16, hotel 10, service 8. |

### 1.1 Naming conventions

| Thing | Pattern | Example |
|---|---|---|
| Room | `<MAPPREFIX>_<AREA>_<NAME>` (MALL_, HOT_, MUS_) | `MALL_C_CLOTH`, `HOT_Q_BALLROOM`, `MUS_D_DINO` |
| Door | Mall `MD`/`MU` + nn; Hotel `HD` (GF), `HB` (B1), `H2xx`/`H3xx`/`H4xx`; Museum `UD` (GF), `UB` (B1), `UU` (UF) | `HD12` |
| Exit | Mall `EXIT_K1..K5`, Hotel `EXIT_V1..V5`, Museum `EXIT_Q1..Q5` | `EXIT_Q3` |
| Vertical link | `ESC_*`, `STAIR_*`, `ELEV_*`, `GRAND_*`, `FREIGHT` | `ESC_S_UP` |
| Object | `<ROOMPREFIX>_<THING>[_nn]` | `MALL_B_FOUNTAIN_01` |
| Waypoint | Mall `M_`, Hotel `H_`, Museum `U_` + area + name | `U_DN_MID` |
| Route | `R_M01..`, `R_H01..`, `R_U01..` | `R_U08` |
| Objective | Mall `MO01-MO12`, Hotel `HO01-HO12`, Museum `MU01-MU12` | `MU10` |
| Spawn | `<MAP>_SPAWN_S01..S12`, Hunter: `*_HUNTERSPAWN` / `HOT_T_HUNTER` / `MUS_M_HUNTER` | |

## 2. Data pipeline (design data -> place)

```
data/*.csv  --validate.py (0 errors)-->  gen_docs.py (docs + SVG plans)
      |
      +--> (to build, DOC10 M1) MapBuilder Studio plugin: reads CSV (pasted JSON) and creates
           Floors, Walls (from rooms + doors), Objects, Waypoint folder, Route StringValues
           under ServerStorage/Maps/<MAP>.
```

- **Walls are generated, not placed by hand.** For each room rectangle edge the builder emits wall segments, leaving gaps where doors are defined (door Width x Height, lintel above). Shared walls are emitted once.
- **Validator rules** (`tools/validate.py`, current result: 0 errors, 0 warnings on all three maps): room overlap and bounds, doors on shared walls, reachability from start room, objects inside rooms (0.5 inset), on the floor and under the ceiling, no overlap of colliding objects (3D AABB), 3-stud door clearance, waypoints inside rooms and outside objects, every waypoint edge sampled every 0.25 studs (only crosses walls at doors, keeps 1-stud NPC radius), cross-floor edges only via links, routes use existing edges.

## 3. Place hierarchy (Explorer)

```
Workspace
  Map (clone of active map, at origin)          -- created per round, destroyed after
    Geometry/ (Floors, Walls, Stairs, Roof)       -- anchored, CanQuery false where possible
    Objects/  (one Model per ObjID, attribute ObjID, Category, Interact)
    Doors/    (Model per DoorID, attributes Access, ExitID)
    Zones/    (AccessZone parts per room: attributes RoomID, Access; EscapeZone parts)
    NPCs/     (server-owned NPC models)
  Lobby (at 0,1000,0)
ReplicatedStorage
  Shared/ Config (ModuleScript), Enums, Remotes (folder of RemoteEvents/Functions), Util
  Assets/ Animations, NPCOutfits, DisguiseOutfits, Sounds
ServerStorage
  Maps/ MALL, HOTEL, MUSEUM (each: Geometry, Objects, Doors, Zones, Waypoints, Routes, Spawns)
ServerScriptService
  RoundService, MapService, NPCService, ObjectiveService, HideService, SuspicionService,
  HunterService, DoorService, EscapeService, DataService, AntiCheat, Analytics
StarterPlayer/StarterPlayerScripts
  ClientController, HUDController, CameraController (CCTV, ZoomView), NPCAnimLOD, InputController
StarterGui
  ScreenGuis: Lobby, Vote, HUD_Survivor, HUD_Hunter, Spectator, Results, Settings
```

## 4. Server services (responsibilities)

| Service | Responsibility |
|---|---|
| RoundService | State machine Lobby -> Vote -> Hiding -> Main -> Final -> Results. Owns timers (20/10/30/180/45/10 s), role assignment, win evaluation (E vs S/2), disconnect rules. |
| MapService | Clone map from ServerStorage, apply seed layer (5.), destroy map after results. |
| NPCService | Spawn NPCs, assign routes, move along waypoint graph, idle at interactables, crowd events (PA, slideshow, evacuation), false-tag panic. |
| ObjectiveService | Pick active objectives (R+2), track progress, validate interactions, emit progress. |
| HideService | Enter/leave/search hide spots, 45 s cap, one occupant. |
| SuspicionService | Per-survivor meter, Exposed state. |
| HunterService | Catch validation (range 6, line of sight), false-tag penalty, Sprint Sense, cameras. |
| DoorService | Door states (Public / Staff / Restricted / Locked), keycard checks, elevator platforms. |
| EscapeService | Opens exits in final phase, EscapeZone touch -> escaped. |
| DataService | ProfileStore-style session lock, coins, XP, cosmetics. |
| AntiCheat | Speed/teleport checks, remote rate limits. |
| Analytics | Round telemetry (custom events) for balancing. |

## 5. Procedural variation (seeded round layer)

The building geometry is fixed (hand-designed, validated). Variation comes from a per-round seed (`Random.new(seed)`, seed = os.time() xor server JobId hash), stored in the round state and logged.

| Element | Variation |
|---|---|
| Active objectives | R + 2 of the 12 map objectives, with constraint: at most 2 per area code and at least 1 on each floor that has objectives. |
| Keycard / master key | 1 of the candidate spots (Mall MO05 A-D, Hotel HO04 A-C) is live; others show empty. |
| Codes | HO09 rota code, MU07/MU09 archive code, calendar-stone solution (MU05): 3-4 digit values from seed. |
| NPC appearance | Each NPC picks body colour, hair, shirt, pants from a palette of 12 x 10 x 16 x 12 items; Survivors receive a random combination from the same palette. |
| NPC routes | Each NPC gets a route from the map's route list weighted by area capacity; start offset random along the route. |
| Prop variants | Swappable dressing (e.g. food on tables, book covers, painting set) from 2-3 variants per object type. No collision changes. |
| Occupied hotel rooms | 14 of the 19 lockable guest rooms locked (DOC07 1.1). |
| Spawns | 12 survivor spawns shuffled; NPCs spawn at their spawn points and some start mid-route. |
| Fixed | Rooms, doors, walls, hide spots, exits, waypoint graph. |

## 6. Networking: RemoteEvents and RemoteFunctions

All in `ReplicatedStorage/Shared/Remotes`. Server validates every request (role, phase, distance <= interaction range + 2, rate limit). Client never decides outcomes.

| Name | Type | Direction | Payload | Server validation / limit |
|---|---|---|---|---|
| RoundState | RemoteEvent | S->C | {phase, endsAt (server time), mapId, role} | broadcast on change |
| VoteMap | RemoteEvent | C->S | {mapId} | Vote phase only, 1 change per 0.5 s |
| VoteUpdate | RemoteEvent | S->C | {counts} | 2 Hz max |
| Interact | RemoteEvent | C->S | {objId, action} | phase Main/Hiding, distance, action allowed for objId, 5/s |
| InteractResult | RemoteEvent | S->C | {objId, ok, reason} | - |
| ObjectiveProgress | RemoteEvent | S->C | {progressPct, completedIds, activeIds} | on change |
| MinigameInput | RemoteEvent | C->S | {objId, step, value} | only while server opened minigame for this player, 10/s |
| HideEnter / HideExit | RemoteEvent | C->S | {objId} | free spot, distance, 2/s |
| HunterCatch | RemoteEvent | C->S | {targetModel} | Hunter only, Main/Final, range 6, raycast LOS, cooldown 1.5 s |
| HunterSearch | RemoteEvent | C->S | {objId} | Hunter only, distance 6, 2 s hold verified by server timestamps |
| HunterAbility | RemoteEvent | C->S | {ability} | cooldowns server-side |
| CameraView | RemoteFunction | C->S | {camIndex} -> {cframe} | Hunter at console only, CCTV not looped |
| SuspicionUpdate | UnreliableRemoteEvent | S->C (owner only) | {value} | 4 Hz |
| ExposedPulse | UnreliableRemoteEvent | S->C (Hunter only) | {character, duration} | event |
| EventFeed | RemoteEvent | S->C | {type, args} (alarm, PA, exit opened, caught) | - |
| PlayerCaught / PlayerEscaped | RemoteEvent | S->C | {userId} | - |
| RequestDisguise | RemoteEvent | C->S | {objId} | at rack, 2 s channel, 1 per player |
| Emote | RemoteEvent | C->S | {emoteId} | allowed list only, 2/s |
| Results | RemoteEvent | S->C | {winner, stats, rewards} | once |

## 7. Collision groups

| Group | Members |
|---|---|
| Default | Geometry (floors, walls, stairs), objects with Collide Y |
| Players | Player characters |
| NPCs | NPC characters |
| Hunter | Hunter character |
| Escalator | Escalator conveyor parts |
| PassThrough | Collide P objects (pool water, pendulum bob) |
| Zones | AccessZone, EscapeZone, trigger volumes (CanCollide false, CanQuery true, CanTouch true) |
| HiddenPlayers | Survivors inside a hide (character parked inside the hide model) |

| collides with -> | Default | Players | NPCs | Hunter | Escalator | PassThrough | Zones | HiddenPlayers |
|---|---|---|---|---|---|---|---|---|
| Players | Y | N | Y | Y | Y | N | N | N |
| NPCs | Y | Y | N | Y | Y | Y | N | N |
| Hunter | Y | Y | Y | - | Y | N | N | N |
| HiddenPlayers | N | N | N | N | N | N | N | N |

Notes: Players do not collide with each other (prevents body-blocking exits); NPCs do not collide with each other (crowd flow), but players and NPCs do (feel of a crowd). PassThrough objects block NPC pathing via the waypoint graph, not via physics.

## 8. StreamingEnabled

| Setting | Value | Reason |
|---|---|---|
| StreamingEnabled | true | Mobile memory. |
| StreamingMinRadius | 96 | Covers the room you stand in plus neighbours. |
| StreamingTargetRadius | 256 | Whole building on mid devices. |
| StreamOutBehavior | Opportunistic | |
| ModelStreamingMode | Atomic for each Object model and NPC; Persistent for Doors, EscapeZones and the Hunter's console cameras | interactables must exist complete or not at all. |
| Client code | Never assumes an object exists; uses `WaitForChild` with timeout and `Workspace.Map.Objects.ChildAdded` | |
| Server | Uses `Player:RequestStreamAroundAsync` before teleporting players to spawns. | |

## 9. NPC architecture (summary, details DOC06)
Server-owned Humanoid R15 NPCs moving along the precomputed waypoint graph (no runtime PathfindingService). Server steps NPCs at 10 Hz with `Humanoid:MoveTo` to the next waypoint; network ownership kept on the server (`SetNetworkOwner(nil)`). Animations play on the client via an LOD controller (full within 60 studs, 15 fps 60-150, frozen pose beyond 150).

## 10. Performance budgets

| Budget | Target (mobile mid-range, 3 GB RAM) | Low-end fallback |
|---|---|---|
| Server players + NPCs | 12 + 32 Humanoids | 12 + 24 (auto when server heartbeat < 50 Hz for 10 s) |
| Parts per map (built) | <= 9 000 (walls/floors merged by builder) | - |
| Unique MeshParts | <= 250 per map | - |
| Dynamic lights | <= 40 per map, <= 8 per room; shadows only on sun + 4 key lights | Graphics quality < 5: local lights disabled except key lights |
| Particle emitters | <= 20 active | Disabled at quality < 4 |
| Texture memory | <= 150 MB | - |
| Client frame time | 16.6 ms on mid devices | 33 ms on low devices |
| Network | < 50 KB/s per client steady | - |

Techniques: builder merges coplanar wall segments; decorations are non-colliding, CanQuery false, CastShadow false; NPC accessories use low-poly; repeated items (shelves, book spines) are single meshes; CCTV renders via ViewportFrame clones only of the target room.

## 11. Security and anti-exploit
- Server authoritative for catches, hides, objectives, doors, escapes.
- Speed check: server samples HumanoidRootPart every 0.5 s; > 30 studs/s for 2 samples -> rubber-band; repeated -> kick + log.
- Remote rate limits as in section 6; invalid payload types -> ignore + log.
- No client-trusted hit detection; Hunter catch uses server raycast from Hunter head to target torso.

## 12. Persistence
DataStore with session locking (ProfileStore-style): coins, XP, level, owned cosmetics, settings (hunter opt-out, graphics), stats. Saved at round end and on leave. No in-round state is persisted.

## 13. Testing strategy (planned, nothing tested yet)
- Data: `validate.py` must stay at 0 errors on every data change (CI-style pre-commit).
- Unit: TestEZ specs for ObjectiveService selection rules, win evaluation, suspicion maths, seed determinism.
- Integration: Studio local server 8 players; scripted bots following survivor routes.
- Playtests: see DOC10 milestones and metrics.
