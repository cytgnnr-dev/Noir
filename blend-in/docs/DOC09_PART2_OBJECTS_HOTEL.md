# DOC09 Object Inventory & Placement Database - Part 2: GRAND HOTEL

Status: **Specified**. Source of truth: `data/objects_hotel.csv` (this file is generated). Not implemented, not tested.

Rows: 394 | Instances after Count expansion: 437


## Instances per category

| Category | Instances |
|---|---|
| Ceiling | 2 |
| Decal | 5 |
| EscapeZone | 5 |
| Exterior | 3 |
| Fixture | 46 |
| Furniture | 179 |
| Hanging | 4 |
| Hide | 106 |
| Interactive | 5 |
| Light | 2 |
| NPCSpawn | 1 |
| Objective | 16 |
| Prop | 4 |
| Railing | 5 |
| Spawn | 13 |
| Stair | 4 |
| WallDecor | 36 |
| Water | 1 |

## Placement table

Columns as in the CSV. Y = centre height. Collide: Y = solid, N = non-colliding, P = players pass, NPC avoid / water.

| ObjID | Room | Name | Cat | Size X,Y,Z | Pos X,Y,Z | Rot | Material | Colour | Coll | Interact | Script | Count | Step X,Z | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HOT_B_STAIR_C | HOT_B_LOBBY | Imperial staircase - central flight (12 risers) | Stair | 16,12,18 | 0,6,53 | 0 | Marble | #F4F1EA | Y | - | - | 1 | 0,0 | Foot at Z 62 (Y0) rising north to landing; red runner carpet #8E1B2C; brass rods |
| HOT_B_STAIR_L | HOT_B_LOBBY | Imperial staircase - landing (Y12) | Stair | 48,12,8 | 0,6,40 | 0 | Marble | #F4F1EA | Y | - | - | 1 | 0,0 | Underside enclosed (concierge store) |
| HOT_B_STAIR_W | HOT_B_LOBBY | Imperial staircase - west flight (12 risers) | Stair | 8,24,18 | -20,12,27 | 0 | Marble | #F4F1EA | Y | - | - | 1 | 0,0 | Rises north from landing (Z 36) to gallery (Z 18 Y24) |
| HOT_B_STAIR_E | HOT_B_LOBBY | Imperial staircase - east flight (12 risers) | Stair | 8,24,18 | 20,12,27 | 0 | Marble | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| HOT_B_CHANDELIER | HOT_B_LOBBY | AURELIA grand chandelier (landmark) | Hanging | 16,10,16 | 0,33,62 | 0 | Glass | #FFE9B0 | N | - | ChandelierFX | 1 | 0,0 | Crystal tiers; PointLight Range 60 Brightness 1.5 warm; flickers when Hunter uses Blackout |
| HOT_C_DESK | HOT_B_LOBBY | Reception desk (marble + brass) | Fixture | 4,4,16 | -40,2,26 | 0 | Marble | #E8DCC8 | Y | CheckIn | ReceptionService | 1 | 0,0 | Staff side west; 2 terminals; service bell |
| HOT_C_STAFFSPAWN | HOT_B_LOBBY | NPC spawn - receptionists | NPCSpawn | 2,5,2 | -46,2.5,26 | 90 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 |  |
| HOT_C_KEYBOARD | HOT_B_LOBBY | Key cubby wall behind desk | WallDecor | 0.5,8,14 | -49.6,6,26 | 0 | Wood | #8B5E3C | N | PickMasterKey | Obj_Keycard | 1 | 0,0 | Objective HO04 candidate A (key board behind reception) |
| HOT_B_COL | HOT_B_LOBBY | Gallery column west (marble) | Fixture | 3,24,3 | -42,12,40 | 0 | Marble | #E8DCC8 | Y | - | - | 2 | 0,20 | Z 40 and 60 |
| HOT_B_COLE | HOT_B_LOBBY | Gallery column east (marble) | Fixture | 3,24,3 | 42,12,40 | 0 | Marble | #E8DCC8 | Y | - | - | 2 | 0,20 |  |
| HOT_D_SOFA | HOT_B_LOBBY | Velvet sofa (lounge) | Furniture | 10,4,4 | 45,2,30 | 90 | Fabric | #2E5E4E | Y | Sit | SeatController | 1 | 0,0 | Faces west |
| HOT_D_TABLE | HOT_B_LOBBY | Lounge coffee table | Furniture | 4,2,6 | 39,1,30 | 0 | Marble | #E8DCC8 | Y | - | - | 1 | 0,0 |  |
| HOT_D_ARMCH | HOT_B_LOBBY | Wingback armchair | Furniture | 3,4,3 | 39,2,22 | 180 | Fabric | #2E5E4E | Y | Sit|Read | SeatController | 2 | 0,16 | Z 22 and 38 |
| HOT_D_PIANOBAR | HOT_B_LOBBY | Lobby newspaper stand | Fixture | 3,5,2 | 47,2.5,70 | 0 | Wood | #8B5E3C | Y | ReadPaper | NPCIdle | 1 | 0,0 |  |
| HOT_B_LUGCART | HOT_B_LOBBY | Brass luggage cart | Prop | 3,6,5 | -44,3,74 | 0 | Metal | #C9A227 | Y | PushCart | DisguiseProp | 1 | 0,0 | Pushing it sets role BELLHOP-like behaviour |
| HOT_B_RUG | HOT_B_LOBBY | Round medallion rug | Decal | 30,0.1,30 | 0,0.05,64 | 0 | Fabric | #8E1B2C | N | - | - | 1 | 0,0 |  |
| HOT_B_PLANTER | HOT_B_LOBBY | Brass urn with palm | Furniture | 4,12,4 | -20,6,77 | 0 | Metal | #C9A227 | Y | - | - | 2 | 40,0 |  |
| HOT_B_MOBILE | HOT_B_LOBBY | Skylight dome (glass + steel) | Ceiling | 60,1,50 | 0,39.5,50 | 0 | Glass | #BFE3F0 | N | - | - | 1 | 0,0 |  |
| HOT_E_TABLE | HOT_E_REST | Dining table set (4 chairs; linen) | Furniture | 8,3,8 | -105,1.5,25 | 0 | Wood | #F4F1EA | Y | Sit|Eat | SeatController | 3 | 0,20 | X -105: Z 25 45 65 |
| HOT_E_TABLE2 | HOT_E_REST | Dining table set (4 chairs; linen) | Furniture | 8,3,8 | -85,1.5,25 | 0 | Wood | #F4F1EA | Y | Sit|Eat | SeatController | 3 | 0,20 | X -85: Z 25 45 65 |
| HOT_E_BAR | HOT_E_REST | Bar counter + back bar | Fixture | 30,4,4 | -95,2,77 | 0 | Wood | #5C3A21 | Y | OrderDrink | FoodCounter | 1 | 0,0 |  |
| HOT_E_HOST | HOT_E_REST | Host stand | Fixture | 2,4,2 | -56,2,40 | 0 | Wood | #5C3A21 | Y | AskTable | NPCIdle | 1 | 0,0 |  |
| HOT_E_PIANO | HOT_E_REST | Grand piano (player NPC) | Fixture | 6,4,6 | -112,2,16 | 0 | SmoothPlastic | #111111 | Y | PlayPiano | PianoMusic | 1 | 0,0 | Survivor may play (5 s melody) to blend; loud = Hunter hears in 60 studs |
| HOT_E_LAMPS | HOT_E_REST | Brass chandeliers | Light | 6,3,6 | -95,20,45 | 0 | Glass | #FFE9B0 | N | - | - | 2 | 20,0 |  |
| HOT_F_ISLAND | HOT_F_KITCHEN | Stainless prep island | Fixture | 16,4,5 | -95,2,-5 | 0 | Metal | #B8BDC4 | Y | Prep | NPCWork | 2 | 0,-20 | Z -5 and -25 |
| HOT_F_STOVES | HOT_F_KITCHEN | Range line (8 burners + flat top) | Objective | 20,4,4 | -108,2,-45.5 | 0 | Metal | #5A5F66 | Y | ShutGasMain | Obj_GasMain | 1 | 0,0 | Objective HO05 (gas main valve on its end) |
| HOT_F_WALKIN | HOT_F_KITCHEN | Walk-in cooler (enterable) | Hide | 10,10,10 | -70,5,-42 | 0 | Metal | #DDE3E8 | Y | EnterCooler | Hide_WalkIn | 1 | 0,0 | Cold breath VFX while inside |
| HOT_F_DISH | HOT_F_KITCHEN | Dish station | Fixture | 4,4,14 | -117.5,2,-20 | 0 | Metal | #B8BDC4 | Y | WashDishes | NPCWork | 1 | 0,0 |  |
| HOT_F_UNIFORM | HOT_F_KITCHEN | Chef whites rack | Interactive | 4,7,2 | -117.5,3.5,5 | 0 | Metal | #F4F1EA | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Role CHEF |
| HOT_R_WATER | HOT_R_POOL | Pool basin (water surface) | Water | 40,0.5,40 | 90,0.25,45 | 0 | Glass | #3FB6E8 | P | Swim | PoolWater | 1 | 0,0 | Basin depth 6 (cut into slab); swimming slows to 8 studs/s; NPCs avoid |
| HOT_R_LOUNGER | HOT_R_POOL | Sun lounger (teak) | Furniture | 3,2,6 | 66,1,75 | 0 | WoodPlanks | #C8A27A | Y | LieDown | SeatController | 6 | 8,0 |  |
| HOT_R_LIFEGUARD | HOT_R_POOL | Lifeguard chair | Fixture | 4,8,4 | 55,4,25 | 0 | WoodPlanks | #F4F1EA | Y | Climb | NPCIdle | 1 | 0,0 |  |
| HOT_R_TOWELS | HOT_R_POOL | Towel station | Interactive | 6,4,3 | 85,2,13 | 0 | Wood | #F4F1EA | Y | TakeTowel | DisguiseProp | 1 | 0,0 | Towel prop = role SWIMMER (allowed wet footprints) |
| HOT_R_GLASSROOF | HOT_R_POOL | Glass barrel roof | Ceiling | 70,1,70 | 85,23.5,45 | 0 | Glass | #BFE3F0 | N | - | - | 1 | 0,0 |  |
| HOT_S_DESK | HOT_SPA_LOBBY | Spa reception desk (stone) | Fixture | 10,4,3 | 45,2,8 | 0 | Slate | #9DB4A9 | Y | BookTreatment | ReceptionService | 1 | 0,0 |  |
| HOT_S_BED | HOT_S_SPA | Treatment bed | Furniture | 3,3,7 | 100,1.5,-5 | 0 | Fabric | #F4F1EA | Y | LieDown | SeatController | 3 | 8,0 |  |
| HOT_S_SAUNA | HOT_S_SPA | Sauna cabin (cedar) | Hide | 12,9,10 | 110,4.5,-40 | 0 | WoodPlanks | #B5835A | Y | EnterSauna | Hide_Sauna | 1 | 0,0 | Steam hides silhouette from Hunter scan |
| HOT_S_ROBES | HOT_S_SPA | Robe rack | Interactive | 6,7,2 | 75,3.5,-46 | 0 | Wood | #F4F1EA | Y | TakeRobe | DisguiseUniform | 1 | 0,0 | Role SPA_GUEST |
| HOT_S_FOUNT | HOT_S_SPA | Zen water wall | WallDecor | 10,10,0.5 | 90,5,9.5 | 0 | Slate | #6E8B7E | N | - | - | 1 | 0,0 |  |
| HOT_ICE_MACH | HOT_ICE_GF | Ice + vending machines | Fixture | 12,8,3 | 31.5,4,-30 | 0 | Metal | #B8BDC4 | Y | BuySnack | NPCIdle | 1 | 0,0 |  |
| HOT_BELL_RACK | HOT_BELL | Luggage storage shelves | Fixture | 18,8,3 | -31.5,4,-29.5 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_O_CART | HOT_O_HKSTOR | Housekeeping cart (hide in hamper) | Hide | 4,5,7 | -34,2.5,-40 | 90 | Plastic | #F4F1EA | Y | HideInHamper | Hide_Hamper | 2 | 12,0 |  |
| HOT_O_SHELF | HOT_O_HKSTOR | Linen shelving | Fixture | 2,10,14 | -40,5,-40 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_O_UNIFORM | HOT_O_HKSTOR | Housekeeping uniform rack | Interactive | 6,7,2 | -24,3.5,-33.5 | 0 | Metal | #B8BDC4 | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Role HOUSEKEEPER (staff areas allowed) |
| HOT_LUG_SHELF | HOT_LUGGAGE | Suitcase rack | Fixture | 3,8,14 | 40,4,-40 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_LUG_TRUNK | HOT_LUGGAGE | Steamer trunk (enterable) | Hide | 6,4,4 | 30,2,-36 | 0 | Wood | #5C3A21 | Y | HideInTrunk | Hide_Crate | 1 | 0,0 |  |
| HOT_T_MONWALL | HOT_T_SEC | CCTV monitor wall | WallDecor | 24,10,2 | -35,5,-78.5 | 0 | SmoothPlastic | #111111 | N | ViewCameras | CameraSystem | 1 | 0,0 |  |
| HOT_T_CONSOLE | HOT_T_SEC | Security console | Objective | 20,3.5,4 | -35,1.75,-73 | 0 | SmoothPlastic | #2E3138 | Y | LoopFootage | Obj_CCTVLoop | 1 | 0,0 | Objective HO06 |
| HOT_T_HUNTER | HOT_T_SEC | Hunter spawn (holding room) | Spawn | 2,5,2 | -35,2.5,-63 | 180 | Plastic | #C0392B | N | - | RoundManager | 1 | 0,0 |  |
| HOT_N_TABLE | HOT_N_BREAK | Break table set | Furniture | 8,3,8 | -72,1.5,-72 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 1 | 0,0 |  |
| HOT_N_COFFEE | HOT_N_BREAK | Coffee machine counter | Fixture | 8,4,3 | -56,2,-78 | 0 | SmoothPlastic | #2E3138 | Y | MakeCoffee | NPCIdle | 1 | 0,0 |  |
| HOT_N_ROTA | HOT_N_BREAK | Staff rota board (door codes) | Objective | 0.3,4,4 | -79.2,5,-66 | 0 | SmoothPlastic | #F4F1EA | N | ReadRota | Obj_RotaCode | 1 | 0,0 | Objective HO09 (code for receiving door) |
| HOT_LCK_BANK | HOT_LOCKERS | Locker bank | Hide | 30,8,2 | 0,4,-78.5 | 0 | Metal | #5A7D9A | Y | HideInLocker | Hide_Locker | 1 | 0,0 |  |
| HOT_ENG_BENCH | HOT_ENGINEER | Workbench + tools | Fixture | 14,4,4 | 40,2,-77 | 0 | WoodPlanks | #8B5E3C | Y | - | - | 1 | 0,0 |  |
| HOT_ENG_FUSE | HOT_ENGINEER | Fuse drawer (fuse pickup) | Objective | 3,4,3 | 56,2,-66 | 0 | Metal | #E67E22 | Y | TakeFuse | Obj_Fuse | 1 | 0,0 | Objective HO03 pickup (carry to HOT_AV_RACK on F2) |
| HOT_PLANT_PUMP | HOT_PLANT | Pool pump + filter tanks | Objective | 16,8,8 | 75,4,-70 | 0 | Metal | #4A6FA5 | Y | ShutPump | Obj_PoolPump | 1 | 0,0 | Objective HO02 (pool wave machine stops; fog vents into pool hall for 20 s) |
| HOT_PLANT_BAR | HOT_PLANT | Emergency exit push bar | Objective | 1,4,6 | 118.5,2,-68 | 0 | Metal | #C0392B | N | ForceExit | ExitDoorController | 1 | 0,0 | Exit V1 |
| HOT_RCV_PALLET | HOT_RECEIVING | Pallets of supplies | Hide | 4,5,4 | -110,2.5,-75 | 0 | WoodPlanks | #C49A6C | Y | HideBehind | Hide_Crate | 3 | 8,0 |  |
| HOT_RCV_KEYPAD | HOT_RECEIVING | Roll-up door keypad | Objective | 1,3,1 | -119,4.5,-58 | 0 | Metal | #2E3138 | N | EnterCode | Obj_RotaCode | 1 | 0,0 | Objective HO09 input |
| HOT_GAL_RAILW | HOT_GAL | Gallery balustrade west (brass + glass) | Railing | 0.4,3.5,62 | -42,25.75,49 | 0 | Glass | #C9A227 | Y | - | - | 1 | 0,0 | Z 18..80 |
| HOT_GAL_RAILE | HOT_GAL | Gallery balustrade east | Railing | 0.4,3.5,62 | 42,25.75,49 | 0 | Glass | #C9A227 | Y | - | - | 1 | 0,0 |  |
| HOT_GAL_RAILN1 | HOT_GAL | Gallery balustrade north (west part) | Railing | 17.6,3.5,0.4 | -33,25.75,18 | 0 | Glass | #C9A227 | Y | - | - | 1 | 0,0 | X -41.8..-24.2 (gap = stair arrival X -24..-16) |
| HOT_GAL_RAILN2 | HOT_GAL | Gallery balustrade north (middle) | Railing | 31.6,3.5,0.4 | 0,25.75,18 | 0 | Glass | #C9A227 | Y | - | - | 1 | 0,0 | X -15.8..15.8 |
| HOT_GAL_RAILN3 | HOT_GAL | Gallery balustrade north (east part) | Railing | 17.6,3.5,0.4 | 33,25.75,18 | 0 | Glass | #C9A227 | Y | - | - | 1 | 0,0 |  |
| HOT_GAL_PORTRAIT | HOT_GAL | Portrait gallery (founders; original) | WallDecor | 0.3,6,4 | -49.6,29,24 | 0 | Wood | #5C3A21 | N | Inspect | - | 4 | 0,14 | Paintings of fictional founders 'Aurelia & Tomas Grand' |
| HOT_Q_STAGE | HOT_Q_BALLROOM | Ballroom stage | Fixture | 11,3,20 | -114,25.5,45 | 0 | WoodPlanks | #5C3A21 | Y | Perform | NPCIdle | 1 | 0,0 |  |
| HOT_Q_TABLE | HOT_Q_BALLROOM | Round banquet table (8 chairs) | Furniture | 8,3,8 | -92,25.5,20 | 0 | Fabric | #F4F1EA | Y | Sit|Eat | SeatController | 2 | 24,0 |  |
| HOT_Q_TABLE2 | HOT_Q_BALLROOM | Round banquet table (8 chairs) | Furniture | 8,3,8 | -92,25.5,70 | 0 | Fabric | #F4F1EA | Y | Sit|Eat | SeatController | 2 | 24,0 |  |
| HOT_Q_DANCE | HOT_Q_BALLROOM | Dance floor (parquet) | Decal | 30,0.1,30 | -80,24.05,45 | 0 | WoodPlanks | #B5835A | N | Dance | DanceFloor | 1 | 0,0 | NPCs dance here during 'Gala' event |
| HOT_Q_CHAND | HOT_Q_BALLROOM | Crystal chandelier | Hanging | 8,4,8 | -85,37,25 | 0 | Glass | #FFE9B0 | N | - | - | 3 | 0,20 |  |
| HOT_Q_DJ | HOT_Q_BALLROOM | Sound desk (music override) | Objective | 6,4,3 | -104,26,60 | 0 | SmoothPlastic | #2E3138 | Y | PlayMusic | Obj_GalaMusic | 1 | 0,0 | Objective HO07 |
| HOT_Q_PANTRYSH | HOT_Q_PANTRY | Banquet shelving + hot boxes | Fixture | 30,8,3 | -95,28,-46 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| HOT_Q_CARTS | HOT_Q_PANTRY | Banquet cart with cloth (hide under) | Hide | 4,4,7 | -80,26,-30 | 0 | Metal | #F4F1EA | Y | HideUnderCart | Hide_UnderBed | 2 | 10,0 |  |
| HOT_Q_FOYERSOFA | HOT_Q_FOYER | Foyer settee | Furniture | 10,4,3 | -100,26,-17 | 0 | Fabric | #8E1B2C | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_P_TABLEA | HOT_P_CONF_A | Boardroom table (16 seats) | Furniture | 30,3,8 | 85,25.5,62 | 0 | Wood | #5C3A21 | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_P_SCREENA | HOT_P_CONF_A | Projector screen | WallDecor | 0.3,8,14 | 119.6,30,62 | 0 | SmoothPlastic | #F4F1EA | N | - | - | 1 | 0,0 |  |
| HOT_P_TABLEB | HOT_P_CONF_B | Boardroom table (16 seats) | Furniture | 30,3,8 | 85,25.5,28 | 0 | Wood | #5C3A21 | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_P_PROJ | HOT_P_CONF_B | Projector laptop (slideshow) | Objective | 2,1,2 | 100,27.5,28 | 0 | SmoothPlastic | #2E3138 | N | StartSlideshow | Obj_Slideshow | 1 | 0,0 | Objective HO08 (sits on table B) |
| HOT_P_BIZDESK | HOT_P_BIZ | Business desk with PC | Furniture | 6,3,3 | 80,25.5,-40 | 0 | Wood | #8B5E3C | Y | UsePC | NPCIdle | 3 | 15,0 |  |
| HOT_P_BIZSOFA | HOT_P_BIZ | Club chair pair | Furniture | 8,4,3 | 90,26,0 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_AV_RACK | HOT_AV | AV rack | Fixture | 10,8,3 | 24,28,-46 | 0 | Metal | #2E3138 | Y | InstallFuse | Obj_Fuse | 1 | 0,0 | Objective HO03 install point (restores ballroom lights + gallery) |
| HOT_C3_CONSOLE | HOT_J_CORR3 | Corridor console table + vase | Furniture | 6,3,1.5 | -95,41.5,-18.5 | 0 | Wood | #8B5E3C | Y | - | - | 2 | 180,0 | X -95 and 85 (between doors) |
| HOT_C3_RUNNER | HOT_J_CORR3 | Carpet runner (Ocean wave pattern) | Decal | 240,0.1,8 | 0,40.05,-15 | 0 | Fabric | #2E6E8E | N | - | - | 1 | 0,0 |  |
| HOT_C3_HKCART | HOT_J_CORR3 | Housekeeping cart (parked) | Hide | 7,5,3 | 105,42.5,-17.9 | 0 | Plastic | #F4F1EA | Y | HideInHamper | Hide_Hamper | 1 | 0,0 |  |
| HOT_C4_RUNNER | HOT_J_CORR4 | Carpet runner (Gold damask) | Decal | 160,0.1,8 | 0,56.05,-15 | 0 | Fabric | #B08D3C | N | - | - | 1 | 0,0 |  |
| HOT_ICE3 | HOT_NOOKE3 | Ice machine | Fixture | 6,6,3 | 38,43,-30 | 0 | Metal | #B8BDC4 | Y | GetIce | NPCIdle | 1 | 0,0 |  |
| HOT_ICE4 | HOT_NOOKE4 | Ice machine | Fixture | 6,6,3 | 38,59,-30 | 0 | Metal | #B8BDC4 | Y | GetIce | NPCIdle | 1 | 0,0 |  |
| HOT_CHUTE3_H | HOT_CHUTE3 | Laundry chute hatch (slide to B1) | Objective | 4,4,1 | 24,42,-47 | 0 | Metal | #8D8F91 | Y | UseChute | Obj_ChuteDrop | 1 | 0,0 | Objective HO12 (drop linen bag from HK cart; arrives in B1 laundry) |
| HOT_CHUTE4_H | HOT_CHUTE4 | Laundry chute hatch | Objective | 4,4,1 | 24,58,-47 | 0 | Metal | #8D8F91 | Y | UseChute | Obj_ChuteDrop | 1 | 0,0 | Objective HO12 (drop linen bag from HK cart; arrives in B1 laundry) |
| HOT_HK3_CART | HOT_O_HK3 | Linen shelving | Fixture | 30,10,2 | -24,45,-46.5 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_HK4_CART | HOT_O_HK4 | Linen shelving | Fixture | 30,10,2 | -24,61,-46.5 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_HK4_KEY | HOT_O_HK4 | Master key candidate (hook) | Objective | 1,1,1 | -30,56.5,-36 | 0 | Metal | #FFC845 | N | PickMasterKey | Obj_Keycard | 1 | 0,0 | Objective HO04 candidate B |
| HOT_SW_SOFA | HOT_I_SUITE_W | L-sofa (Aurora suite) | Furniture | 12,4,4 | -100,58,10 | 0 | Fabric | #3E2F5B | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_SW_COFFEE | HOT_I_SUITE_W | Coffee table (onyx) | Furniture | 6,2,3 | -100,57,3 | 0 | Marble | #2E3138 | Y | - | - | 1 | 0,0 |  |
| HOT_SW_PIANO | HOT_I_SUITE_W | White grand piano | Fixture | 6,4,8 | -113,58,-5 | 0 | SmoothPlastic | #F4F1EA | Y | PlayPiano | PianoMusic | 1 | 0,0 |  |
| HOT_SW_BAR | HOT_I_SUITE_W | Suite wet bar | Fixture | 10,4,3 | -88,58,15 | 0 | Marble | #E8DCC8 | Y | MixDrink | NPCIdle | 1 | 0,0 |  |
| HOT_SW_BED | HOT_I_SUITE_W | Canopy king bed | Hide | 12,3,12 | -105,57.5,-40 | 0 | Fabric | #3E2F5B | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 |  |
| HOT_SW_TUB | HOT_I_SUITE_W | Jacuzzi tub | Fixture | 8,3,8 | -88,57.5,-42 | 0 | Marble | #F4F1EA | Y | Relax | NPCIdle | 1 | 0,0 |  |
| HOT_SW_WARD | HOT_I_SUITE_W | Walk-in wardrobe unit | Hide | 2.5,8,8 | -118.25,60,-28 | 0 | Wood | #5C3A21 | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 |  |
| HOT_SW_SAFE | HOT_I_SUITE_W | Wall safe (master key candidate) | Objective | 2,2,1 | -118.5,61,-15 | 0 | Metal | #5A5F66 | N | CrackSafe | Obj_Keycard | 1 | 0,0 | Objective HO04 candidate C (3-digit dial minigame) |
| HOT_SE_SOFA | HOT_I_SUITE_E | L-sofa (Solstice suite) | Furniture | 12,4,4 | 100,58,10 | 0 | Fabric | #B5651D | Y | Sit | SeatController | 1 | 0,0 |  |
| HOT_SE_COFFEE | HOT_I_SUITE_E | Coffee table (travertine) | Furniture | 6,2,3 | 100,57,3 | 0 | Marble | #E8DCC8 | Y | - | - | 1 | 0,0 |  |
| HOT_SE_TELESCOPE | HOT_I_SUITE_E | Brass telescope at window | Interactive | 3,6,3 | 113,59,-5 | 0 | Metal | #C9A227 | Y | LookThrough | ZoomView | 1 | 0,0 |  |
| HOT_SE_BAR | HOT_I_SUITE_E | Suite wet bar | Fixture | 10,4,3 | 88,58,15 | 0 | Marble | #E8DCC8 | Y | MixDrink | NPCIdle | 1 | 0,0 |  |
| HOT_SE_BED | HOT_I_SUITE_E | Platform king bed | Hide | 12,3,12 | 105,57.5,-40 | 0 | Fabric | #B5651D | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 |  |
| HOT_SE_TUB | HOT_I_SUITE_E | Freestanding tub | Fixture | 8,3,8 | 88,57.5,-42 | 0 | Marble | #F4F1EA | Y | Relax | NPCIdle | 1 | 0,0 |  |
| HOT_SE_WARD | HOT_I_SUITE_E | Walk-in wardrobe unit | Hide | 2.5,8,8 | 118.25,60,-28 | 0 | Wood | #5C3A21 | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 |  |
| HOT_M_WASHER | HOT_M_LAUNDRY | Industrial washer | Fixture | 4,5,4 | -116,-13.5,-42 | 0 | Metal | #B8BDC4 | Y | LoadWasher | NPCWork | 6 | 0,6 | Z -42..-12 |
| HOT_M_DRYER | HOT_M_LAUNDRY | Industrial dryer (stacked) | Fixture | 4,8,4 | -116,-12,4 | 0 | Metal | #B8BDC4 | Y | LoadDryer | NPCWork | 1 | 0,0 |  |
| HOT_M_FOLD | HOT_M_LAUNDRY | Folding table | Fixture | 12,3,5 | -90,-14.5,-20 | 0 | Metal | #B8BDC4 | Y | FoldLinen | NPCWork | 2 | 0,20 | Z -20 and 0 |
| HOT_M_CART | HOT_M_LAUNDRY | Laundry cart (hide in linen) | Hide | 4,4,6 | -75,-14,-35 | 0 | Fabric | #F4F1EA | Y | HideInLinen | Hide_Hamper | 2 | 0,10 | Chute exit lands here |
| HOT_M_IRON | HOT_M_LAUNDRY | Steam press (objective) | Objective | 6,5,4 | -70,-13.5,0 | 0 | Metal | #5A5F66 | Y | FixSteamValve | Obj_SteamValve | 1 | 0,0 | Objective HO10 |
| HOT_U_VAN | HOT_U_GARAGE | Service van | Prop | 8,9,18 | -60,-11.5,50 | 0 | Metal | #F4F1EA | Y | HideBehind | - | 3 | 60,0 | X -60 0 60 |
| HOT_U_GATEPANEL | HOT_U_GARAGE | Garage gate control box | Objective | 2,5,2 | -117,-13.5,55 | 0 | Metal | #FFC845 | Y | OpenGarage | Obj_GarageGate | 1 | 0,0 | Objective HO11; opens exit V3 |
| HOT_U_CRATES | HOT_U_STORE | Storage crates | Hide | 5,5,5 | -30,-13.5,-42 | 0 | WoodPlanks | #8B5E3C | Y | HideInCrate | Hide_Crate | 3 | 8,0 |  |
| HOT_U_LINENSH | HOT_U_LINEN | Linen shelving | Fixture | 30,10,2 | 24,-11,-46.5 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| HOT_U_BOILER | HOT_U_MECH | Boilers (x2) | Fixture | 12,12,10 | 100,-10,-30 | 0 | Metal | #C0392B | Y | - | - | 2 | 0,20 | Z -30 and -10 |
| HOT_U_GENSET | HOT_U_GEN | Emergency generator | Objective | 20,10,12 | -90,-11,-70 | 0 | Metal | #27AE60 | Y | RestartGenerator | Obj_Generator | 1 | 0,0 | Objective HO01 |
| HOT_U_WINERACK | HOT_U_WINE | Wine racks + barrels | Hide | 40,8,3 | 90,-12,-78 | 0 | WoodPlanks | #5C3A21 | Y | HideBehind | Hide_Crate | 1 | 0,0 |  |
| HOT_U_COLDSH | HOT_U_COLD | Cold room shelving | Fixture | 40,8,3 | 30,-12,-78 | 0 | Metal | #DDE3E8 | Y | - | - | 1 | 0,0 |  |
| HOT_U_BINS | HOT_U_WASTE | Waste bins | Fixture | 30,5,4 | -30,-13.5,-77 | 0 | Plastic | #27AE60 | Y | - | - | 1 | 0,0 |  |
| HOT_X_FOUNTAIN | HOT_X_DRIVE | Driveway fountain with bronze swans (landmark) | Exterior | 20,10,20 | 0,5,122 | 0 | Marble | #E8DCC8 | Y | - | FountainFX | 1 | 0,0 |  |
| HOT_X_CANOPY | HOT_X_DRIVE | Porte-cochere canopy (glass on brass columns) | Exterior | 60,2,20 | 0,17,90 | 0 | Glass | #C9A227 | N | - | - | 1 | 0,0 | Columns at corners (non-blocking above 1 stud) |
| HOT_X_LIMO | HOT_X_DRIVE | Limousine (parked) | Exterior | 20,6,8 | -60,3,100 | 0 | SmoothPlastic | #111111 | Y | - | - | 1 | 0,0 |  |
| HOT_X_ESC_DRIVE | HOT_X_DRIVE | Escape zone V5 | EscapeZone | 40,10,10 | 0,5,144 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| HOT_X_ESC_YARD | HOT_X_SVCYARD | Escape zone V2 | EscapeZone | 30,10,30 | -140,5,-70 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| HOT_X_ESC_EPAD | HOT_X_EPAD | Escape zone V1 | EscapeZone | 18,10,14 | 130,5,-68 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| HOT_X_ESC_TERR | HOT_X_TERRACE | Escape zone V4 (terrace steps) | EscapeZone | 20,10,40 | -140,5,45 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| HOT_X_ESC_RAMP | HOT_X_RAMPTOP | Escape zone V3 | EscapeZone | 26,10,28 | -215,5,68 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| HOT_R301_BATH | HOT_H_301 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -115,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_WARD | HOT_H_301 | Wardrobe (double door) | Hide | 2.5,8,6 | -101.75,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_ARMCH | HOT_H_301 | Armchair | Furniture | 3,4,3 | -116,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_DESK | HOT_H_301 | Writing desk + lamp | Furniture | 2.5,3,6 | -101.75,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_DCHAIR | HOT_H_301 | Desk chair | Furniture | 2,4,2 | -104,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_BED | HOT_H_301 | King bed (hide under) | Hide | 10,3,12 | -110,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_NS_W | HOT_H_301 | Nightstand + lamp | Furniture | 2,2.5,2 | -117,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_NS_E | HOT_H_301 | Nightstand + phone | Furniture | 2,2.5,2 | -103,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R301_TV | HOT_H_301 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -115,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 301 |
| HOT_R302_BATH | HOT_H_302 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -95,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_WARD | HOT_H_302 | Wardrobe (double door) | Hide | 2.5,8,6 | -81.75,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_ARMCH | HOT_H_302 | Armchair | Furniture | 3,4,3 | -96,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_DESK | HOT_H_302 | Writing desk + lamp | Furniture | 2.5,3,6 | -81.75,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_DCHAIR | HOT_H_302 | Desk chair | Furniture | 2,4,2 | -84,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_BED | HOT_H_302 | King bed (hide under) | Hide | 10,3,12 | -90,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_NS_W | HOT_H_302 | Nightstand + lamp | Furniture | 2,2.5,2 | -97,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_NS_E | HOT_H_302 | Nightstand + phone | Furniture | 2,2.5,2 | -83,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R302_TV | HOT_H_302 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -95,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 302 |
| HOT_R303_BATH | HOT_H_303 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -75,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_WARD | HOT_H_303 | Wardrobe (double door) | Hide | 2.5,8,6 | -61.75,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_ARMCH | HOT_H_303 | Armchair | Furniture | 3,4,3 | -76,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_DESK | HOT_H_303 | Writing desk + lamp | Furniture | 2.5,3,6 | -61.75,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_DCHAIR | HOT_H_303 | Desk chair | Furniture | 2,4,2 | -64,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_BED | HOT_H_303 | King bed (hide under) | Hide | 10,3,12 | -70,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_NS_W | HOT_H_303 | Nightstand + lamp | Furniture | 2,2.5,2 | -77,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_NS_E | HOT_H_303 | Nightstand + phone | Furniture | 2,2.5,2 | -63,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R303_TV | HOT_H_303 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -75,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 303 |
| HOT_R304_BATH | HOT_H_304 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -115,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_WARD | HOT_H_304 | Wardrobe (double door) | Hide | 2.5,8,6 | -101.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_ARMCH | HOT_H_304 | Armchair | Furniture | 3,4,3 | -116,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_DESK | HOT_H_304 | Writing desk + lamp | Furniture | 2.5,3,6 | -101.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_DCHAIR | HOT_H_304 | Desk chair | Furniture | 2,4,2 | -104,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_BED | HOT_H_304 | King bed (hide under) | Hide | 10,3,12 | -110,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_NS_W | HOT_H_304 | Nightstand + lamp | Furniture | 2,2.5,2 | -117,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_NS_E | HOT_H_304 | Nightstand + phone | Furniture | 2,2.5,2 | -103,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R304_TV | HOT_H_304 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -115,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 304 |
| HOT_R305_BATH | HOT_H_305 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -95,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_WARD | HOT_H_305 | Wardrobe (double door) | Hide | 2.5,8,6 | -81.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_ARMCH | HOT_H_305 | Armchair | Furniture | 3,4,3 | -96,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_DESK | HOT_H_305 | Writing desk + lamp | Furniture | 2.5,3,6 | -81.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_DCHAIR | HOT_H_305 | Desk chair | Furniture | 2,4,2 | -84,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_BED | HOT_H_305 | King bed (hide under) | Hide | 10,3,12 | -90,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_NS_W | HOT_H_305 | Nightstand + lamp | Furniture | 2,2.5,2 | -97,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_NS_E | HOT_H_305 | Nightstand + phone | Furniture | 2,2.5,2 | -83,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R305_TV | HOT_H_305 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -95,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 305 |
| HOT_R306_BATH | HOT_H_306 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -75,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_WARD | HOT_H_306 | Wardrobe (double door) | Hide | 2.5,8,6 | -61.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_ARMCH | HOT_H_306 | Armchair | Furniture | 3,4,3 | -76,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_DESK | HOT_H_306 | Writing desk + lamp | Furniture | 2.5,3,6 | -61.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_DCHAIR | HOT_H_306 | Desk chair | Furniture | 2,4,2 | -64,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_BED | HOT_H_306 | King bed (hide under) | Hide | 10,3,12 | -70,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_NS_W | HOT_H_306 | Nightstand + lamp | Furniture | 2,2.5,2 | -77,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_NS_E | HOT_H_306 | Nightstand + phone | Furniture | 2,2.5,2 | -63,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R306_TV | HOT_H_306 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -75,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 306 |
| HOT_R307_BATH | HOT_H_307 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -55,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_WARD | HOT_H_307 | Wardrobe (double door) | Hide | 2.5,8,6 | -41.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_ARMCH | HOT_H_307 | Armchair | Furniture | 3,4,3 | -56,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_DESK | HOT_H_307 | Writing desk + lamp | Furniture | 2.5,3,6 | -41.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_DCHAIR | HOT_H_307 | Desk chair | Furniture | 2,4,2 | -44,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_BED | HOT_H_307 | King bed (hide under) | Hide | 10,3,12 | -50,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_NS_W | HOT_H_307 | Nightstand + lamp | Furniture | 2,2.5,2 | -57,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_NS_E | HOT_H_307 | Nightstand + phone | Furniture | 2,2.5,2 | -43,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R307_TV | HOT_H_307 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -55,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 307 |
| HOT_R308_BATH | HOT_H_308 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -35,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_WARD | HOT_H_308 | Wardrobe (double door) | Hide | 2.5,8,6 | -21.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_ARMCH | HOT_H_308 | Armchair | Furniture | 3,4,3 | -36,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_DESK | HOT_H_308 | Writing desk + lamp | Furniture | 2.5,3,6 | -21.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_DCHAIR | HOT_H_308 | Desk chair | Furniture | 2,4,2 | -24,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_BED | HOT_H_308 | King bed (hide under) | Hide | 10,3,12 | -30,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_NS_W | HOT_H_308 | Nightstand + lamp | Furniture | 2,2.5,2 | -37,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_NS_E | HOT_H_308 | Nightstand + phone | Furniture | 2,2.5,2 | -23,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R308_TV | HOT_H_308 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -35,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 308 |
| HOT_R309_BATH | HOT_H_309 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -15,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_WARD | HOT_H_309 | Wardrobe (double door) | Hide | 2.5,8,6 | -1.75,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_ARMCH | HOT_H_309 | Armchair | Furniture | 3,4,3 | -16,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_DESK | HOT_H_309 | Writing desk + lamp | Furniture | 2.5,3,6 | -1.75,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_DCHAIR | HOT_H_309 | Desk chair | Furniture | 2,4,2 | -4,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_BED | HOT_H_309 | King bed (hide under) | Hide | 10,3,12 | -10,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_NS_W | HOT_H_309 | Nightstand + lamp | Furniture | 2,2.5,2 | -17,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_NS_E | HOT_H_309 | Nightstand + phone | Furniture | 2,2.5,2 | -3,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R309_TV | HOT_H_309 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -15,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 309 |
| HOT_R310_BATH | HOT_H_310 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 5,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_WARD | HOT_H_310 | Wardrobe (double door) | Hide | 2.5,8,6 | 18.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_ARMCH | HOT_H_310 | Armchair | Furniture | 3,4,3 | 4,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_DESK | HOT_H_310 | Writing desk + lamp | Furniture | 2.5,3,6 | 18.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_DCHAIR | HOT_H_310 | Desk chair | Furniture | 2,4,2 | 16,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_BED | HOT_H_310 | King bed (hide under) | Hide | 10,3,12 | 10,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_NS_W | HOT_H_310 | Nightstand + lamp | Furniture | 2,2.5,2 | 3,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_NS_E | HOT_H_310 | Nightstand + phone | Furniture | 2,2.5,2 | 17,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R310_TV | HOT_H_310 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 5,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 310 |
| HOT_R311_BATH | HOT_H_311 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 25,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_WARD | HOT_H_311 | Wardrobe (double door) | Hide | 2.5,8,6 | 38.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_ARMCH | HOT_H_311 | Armchair | Furniture | 3,4,3 | 24,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_DESK | HOT_H_311 | Writing desk + lamp | Furniture | 2.5,3,6 | 38.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_DCHAIR | HOT_H_311 | Desk chair | Furniture | 2,4,2 | 36,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_BED | HOT_H_311 | King bed (hide under) | Hide | 10,3,12 | 30,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_NS_W | HOT_H_311 | Nightstand + lamp | Furniture | 2,2.5,2 | 23,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_NS_E | HOT_H_311 | Nightstand + phone | Furniture | 2,2.5,2 | 37,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R311_TV | HOT_H_311 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 25,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 311 |
| HOT_R312_BATH | HOT_H_312 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 45,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_WARD | HOT_H_312 | Wardrobe (double door) | Hide | 2.5,8,6 | 58.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_ARMCH | HOT_H_312 | Armchair | Furniture | 3,4,3 | 44,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_DESK | HOT_H_312 | Writing desk + lamp | Furniture | 2.5,3,6 | 58.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_DCHAIR | HOT_H_312 | Desk chair | Furniture | 2,4,2 | 56,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_BED | HOT_H_312 | King bed (hide under) | Hide | 10,3,12 | 50,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_NS_W | HOT_H_312 | Nightstand + lamp | Furniture | 2,2.5,2 | 43,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_NS_E | HOT_H_312 | Nightstand + phone | Furniture | 2,2.5,2 | 57,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R312_TV | HOT_H_312 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 45,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 312 |
| HOT_R313_BATH | HOT_H_313 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 65,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_WARD | HOT_H_313 | Wardrobe (double door) | Hide | 2.5,8,6 | 78.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_ARMCH | HOT_H_313 | Armchair | Furniture | 3,4,3 | 64,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_DESK | HOT_H_313 | Writing desk + lamp | Furniture | 2.5,3,6 | 78.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_DCHAIR | HOT_H_313 | Desk chair | Furniture | 2,4,2 | 76,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_BED | HOT_H_313 | King bed (hide under) | Hide | 10,3,12 | 70,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_NS_W | HOT_H_313 | Nightstand + lamp | Furniture | 2,2.5,2 | 63,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_NS_E | HOT_H_313 | Nightstand + phone | Furniture | 2,2.5,2 | 77,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R313_TV | HOT_H_313 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 65,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 313 |
| HOT_R314_BATH | HOT_H_314 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 85,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_WARD | HOT_H_314 | Wardrobe (double door) | Hide | 2.5,8,6 | 98.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_ARMCH | HOT_H_314 | Armchair | Furniture | 3,4,3 | 84,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_DESK | HOT_H_314 | Writing desk + lamp | Furniture | 2.5,3,6 | 98.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_DCHAIR | HOT_H_314 | Desk chair | Furniture | 2,4,2 | 96,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_BED | HOT_H_314 | King bed (hide under) | Hide | 10,3,12 | 90,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_NS_W | HOT_H_314 | Nightstand + lamp | Furniture | 2,2.5,2 | 83,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_NS_E | HOT_H_314 | Nightstand + phone | Furniture | 2,2.5,2 | 97,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R314_TV | HOT_H_314 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 85,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 314 |
| HOT_R315_BATH | HOT_H_315 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 105,46,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_WARD | HOT_H_315 | Wardrobe (double door) | Hide | 2.5,8,6 | 118.25,44,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_ARMCH | HOT_H_315 | Armchair | Furniture | 3,4,3 | 104,42,3 | 0 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_DESK | HOT_H_315 | Writing desk + lamp | Furniture | 2.5,3,6 | 118.25,41.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_DCHAIR | HOT_H_315 | Desk chair | Furniture | 2,4,2 | 116,42,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_BED | HOT_H_315 | King bed (hide under) | Hide | 10,3,12 | 110,41.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_NS_W | HOT_H_315 | Nightstand + lamp | Furniture | 2,2.5,2 | 103,41.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_NS_E | HOT_H_315 | Nightstand + phone | Furniture | 2,2.5,2 | 117,41.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R315_TV | HOT_H_315 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 105,46,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 315 |
| HOT_R316_BATH | HOT_H_316 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 65,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_WARD | HOT_H_316 | Wardrobe (double door) | Hide | 2.5,8,6 | 78.25,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_ARMCH | HOT_H_316 | Armchair | Furniture | 3,4,3 | 64,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_DESK | HOT_H_316 | Writing desk + lamp | Furniture | 2.5,3,6 | 78.25,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_DCHAIR | HOT_H_316 | Desk chair | Furniture | 2,4,2 | 76,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_BED | HOT_H_316 | King bed (hide under) | Hide | 10,3,12 | 70,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_NS_W | HOT_H_316 | Nightstand + lamp | Furniture | 2,2.5,2 | 63,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_NS_E | HOT_H_316 | Nightstand + phone | Furniture | 2,2.5,2 | 77,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R316_TV | HOT_H_316 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 65,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 316 |
| HOT_R317_BATH | HOT_H_317 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 85,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_WARD | HOT_H_317 | Wardrobe (double door) | Hide | 2.5,8,6 | 98.25,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_ARMCH | HOT_H_317 | Armchair | Furniture | 3,4,3 | 84,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_DESK | HOT_H_317 | Writing desk + lamp | Furniture | 2.5,3,6 | 98.25,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_DCHAIR | HOT_H_317 | Desk chair | Furniture | 2,4,2 | 96,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_BED | HOT_H_317 | King bed (hide under) | Hide | 10,3,12 | 90,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_NS_W | HOT_H_317 | Nightstand + lamp | Furniture | 2,2.5,2 | 83,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_NS_E | HOT_H_317 | Nightstand + phone | Furniture | 2,2.5,2 | 97,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R317_TV | HOT_H_317 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 85,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 317 |
| HOT_R318_BATH | HOT_H_318 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 105,46,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_WARD | HOT_H_318 | Wardrobe (double door) | Hide | 2.5,8,6 | 118.25,44,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_ARMCH | HOT_H_318 | Armchair | Furniture | 3,4,3 | 104,42,-33 | 180 | Fabric | #2E6E8E | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_DESK | HOT_H_318 | Writing desk + lamp | Furniture | 2.5,3,6 | 118.25,41.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_DCHAIR | HOT_H_318 | Desk chair | Furniture | 2,4,2 | 116,42,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_BED | HOT_H_318 | King bed (hide under) | Hide | 10,3,12 | 110,41.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_NS_W | HOT_H_318 | Nightstand + lamp | Furniture | 2,2.5,2 | 103,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_NS_E | HOT_H_318 | Nightstand + phone | Furniture | 2,2.5,2 | 117,41.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R318_TV | HOT_H_318 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 105,46,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 318 |
| HOT_R401_BATH | HOT_H_401 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -75,62,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_WARD | HOT_H_401 | Wardrobe (double door) | Hide | 2.5,8,6 | -61.75,60,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_ARMCH | HOT_H_401 | Armchair | Furniture | 3,4,3 | -76,58,-33 | 180 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_DESK | HOT_H_401 | Writing desk + lamp | Furniture | 2.5,3,6 | -61.75,57.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_DCHAIR | HOT_H_401 | Desk chair | Furniture | 2,4,2 | -64,58,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_BED | HOT_H_401 | King bed (hide under) | Hide | 10,3,12 | -70,57.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_NS_W | HOT_H_401 | Nightstand + lamp | Furniture | 2,2.5,2 | -77,57.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_NS_E | HOT_H_401 | Nightstand + phone | Furniture | 2,2.5,2 | -63,57.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R401_TV | HOT_H_401 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -75,62,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 401 |
| HOT_R402_BATH | HOT_H_402 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -75,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_WARD | HOT_H_402 | Wardrobe (double door) | Hide | 2.5,8,6 | -61.75,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_ARMCH | HOT_H_402 | Armchair | Furniture | 3,4,3 | -76,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_DESK | HOT_H_402 | Writing desk + lamp | Furniture | 2.5,3,6 | -61.75,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_DCHAIR | HOT_H_402 | Desk chair | Furniture | 2,4,2 | -64,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_BED | HOT_H_402 | King bed (hide under) | Hide | 10,3,12 | -70,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_NS_W | HOT_H_402 | Nightstand + lamp | Furniture | 2,2.5,2 | -77,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_NS_E | HOT_H_402 | Nightstand + phone | Furniture | 2,2.5,2 | -63,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R402_TV | HOT_H_402 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -75,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 402 |
| HOT_R403_BATH | HOT_H_403 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -55,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_WARD | HOT_H_403 | Wardrobe (double door) | Hide | 2.5,8,6 | -41.75,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_ARMCH | HOT_H_403 | Armchair | Furniture | 3,4,3 | -56,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_DESK | HOT_H_403 | Writing desk + lamp | Furniture | 2.5,3,6 | -41.75,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_DCHAIR | HOT_H_403 | Desk chair | Furniture | 2,4,2 | -44,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_BED | HOT_H_403 | King bed (hide under) | Hide | 10,3,12 | -50,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_NS_W | HOT_H_403 | Nightstand + lamp | Furniture | 2,2.5,2 | -57,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_NS_E | HOT_H_403 | Nightstand + phone | Furniture | 2,2.5,2 | -43,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R403_TV | HOT_H_403 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -55,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 403 |
| HOT_R404_BATH | HOT_H_404 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -35,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_WARD | HOT_H_404 | Wardrobe (double door) | Hide | 2.5,8,6 | -21.75,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_ARMCH | HOT_H_404 | Armchair | Furniture | 3,4,3 | -36,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_DESK | HOT_H_404 | Writing desk + lamp | Furniture | 2.5,3,6 | -21.75,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_DCHAIR | HOT_H_404 | Desk chair | Furniture | 2,4,2 | -24,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_BED | HOT_H_404 | King bed (hide under) | Hide | 10,3,12 | -30,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_NS_W | HOT_H_404 | Nightstand + lamp | Furniture | 2,2.5,2 | -37,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_NS_E | HOT_H_404 | Nightstand + phone | Furniture | 2,2.5,2 | -23,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R404_TV | HOT_H_404 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -35,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 404 |
| HOT_R405_BATH | HOT_H_405 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | -15,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_WARD | HOT_H_405 | Wardrobe (double door) | Hide | 2.5,8,6 | -1.75,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_ARMCH | HOT_H_405 | Armchair | Furniture | 3,4,3 | -16,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_DESK | HOT_H_405 | Writing desk + lamp | Furniture | 2.5,3,6 | -1.75,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_DCHAIR | HOT_H_405 | Desk chair | Furniture | 2,4,2 | -4,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_BED | HOT_H_405 | King bed (hide under) | Hide | 10,3,12 | -10,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_NS_W | HOT_H_405 | Nightstand + lamp | Furniture | 2,2.5,2 | -17,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_NS_E | HOT_H_405 | Nightstand + phone | Furniture | 2,2.5,2 | -3,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R405_TV | HOT_H_405 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | -15,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 405 |
| HOT_R406_BATH | HOT_H_406 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 5,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_WARD | HOT_H_406 | Wardrobe (double door) | Hide | 2.5,8,6 | 18.25,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_ARMCH | HOT_H_406 | Armchair | Furniture | 3,4,3 | 4,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_DESK | HOT_H_406 | Writing desk + lamp | Furniture | 2.5,3,6 | 18.25,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_DCHAIR | HOT_H_406 | Desk chair | Furniture | 2,4,2 | 16,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_BED | HOT_H_406 | King bed (hide under) | Hide | 10,3,12 | 10,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_NS_W | HOT_H_406 | Nightstand + lamp | Furniture | 2,2.5,2 | 3,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_NS_E | HOT_H_406 | Nightstand + phone | Furniture | 2,2.5,2 | 17,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R406_TV | HOT_H_406 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 5,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 406 |
| HOT_R407_BATH | HOT_H_407 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 25,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_WARD | HOT_H_407 | Wardrobe (double door) | Hide | 2.5,8,6 | 38.25,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_ARMCH | HOT_H_407 | Armchair | Furniture | 3,4,3 | 24,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_DESK | HOT_H_407 | Writing desk + lamp | Furniture | 2.5,3,6 | 38.25,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_DCHAIR | HOT_H_407 | Desk chair | Furniture | 2,4,2 | 36,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_BED | HOT_H_407 | King bed (hide under) | Hide | 10,3,12 | 30,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_NS_W | HOT_H_407 | Nightstand + lamp | Furniture | 2,2.5,2 | 23,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_NS_E | HOT_H_407 | Nightstand + phone | Furniture | 2,2.5,2 | 37,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R407_TV | HOT_H_407 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 25,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 407 |
| HOT_R408_BATH | HOT_H_408 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 45,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_WARD | HOT_H_408 | Wardrobe (double door) | Hide | 2.5,8,6 | 58.25,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_ARMCH | HOT_H_408 | Armchair | Furniture | 3,4,3 | 44,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_DESK | HOT_H_408 | Writing desk + lamp | Furniture | 2.5,3,6 | 58.25,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_DCHAIR | HOT_H_408 | Desk chair | Furniture | 2,4,2 | 56,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_BED | HOT_H_408 | King bed (hide under) | Hide | 10,3,12 | 50,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_NS_W | HOT_H_408 | Nightstand + lamp | Furniture | 2,2.5,2 | 43,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_NS_E | HOT_H_408 | Nightstand + phone | Furniture | 2,2.5,2 | 57,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R408_TV | HOT_H_408 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 45,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 408 |
| HOT_R409_BATH | HOT_H_409 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 65,62,-4.5 | 0 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_WARD | HOT_H_409 | Wardrobe (double door) | Hide | 2.5,8,6 | 78.25,60,-3.5 | 0 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_ARMCH | HOT_H_409 | Armchair | Furniture | 3,4,3 | 64,58,3 | 0 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_DESK | HOT_H_409 | Writing desk + lamp | Furniture | 2.5,3,6 | 78.25,57.5,3 | 0 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_DCHAIR | HOT_H_409 | Desk chair | Furniture | 2,4,2 | 76,58,3 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_BED | HOT_H_409 | King bed (hide under) | Hide | 10,3,12 | 70,57.5,13.5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_NS_W | HOT_H_409 | Nightstand + lamp | Furniture | 2,2.5,2 | 63,57.25,18.5 | 0 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_NS_E | HOT_H_409 | Nightstand + phone | Furniture | 2,2.5,2 | 77,57.25,18.5 | 0 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R409_TV | HOT_H_409 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 65,62,0.6500000000000004 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 409 |
| HOT_R410_BATH | HOT_H_410 | Bathroom pod (shower, WC, sink) | Hide | 9,12,10 | 65,62,-25.5 | 180 | SmoothPlastic | #F4F1EA | Y | HideInShower | Hide_Shower | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_WARD | HOT_H_410 | Wardrobe (double door) | Hide | 2.5,8,6 | 78.25,60,-26.5 | 180 | Wood | #8B5E3C | Y | HideInWardrobe | Hide_Wardrobe | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_ARMCH | HOT_H_410 | Armchair | Furniture | 3,4,3 | 64,58,-33 | 180 | Fabric | #B08D3C | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_DESK | HOT_H_410 | Writing desk + lamp | Furniture | 2.5,3,6 | 78.25,57.5,-33 | 180 | Wood | #8B5E3C | Y | Write | NPCIdle | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_DCHAIR | HOT_H_410 | Desk chair | Furniture | 2,4,2 | 76,58,-33 | 180 | Fabric | #2E3138 | Y | Sit | SeatController | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_BED | HOT_H_410 | King bed (hide under) | Hide | 10,3,12 | 70,57.5,-41.5 | 180 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_NS_W | HOT_H_410 | Nightstand + lamp | Furniture | 2,2.5,2 | 63,57.25,-46.5 | 180 | Wood | #8B5E3C | Y | - | - | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_NS_E | HOT_H_410 | Nightstand + phone | Furniture | 2,2.5,2 | 77,57.25,-46.5 | 180 | Wood | #8B5E3C | Y | UsePhone | NPCIdle | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_R410_TV | HOT_H_410 | Wall TV (on bathroom pod back) | WallDecor | 6,4,0.3 | 65,62,-30.65 | 180 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Template HT-STD; room 410 |
| HOT_SPAWN_S01 | HOT_B_LOBBY | Survivor spawn 01 | Spawn | 2,5,2 | -30,2.5,50 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S02 | HOT_E_REST | Survivor spawn 02 | Spawn | 2,5,2 | -95,2.5,55 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S03 | HOT_R_POOL | Survivor spawn 03 | Spawn | 2,5,2 | 62,2.5,55 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S04 | HOT_S_SPA | Survivor spawn 04 | Spawn | 2,5,2 | 85,2.5,-25 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S05 | HOT_K_HALL | Survivor spawn 05 | Spawn | 2,5,2 | 20,2.5,-12 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S06 | HOT_Q_BALLROOM | Survivor spawn 06 | Spawn | 2,5,2 | -80,26.5,45 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S07 | HOT_P_BIZ | Survivor spawn 07 | Spawn | 2,5,2 | 95,26.5,-20 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S08 | HOT_J_CORR3 | Survivor spawn 08 | Spawn | 2,5,2 | -100,42.5,-15 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S09 | HOT_H_310 | Survivor spawn 09 | Spawn | 2,5,2 | 11,42.5,4 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S10 | HOT_J_CORR4 | Survivor spawn 10 | Spawn | 2,5,2 | 40,58.5,-15 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S11 | HOT_I_SUITE_W | Survivor spawn 11 | Spawn | 2,5,2 | -100,58.5,-15 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SPAWN_S12 | HOT_I_SUITE_E | Survivor spawn 12 | Spawn | 2,5,2 | 100,58.5,-15 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point |
| HOT_SE_NOTE | HOT_I_SUITE_E | Handwritten note with safe code (HO04 C) | Decal | 1,0.1,1.5 | 88,60.05,15 | 0 | Fabric | #F4F1EA | N | ReadNote | Obj_Keycard | 1 | 0,0 | Shows the 3-digit code for HOT_SW_SAFE (seeded); lies on the suite 412 bar |
