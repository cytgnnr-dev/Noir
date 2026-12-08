# DOC09 Object Inventory & Placement Database - Part 3: THE MUSEUM

Status: **Specified**. Source of truth: `data/objects_museum.csv` (this file is generated). Not implemented, not tested.

Rows: 117 | Instances after Count expansion: 171


## Instances per category

| Category | Instances |
|---|---|
| Ceiling | 2 |
| Decal | 3 |
| EscapeZone | 5 |
| Exterior | 9 |
| Fixture | 65 |
| Furniture | 14 |
| Hanging | 7 |
| Hide | 17 |
| Interactive | 4 |
| NPCSpawn | 2 |
| Objective | 14 |
| Prop | 1 |
| Railing | 2 |
| Signage | 1 |
| Spawn | 13 |
| Stair | 2 |
| WallDecor | 10 |

## Placement table

Columns as in the CSV. Y = centre height. Collide: Y = solid, N = non-colliding, P = players pass, NPC avoid / water.

| ObjID | Room | Name | Cat | Size X,Y,Z | Pos X,Y,Z | Rot | Material | Colour | Coll | Interact | Script | Count | Step X,Z | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MUS_B_GSTAIR_W | MUS_B_LOBBY | Grand stair west (24 risers; bronze rail) | Stair | 7.5,24,35.5 | -25.75,12,78.25 | 0 | Marble | #E8DCC8 | Y | - | - | 1 | 0,0 | Foot Z 96 (Y0) -> top Z 60 (Y24) |
| MUS_B_GSTAIR_E | MUS_B_LOBBY | Grand stair east | Stair | 7.5,24,35.5 | 25.75,12,78.25 | 0 | Marble | #E8DCC8 | Y | - | - | 1 | 0,0 |  |
| MUS_B_WAYFARER | MUS_B_LOBBY | Statue THE WAYFARER on pedestal (landmark) | Fixture | 10,18,10 | 0,9,75 | 0 | Metal | #8C6A3F | Y | Inspect | NPCLook | 1 | 0,0 | Original bronze traveller with lantern raised; lantern emits PointLight |
| MUS_C_DESK | MUS_B_LOBBY | Reception desk (curved walnut) | Fixture | 12,4,4 | 0,2,96 | 0 | Wood | #5C3A21 | Y | GetMap | ReceptionService | 1 | 0,0 |  |
| MUS_C_STAFFSPAWN | MUS_B_LOBBY | NPC spawn - reception | NPCSpawn | 2,5,2 | 0,2.5,92 | 180 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 |  |
| MUS_B_BENCH | MUS_B_LOBBY | Leather bench | Furniture | 8,3.5,3 | -40,1.75,52 | 0 | Fabric | #5C3A21 | Y | Sit | SeatController | 2 | 80,0 |  |
| MUS_B_MOSAIC | MUS_B_LOBBY | Compass-rose floor mosaic | Decal | 50,0.1,50 | 0,0.05,80 | 0 | Slate | #C9A227 | N | - | - | 1 | 0,0 |  |
| MUS_B_DOME | MUS_B_LOBBY | Coffered dome with oculus | Ceiling | 60,1,50 | 0,63.5,85 | 0 | Marble | #F4F1EA | N | - | - | 1 | 0,0 | Oculus light shaft (Beam) onto statue |
| MUS_B_BANNERS | MUS_B_LOBBY | Exhibition banners (Dino / Space / Ancient / Art) | Hanging | 1,16,6 | -29,40,70 | 0 | Fabric | #8E1B2C | N | - | - | 4 | 0,10 |  |
| MUS_B_MEZZRAIL | MUS_UF_MEZZ | Mezzanine balustrade | Railing | 43.6,3.5,0.4 | 0,25.75,60 | 0 | Marble | #E8DCC8 | Y | - | - | 1 | 0,0 | X -21.8..21.8 (stair arrivals at X +-22..30) |
| MUS_I_SHELF | MUS_I_GIFT | Souvenir wall shelf | Fixture | 2,7,20 | -48,3.5,75 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 1 | 0,0 |  |
| MUS_I_TABLE | MUS_I_GIFT | Display table (fossil replicas) | Furniture | 6,3,4 | -40,1.5,70 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 1 | 0,0 |  |
| MUS_I_PLUSH | MUS_I_GIFT | Giant plush T-rex (hide inside) | Hide | 6,8,6 | -44,4,64 | 0 | Fabric | #4E8A3E | Y | HideInPlush | Hide_Mascot | 1 | 0,0 |  |
| MUS_I_TILL | MUS_I_GIFT | Gift shop till (keycard in drawer) | Objective | 3,4,10 | -33,2,68 | 0 | Wood | #5C3A21 | Y | OpenTill | Obj_Keycard | 1 | 0,0 | Objective MU12 |
| MUS_J_COUNTER | MUS_J_CAFE | Cafe counter + pastry case | Fixture | 4,4,20 | 47,2,80 | 0 | Wood | #8B5E3C | Y | Order | FoodCounter | 1 | 0,0 |  |
| MUS_J_TABLE | MUS_J_CAFE | Bistro table + 2 chairs | Furniture | 5,3,5 | 37,1.5,70 | 0 | Metal | #2E3138 | Y | Sit|Eat | SeatController | 3 | 0,10 |  |
| MUS_D_REX | MUS_D_DINO | T-REX skeleton APEX on plinth | Fixture | 28,22,20 | -100,11,55 | 0 | Slate | #D8CFC0 | Y | Inspect | NPCLook | 1 | 0,0 | Mouth opens every 60 s (roar SFX + camera shake within 30 studs) |
| MUS_D_BRACHIO | MUS_D_DINO | BRACHIOSAURUS skeleton TITAN | Fixture | 20,38,40 | -115,19,5 | 0 | Slate | #D8CFC0 | Y | Inspect | NPCLook | 1 | 0,0 | Neck reaches toward balcony at Y 36 |
| MUS_D_TRIKE | MUS_D_DINO | TRICERATOPS model THREE-HORN | Fixture | 18,10,12 | -75,5,100 | 0 | SmoothPlastic | #7A8B5A | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_D_STEGO | MUS_D_DINO | STEGOSAURUS skeleton | Fixture | 20,12,12 | -130,6,100 | 0 | Slate | #D8CFC0 | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_D_RAPTOR | MUS_D_DINO | Raptor pack diorama (glass box) | Fixture | 16,8,16 | -80,4,5 | 0 | Glass | #BFE3F0 | Y | Inspect | NPCLook | 1 | 0,0 | 3 feathered raptors on fern set |
| MUS_D_ANKYLO | MUS_D_DINO | ANKYLOSAURUS model | Fixture | 18,8,10 | -125,4,40 | 0 | SmoothPlastic | #8B6B4A | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_D_DIGPIT | MUS_D_DINO | Fossil dig pit (sand; 3 dig spots) | Objective | 16,1,16 | -137,0.5,75 | 0 | Sand | #E3C98F | N | Dig | Obj_FossilDig | 1 | 0,0 | Objective MU02 |
| MUS_D_PTERA | MUS_D_DINO | PTERANODON trio (hanging) | Hanging | 30,8,20 | -100,30,85 | 0 | Slate | #D8CFC0 | N | - | PteraSway | 1 | 0,0 |  |
| MUS_D_POSTS | MUS_D_DINO | Balcony support post | Fixture | 1,24,1 | -62,12,-20 | 0 | Metal | #3A3F47 | Y | - | - | 7 | 0,20 | Z -20..100 |
| MUS_D_SIGN | MUS_D_DINO | Exhibit plaque stand | Signage | 3,4,0.3 | -86,2,70 | 0 | Wood | #5C3A21 | N | Read | NPCLook | 1 | 0,0 |  |
| MUS_D_EXITBAR | MUS_D_DINO | Emergency push bar | Objective | 1,4,6 | -148.5,2,40 | 0 | Metal | #C0392B | N | ForceExit | ExitDoorController | 1 | 0,0 | Exit Q5 |
| MUS_D_BALCRAIL | MUS_D_BALC | Overlook railing | Railing | 0.4,3.5,140 | -62,25.75,40 | 0 | Metal | #3A3F47 | Y | - | - | 1 | 0,0 |  |
| MUS_D_BALCSCOPE | MUS_D_BALC | Viewing binocular | Interactive | 2,5,2 | -51.5,26.5,20 | 0 | Metal | #C9A227 | Y | LookThrough | ZoomView | 1 | 0,0 |  |
| MUS_H_PENDULUM | MUS_H_SCIENCE | Foucault pendulum (swinging bob) | Fixture | 10,23,10 | 0,11.5,5 | 0 | Metal | #C9A227 | P | Watch | PendulumSwing | 1 | 0,0 | NPC-avoid; players pass through bob |
| MUS_H_PLASMA | MUS_H_SCIENCE | Plasma orb station | Objective | 8,6,8 | -25,3,25 | 0 | Glass | #9B59B6 | Y | ChargeOrb | Obj_PlasmaCharge | 1 | 0,0 | Objective MU11 |
| MUS_H_WIND | MUS_H_SCIENCE | Wind tunnel booth | Fixture | 10,10,8 | 25,5,25 | 0 | Glass | #BFE3F0 | Y | TryWind | NPCIdle | 1 | 0,0 |  |
| MUS_H_BUBBLE | MUS_H_SCIENCE | Giant bubble lab | Fixture | 8,4,8 | -25,2,-15 | 0 | SmoothPlastic | #1FA3A3 | Y | MakeBubble | NPCIdle | 1 | 0,0 |  |
| MUS_H_MAZE | MUS_H_SCIENCE | Mirror light maze (enterable) | Hide | 10,9,8 | 25,4.5,-15 | 0 | Glass | #DDEEF5 | Y | EnterMaze | Hide_Tunnel | 1 | 0,0 | Mirrors show 4 copies of whoever is inside |
| MUS_H_GEARWALL | MUS_H_SCIENCE | Gear wall (turnable cranks) | WallDecor | 20,10,0.5 | 0,6,-29.6 | 0 | Metal | #B8BDC4 | N | TurnCrank | NPCIdle | 1 | 0,0 |  |
| MUS_F_ROCKET | MUS_F_SPACE | Rocket AURORA V (standing; landmark) | Fixture | 12,38,12 | 100,19,-50 | 0 | Metal | #F4F1EA | Y | Inspect | NPCLook | 1 | 0,0 | Fictional 3-stage rocket; red fins; steam vents at base |
| MUS_F_LANDER | MUS_F_SPACE | Lunar lander HERON | Fixture | 14,12,14 | 75,6,-80 | 0 | Foil | #D4A017 | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_F_ROVER | MUS_F_SPACE | Mars rover PATHMAKER | Fixture | 10,6,8 | 130,3,-88 | 0 | Metal | #B8BDC4 | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_F_MODULE | MUS_F_SPACE | Space station module walk-through | Hide | 24,10,12 | 125,5,-45 | 0 | Metal | #DDE3E8 | Y | EnterModule | Hide_Tunnel | 1 | 0,0 |  |
| MUS_F_ORBITER | MUS_F_SPACE | Orbiter shuttle KESTREL (hanging) | Hanging | 30,8,16 | 120,30,-10 | 0 | SmoothPlastic | #F4F1EA | N | - | - | 1 | 0,0 |  |
| MUS_F_PLANETS | MUS_F_SPACE | Planet plinth (8 planets incl. fictional 9th) | Fixture | 4,6,4 | 146,3,-95 | 0 | Marble | #2E3138 | Y | Inspect | NPCLook | 8 | 0,12 |  |
| MUS_F_SUITS | MUS_F_SPACE | Spacesuit display case | Fixture | 4,8,3 | 60,4,-99.5 | 0 | Glass | #DDEEF5 | Y | Inspect | NPCLook | 4 | 8,0 |  |
| MUS_F_MISSION | MUS_F_SPACE | Mission control console (launch sim) | Objective | 8,4,3 | 58,2,-30 | 0 | SmoothPlastic | #2E3138 | Y | StartLaunchSim | Obj_LaunchSim | 1 | 0,0 | Objective MU03 (smoke + countdown) |
| MUS_F_STARFIELD | MUS_F_SPACE | Starfield ceiling (fiber optic) | Ceiling | 100,1,112 | 100,39.5,-46 | 0 | Neon | #0B1026 | N | - | - | 1 | 0,0 |  |
| MUS_E_GATEL | MUS_E_ANCIENT | Temple gate pillar (left) | Fixture | 6,16,6 | 91,8,70 | 0 | Sandstone | #C9A66B | Y | - | - | 1 | 0,0 |  |
| MUS_E_GATER | MUS_E_ANCIENT | Temple gate pillar (right) | Fixture | 6,16,6 | 109,8,70 | 0 | Sandstone | #C9A66B | Y | - | - | 1 | 0,0 |  |
| MUS_E_LINTEL | MUS_E_ANCIENT | Gate lintel with carved sun | Hanging | 24,4,6 | 100,18,70 | 0 | Sandstone | #C9A66B | N | - | - | 1 | 0,0 |  |
| MUS_E_SARC | MUS_E_ANCIENT | Sarcophagus in glass case | Fixture | 6,8,12 | 75,4,90 | 0 | Glass | #C9A227 | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_E_STONE | MUS_E_ANCIENT | KAELITH calendar stone (rotating rings) | Objective | 10,10,3 | 125,5,90 | 0 | Slate | #7D7461 | Y | AlignRings | Obj_CalendarStone | 1 | 0,0 | Objective MU05 |
| MUS_E_POTTERY | MUS_E_ANCIENT | Pottery display case | Fixture | 10,6,3 | 65,3,12.5 | 0 | Glass | #DDEEF5 | Y | Inspect | NPCLook | 2 | 60,0 |  |
| MUS_E_WARRIOR | MUS_E_ANCIENT | Bronze warrior statue (fictional) | Fixture | 4,10,4 | 140,5,30 | 0 | Metal | #8C6A3F | Y | Inspect | NPCLook | 4 | 0,20 | Z 30 50 70 90 |
| MUS_E_MOSAIC | MUS_E_ANCIENT | River-delta floor mosaic | Decal | 40,0.1,30 | 100,0.05,40 | 0 | Slate | #2E6E8E | N | - | - | 1 | 0,0 |  |
| MUS_E_EXITBAR | MUS_E_ANCIENT | Emergency push bar | Objective | 1,4,6 | 148.5,2,62 | 0 | Metal | #C0392B | N | ForceExit | ExitDoorController | 1 | 0,0 | Exit Q3 |
| MUS_G_PART1 | MUS_G_ART | Freestanding gallery wall | Fixture | 1,12,25 | 100,30,42.5 | 0 | SmoothPlastic | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| MUS_G_PART2 | MUS_G_ART | Freestanding gallery wall | Fixture | 1,12,25 | 100,30,77.5 | 0 | SmoothPlastic | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| MUS_G_BENCH | MUS_G_ART | Gallery bench | Furniture | 8,3.5,3 | 75,25.75,60 | 0 | Wood | #C8A27A | Y | Sit|Look | SeatController | 1 | 0,0 |  |
| MUS_G_SCULPT1 | MUS_G_ART | Sculpture THE LISTENING STONE | Fixture | 4,9,4 | 80,28.5,40 | 0 | Marble | #F4F1EA | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_G_SCULPT2 | MUS_G_ART | Sculpture COPPER TIDE | Fixture | 4,9,4 | 140,28.5,90 | 0 | Metal | #B87333 | Y | Inspect | NPCLook | 1 | 0,0 |  |
| MUS_G_PAINT_W | MUS_G_ART | Painting set (west wall) | WallDecor | 0.3,8,10 | 50.4,30,25 | 0 | Wood | #C9A227 | N | Inspect | NPCLook | 3 | 0,30 | 'Lanterns Over Quiet Harbor' / 'Seven Umbrellas' / 'Grandmother of Storms' |
| MUS_G_PAINT_E | MUS_G_ART | Painting set (east wall) | WallDecor | 0.3,8,10 | 149.6,30,25 | 0 | Wood | #C9A227 | N | Inspect | NPCLook | 3 | 0,30 | 'The Clockmaker's Garden' / 'Blue Fox at Noon' / 'Salt Road' |
| MUS_G_PAINT_P | MUS_G_ART | Painting on partition (both faces) | WallDecor | 1.6,8,10 | 100,30,42.5 | 0 | Wood | #C9A227 | N | Inspect | NPCLook | 2 | 0,35 | 'Orchard of Glass' / 'Night Tram to Velde' (one is the FORGERY for MU04) |
| MUS_P_CASE | MUS_P_VAULT | HEART OF VELLMAR gem in laser case (landmark) | Objective | 6,6,6 | 0,27,10 | 0 | Glass | #2B0F3A | Y | LiftGem | Obj_VaultHeist | 1 | 0,0 | Objective MU10; laser grid toggles every 4 s |
| MUS_P_LASER | MUS_P_VAULT | Laser grid floor emitters | Decal | 40,0.1,30 | 0,24.05,10 | 0 | Neon | #FF2D55 | N | - | LaserGrid | 1 | 0,0 | Crossing an active beam alerts Hunter (ping) |
| MUS_P_PEDESTAL | MUS_P_VAULT | Obsidian relic pedestal | Fixture | 4,6,4 | -30,27,25 | 0 | Slate | #1A1A1A | Y | Inspect | - | 4 | 20,0 | X -30 -10 10 30 (row Z 25) |
| MUS_UF_STAFFSPAWN | MUS_UF_STAFF | Staff NPC spawn | NPCSpawn | 2,5,2 | 25,26.5,-25 | 0 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 |  |
| MUS_M_MONWALL | MUS_M_SEC | CCTV monitor wall | WallDecor | 0.5,10,24 | -31.6,30,-44 | 0 | SmoothPlastic | #111111 | N | ViewCameras | CameraSystem | 1 | 0,0 |  |
| MUS_M_CONSOLE | MUS_M_SEC | Security console | Objective | 16,3.5,4 | -16,25.75,-52 | 0 | SmoothPlastic | #2E3138 | Y | LoopFootage | Obj_CCTVLoop | 1 | 0,0 | Objective MU06 |
| MUS_M_HUNTER | MUS_M_SEC | Hunter spawn (holding room) | Spawn | 2,5,2 | -16,26.5,-40 | 180 | Plastic | #C0392B | N | - | RoundManager | 1 | 0,0 |  |
| MUS_CUR_DESK | MUS_CURATOR | Curator desk + globe | Furniture | 8,3,4 | 16,25.5,-52 | 0 | Wood | #5C3A21 | Y | - | - | 1 | 0,0 |  |
| MUS_OFF_DESKS | MUS_OFFICES | Office desk pod | Furniture | 6,3,3 | -40,25.5,-90 | 0 | Wood | #C8A27A | Y | - | - | 3 | 10,0 |  |
| MUS_SRV_RACKS | MUS_SERVER | Server racks | Fixture | 20,10,3 | 30,29,-98 | 0 | Metal | #2E3138 | Y | - | - | 1 | 0,0 |  |
| MUS_GUARD_DESK | MUS_GUARD | Guard desk + radio | Furniture | 8,3,3 | -26,1.5,-50 | 0 | Wood | #5C3A21 | Y | - | - | 1 | 0,0 |  |
| MUS_GUARD_UNIF | MUS_GUARD | Guard uniform locker | Interactive | 4,7,2 | -29,3.5,-40 | 0 | Metal | #2E3138 | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Role GUARD |
| MUS_FA_BED | MUS_FIRSTAID | First aid cot (hide behind curtain) | Hide | 4,3,8 | 25,1.5,-50 | 0 | Fabric | #F4F1EA | Y | HideBehindCurtain | Hide_Curtain | 1 | 0,0 |  |
| MUS_LCK_BANK | MUS_LOCKERS | Locker bank | Hide | 2,8,30 | -48.5,4,-86 | 0 | Metal | #5A7D9A | Y | HideInLocker | Hide_Locker | 1 | 0,0 |  |
| MUS_LCK_TABLE | MUS_LOCKERS | Break table | Furniture | 8,3,8 | -40,1.5,-80 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 1 | 0,0 |  |
| MUS_LCK_UNIF | MUS_LOCKERS | Docent blazer rack | Interactive | 6,7,2 | -14,3.5,-100.5 | 0 | Metal | #B8BDC4 | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Role DOCENT |
| MUS_EL_BREAKER | MUS_ELECTRICAL | Main breaker panel | Objective | 12,8,2 | 42,4,-100 | 0 | Metal | #E67E22 | Y | ResetBreakers | Obj_Breaker | 1 | 0,0 | Objective MU01 |
| MUS_K_CRATE | MUS_K_LOAD | Shipping crate (enterable) | Hide | 6,6,6 | -140,3,-60 | 0 | WoodPlanks | #8B5E3C | Y | HideInCrate | Hide_Crate | 3 | 0,-12 | Z -60 -72 -84 |
| MUS_K_FORKLIFT | MUS_K_LOAD | Forklift | Prop | 4,7,8 | -110,3.5,-90 | 0 | Metal | #FFC845 | Y | - | - | 1 | 0,0 |  |
| MUS_K_KEYPAD | MUS_K_LOAD | Loading bay keypad | Objective | 1,3,1 | -106,4.5,-109 | 0 | Metal | #2E3138 | N | EnterCode | Obj_LoadingCode | 1 | 0,0 | Objective MU09 input |
| MUS_L_EASEL | MUS_L_RESTORE | Easel with damaged painting | Objective | 4,8,3 | -70,4,-60 | 0 | Wood | #8B5E3C | Y | RestorePainting | Obj_Restore | 1 | 0,0 | Objective MU04 (then hang in Art Gallery) |
| MUS_L_BENCH | MUS_L_RESTORE | Fossil prep workbench + UV lamp | Fixture | 14,4,5 | -70,2,-100 | 0 | WoodPlanks | #8B5E3C | Y | Prep | NPCWork | 1 | 0,0 |  |
| MUS_L_COAT | MUS_L_RESTORE | Lab coat hooks | Interactive | 6,7,2 | -88.5,3.5,-50 | 90 | Metal | #F4F1EA | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Role CONSERVATOR |
| MUS_O_STACKW | MUS_O_ARCHIVE | Rolling archive stack | Fixture | 2,10,14 | -44,-11,-90 | 0 | Metal | #8D8F91 | Y | Browse | NPCWork | 5 | 7,0 | X -44..-16 |
| MUS_O_STACKE | MUS_O_ARCHIVE | Rolling archive stack | Fixture | 2,10,14 | 16,-11,-90 | 0 | Metal | #8D8F91 | Y | Browse | NPCWork | 5 | 7,0 | X 16..44 |
| MUS_O_TERMINAL | MUS_O_ARCHIVE | Archive terminal (records) | Objective | 3,4,2 | 0,-14,-106 | 0 | SmoothPlastic | #2E3138 | Y | SearchRecords | Obj_LoadingCode | 1 | 0,0 | Objective MU07 (gives MU09 code) |
| MUS_O_READTABLE | MUS_O_READING | Reading table + green lamps | Furniture | 16,3,5 | 0,-14.5,-40 | 0 | Wood | #5C3A21 | Y | Read | NPCIdle | 1 | 0,0 |  |
| MUS_DS_CRATES | MUS_K_DEEP | Crate stack | Hide | 6,6,6 | -140,-13,-100 | 0 | WoodPlanks | #8B5E3C | Y | HideInCrate | Hide_Crate | 4 | 20,0 |  |
| MUS_DS_MUMMY | MUS_K_DEEP | Mummy crate (lid creaks) | Hide | 4,3,8 | -80,-14.5,-80 | 0 | WoodPlanks | #5C3A21 | Y | HideInSarcophagus | Hide_Crate | 1 | 0,0 |  |
| MUS_CV_JACKETS | MUS_O_COLD | Plaster fossil jackets on racks | Fixture | 40,6,4 | -120,-13,-34 | 0 | Concrete | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| MUS_PUMP | MUS_PUMP | Sump pumps (flood valve) | Objective | 12,6,6 | -70,-13,-48 | 0 | Metal | #4A6FA5 | Y | DrainSump | Obj_SteamValve | 1 | 0,0 | Objective MU08 |
| MUS_X_COLUMNS | MUS_X_PLAZA | Portico column (fluted) | Exterior | 4,20,4 | -25,10,118 | 0 | Marble | #E8DCC8 | Y | - | - | 6 | 10,0 |  |
| MUS_X_STEPS | MUS_X_PLAZA | Front steps (decorative 2-step plinth) | Exterior | 60,1,6 | 0,0.5,114 | 0 | Marble | #E8DCC8 | N | - | - | 1 | 0,0 | Walkable; height 1 (auto-climb) |
| MUS_X_SIGN | MUS_X_PLAZA | HALCYON MUSEUM letters | Exterior | 40,4,1 | 0,24,111 | 0 | Metal | #C9A227 | N | - | - | 1 | 0,0 |  |
| MUS_X_ESC_PLAZA | MUS_X_PLAZA | Escape zone Q1 | EscapeZone | 60,10,20 | 0,5,150 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MUS_X_ESC_DOCK | MUS_X_DOCK | Escape zone Q2 | EscapeZone | 40,10,20 | -120,5,-130 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MUS_X_ESC_E | MUS_X_EPAD_E | Escape zone Q3 | EscapeZone | 18,10,20 | 160,5,62 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MUS_X_ESC_NE | MUS_X_EPAD_NE | Escape zone Q4 | EscapeZone | 18,10,14 | 160,5,-106 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MUS_X_ESC_W | MUS_X_EPAD_W | Escape zone Q5 | EscapeZone | 18,10,20 | -160,5,40 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MUS_X_TRUCK | MUS_X_DOCK | Art transport truck | Exterior | 10,12,24 | -140,6,-135 | 0 | Metal | #2E3138 | Y | - | - | 1 | 0,0 |  |
| MUS_SPAWN_S01 | MUS_B_LOBBY | Survivor spawn S01 | Spawn | 2,5,2 | -14,2.5,88 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S02 | MUS_I_GIFT | Survivor spawn S02 | Spawn | 2,5,2 | -40,2.5,100 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S03 | MUS_J_CAFE | Survivor spawn S03 | Spawn | 2,5,2 | 40,2.5,100 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S04 | MUS_D_DINO | Survivor spawn S04 | Spawn | 2,5,2 | -75,2.5,70 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S05 | MUS_D_DINO | Survivor spawn S05 | Spawn | 2,5,2 | -130,2.5,60 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S06 | MUS_H_SCIENCE | Survivor spawn S06 | Spawn | 2,5,2 | 0,2.5,30 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S07 | MUS_E_ANCIENT | Survivor spawn S07 | Spawn | 2,5,2 | 100,2.5,40 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S08 | MUS_F_SPACE | Survivor spawn S08 | Spawn | 2,5,2 | 75,2.5,-20 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S09 | MUS_G_ART | Survivor spawn S09 | Spawn | 2,5,2 | 125,26.5,40 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S10 | MUS_UF_MEZZ | Survivor spawn S10 | Spawn | 2,5,2 | 0,26.5,50 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S11 | MUS_D_BALC | Survivor spawn S11 | Spawn | 2,5,2 | -57,26.5,80 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_SPAWN_S12 | MUS_F_SPACE | Survivor spawn S12 | Spawn | 2,5,2 | 130,2.5,-20 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MUS_E_TOMB | MUS_E_ANCIENT | Replica tomb alcove (enter; torch-lit) | Hide | 10,8,8 | 65,4,30 | 0 | Sandstone | #B8925A | Y | EnterTomb | Hide_Tunnel | 1 | 0,0 | Public hide added in balance pass |
| MUS_D_NEST | MUS_D_DINO | Dino egg nest diorama (crawl behind) | Hide | 10,4,8 | -80,2,-20 | 0 | Sand | #C9A66B | Y | HideBehind | Hide_Curtain | 1 | 0,0 | Public hide added in balance pass |
| MUS_F_CAPSULE | MUS_F_SPACE | Return capsule CINDER (climb in) | Hide | 8,7,8 | 130,3.5,-72 | 0 | Metal | #5F6670 | Y | ClimbIn | Hide_Crate | 1 | 0,0 | Public hide added in balance pass |
| MUS_G_ARTCRATE | MUS_G_ART | Open art shipping crate (step in) | Hide | 6,6,6 | 142,27,20 | 0 | WoodPlanks | #8B5E3C | Y | HideInCrate | Hide_Crate | 1 | 0,0 | Public hide added in balance pass |
