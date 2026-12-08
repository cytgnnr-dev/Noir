# DOC09 Object Inventory & Placement Database - Part 1: MEGA MALL

Status: **Specified**. Source of truth: `data/objects_mall.csv` (this file is generated). Not implemented, not tested.

Rows: 208 | Instances after Count expansion: 342


## Instances per category

| Category | Instances |
|---|---|
| Ceiling | 1 |
| Decal | 2 |
| Display | 9 |
| Escalator | 4 |
| EscapeZone | 5 |
| Exterior | 1 |
| Fixture | 139 |
| Furniture | 50 |
| Hanging | 3 |
| Hide | 22 |
| Interactive | 6 |
| Light | 15 |
| NPCSpawn | 4 |
| Objective | 15 |
| Prop | 30 |
| Railing | 10 |
| Signage | 3 |
| Spawn | 13 |
| WallDecor | 10 |

## Placement table

Columns as in the CSV. Y = centre height. Collide: Y = solid, N = non-colliding, P = players pass, NPC avoid / water.

| ObjID | Room | Name | Cat | Size X,Y,Z | Pos X,Y,Z | Rot | Material | Colour | Coll | Interact | Script | Count | Step X,Z | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MALL_A_INFODESK_01 | MALL_A_HALL | Information Desk (oval) | Fixture | 14,4,10 | 0,2,96 | 0 | Wood | #C8A27A | Y | AskInfo | InfoDeskService | 1 | 0,0 | White quartz top 0.3 thick; teal LED strip at base; open staff gap on north side 3 wide |
| MALL_A_INFOSIGN_01 | MALL_A_HALL | Hanging "i" info cube | Hanging | 4,4,4 | 0,15,96 | 0 | Neon | #1FA3A3 | N | - | - | 1 | 0,0 | Rotates 10 deg/s (client tween) |
| MALL_A_DIRECTORY_01 | MALL_A_HALL | Mall Directory Totem | Fixture | 6,9,1 | -24,4.5,84 | 180 | SmoothPlastic | #2E3138 | Y | ReadMap | DirectoryMap | 2 | 48,0 | SurfaceGui map of both floors; 'You are here' dot; faces south |
| MALL_A_BENCH_01 | MALL_A_HALL | Bench (oak slats + steel) | Furniture | 8,3.5,3 | -14,1.75,106 | 180 | WoodPlanks | #C8A27A | Y | Sit | SeatController | 2 | 28,0 | Seats at X -14 and +14; face north toward desk |
| MALL_A_PLANTER_01 | MALL_A_HALL | Square planter with olive tree | Furniture | 5,16,5 | -36.5,8,86 | 0 | Concrete | #D9D4CA | Y | - | - | 2 | 73,0 | Concrete box 5x3x5 + tree canopy diam 8 (canopy non-colliding) |
| MALL_A_ATM_01 | MALL_A_HALL | ATM | Fixture | 3,7,2 | -36,3.5,118 | 0 | Metal | #3A3F47 | Y | UseATM | ATMIdle | 2 | 4,0 | Screen glows blue; NPC 'withdraw' idle 6 s |
| MALL_A_CARTBAY_01 | MALL_A_HALL | Shopping cart bay (5 nested carts) | Fixture | 16,4,6 | 30,2,116 | 0 | Metal | #B8BDC4 | Y | TakeCart | CartPush | 1 | 0,0 | TakeCart spawns a pushable cart (max 4 loose per map) |
| MALL_A_TRASH_01 | MALL_A_HALL | Trash + recycling bin | Prop | 2,4,2 | -26,2,88 | 0 | Metal | #2E3138 | Y | - | - | 2 | 52,0 |  |
| MALL_A_RUG_01 | MALL_A_HALL | Entrance mat with MEGA MALL logo | Decal | 30,0.1,6 | 0,0.05,108 | 0 | Fabric | #2E3138 | N | - | - | 1 | 0,0 |  |
| MALL_A_BANNER_01 | MALL_A_HALL | Welcome banner EVERYONE LOOKS INNOCENT | Hanging | 24,4,0.2 | 0,16,111 | 0 | Fabric | #FF6B5A | N | - | - | 1 | 0,0 | Hangs from ceiling cables |
| MALL_A_LIGHT_01 | MALL_A_HALL | Ring pendant light | Light | 20,1,20 | 0,18.5,96 | 0 | Neon | #FFF4E0 | N | - | - | 1 | 0,0 | PointLight Range 40 Brightness 1.2 Color 255/244/224 |
| MALL_A_STAFF_SPAWN_01 | MALL_A_HALL | NPC spawn - info desk staff | NPCSpawn | 2,5,2 | 0,2.5,102.5 | 180 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 | Role STAFF_INFO; stands in desk gap |
| MALL_A_VEST_MAT_01 | MALL_A_VEST | Grille floor mat | Decal | 36,0.1,6 | 0,0.05,116 | 0 | DiamondPlate | #5A5F66 | N | - | - | 1 | 0,0 |  |
| MALL_B_ESC_S_UP | MALL_B_ATRIUM | Escalator South UP | Escalator | 6,21,39 | -4,10.5,37.5 | 0 | Metal | #B8BDC4 | Y | Ride | EscalatorConveyor | 1 | 0,0 | Foot landing Z 53..57 at Y0; top at Z 18 Y20; speed 8 studs/s |
| MALL_B_ESC_S_DN | MALL_B_ATRIUM | Escalator South DOWN | Escalator | 6,21,39 | 4,10.5,37.5 | 0 | Metal | #B8BDC4 | Y | Ride | EscalatorConveyor | 1 | 0,0 | Top at Z 18 Y20; foot landing Z 53..57 |
| MALL_B_ESC_N_UP | MALL_B_ATRIUM | Escalator North UP | Escalator | 6,21,39 | -4,10.5,-9.5 | 0 | Metal | #B8BDC4 | Y | Ride | EscalatorConveyor | 1 | 0,0 | Foot landing Z -29..-25; top at Z 10 Y20 |
| MALL_B_ESC_N_DN | MALL_B_ATRIUM | Escalator North DOWN | Escalator | 6,21,39 | 4,10.5,-9.5 | 0 | Metal | #B8BDC4 | Y | Ride | EscalatorConveyor | 1 | 0,0 | Top at Z 10; foot landing Z -29..-25 |
| MALL_B_FOUNTAIN_01 | MALL_B_ATRIUM | PRISM FOUNTAIN (landmark) | Fixture | 16,12,16 | 0,6,-46 | 0 | Marble | #F4F1EA | Y | TossCoin | FountainFX | 1 | 0,0 | Round basin 3 high; central faceted glass prism 9 tall; water ParticleEmitter; color cycle every 20 s |
| MALL_B_COL_W | MALL_B_ATRIUM | Balcony column west | Fixture | 2,19,2 | -20,9.5,-50 | 0 | Concrete | #F4F1EA | Y | - | - | 6 | 0,20 | Z -50..50 step 20 (span 50..80 carried by hall beam) |
| MALL_B_COL_E | MALL_B_ATRIUM | Balcony column east | Fixture | 2,19,2 | 20,9.5,-50 | 0 | Concrete | #F4F1EA | Y | - | - | 6 | 0,20 |  |
| MALL_B_RING_01 | MALL_B_ATRIUM | Planter ring with circular seat + ficus | Furniture | 8,16,8 | -14,8,36 | 0 | Concrete | #D9D4CA | Y | Sit | SeatController | 2 | 28,0 | Seat height 2 around ring; 6 seat slots |
| MALL_B_RING_02 | MALL_B_ATRIUM | Planter ring with circular seat + ficus | Furniture | 8,16,8 | -14,8,-10 | 0 | Concrete | #D9D4CA | Y | Sit | SeatController | 2 | 28,0 |  |
| MALL_B_KIOSK_PRETZEL | MALL_B_ATRIUM | Kiosk cart TWIST & SALT | Fixture | 6,7,4 | 16,3.5,74 | 0 | Wood | #FFC845 | Y | BuyItem | KioskService | 1 | 0,0 | Striped awning; staff NPC behind |
| MALL_B_KIOSK_SHADES | MALL_B_ATRIUM | Kiosk island SUNNY SHADES (sunglasses) | Fixture | 8,8,8 | -16,4,-22 | 0 | SmoothPlastic | #F4F1EA | Y | TryOn | KioskService | 1 | 0,0 | Rotating sunglasses towers + mirror on each face |
| MALL_B_DIRECTORY_01 | MALL_B_ATRIUM | Directory totem (atrium) | Fixture | 6,9,1 | -16,4.5,74 | 180 | SmoothPlastic | #2E3138 | Y | ReadMap | DirectoryMap | 1 | 0,0 |  |
| MALL_B_TRASH_01 | MALL_B_ATRIUM | Trash bin | Prop | 2,4,2 | -22,2,-40 | 0 | Metal | #2E3138 | Y | - | - | 2 | 44,0 |  |
| MALL_B_BALLOONS_01 | MALL_B_ATRIUM | SKY BALLOONS sculpture (5 hot-air balloons) | Hanging | 30,16,30 | 0,36,40 | 0 | SmoothPlastic | #FF6B5A | N | - | BalloonSway | 1 | 0,0 | Balloons coral/yellow/teal; slow sway 2 deg; landmark visible from both floors |
| MALL_B_SKYLIGHT_01 | MALL_B_ATRIUM | Skylight (glass grid) | Ceiling | 40,1,120 | 0,47.5,10 | 0 | Glass | #BFE3F0 | N | - | - | 1 | 0,0 | Transparency 0.4; above void X -20..20 Z -50..70 |
| MALL_B_PENDANT_01 | MALL_B_ATRIUM | Globe pendant lights row | Light | 2,2,2 | -30,17,-50 | 0 | Neon | #FFF4E0 | N | - | - | 7 | 0,20 | Under west balcony slab; PointLight Range 24 |
| MALL_B_PENDANT_02 | MALL_B_ATRIUM | Globe pendant lights row | Light | 2,2,2 | 30,17,-50 | 0 | Neon | #FFF4E0 | N | - | - | 7 | 0,20 | Under east balcony slab |
| MALL_B_FIREPANEL_01 | MALL_B_NLAND | Fire alarm control cabinet | Objective | 1,6,4 | -38.5,3,-68 | 0 | Metal | #C0392B | Y | ResetPanel | Obj_FirePanel | 1 | 0,0 | Objective MO02 |
| MALL_B_ELEVSIGN_01 | MALL_B_NLAND | Elevator call panel + sign | Signage | 2,3,0.3 | 4,5,-75.8 | 0 | SmoothPlastic | #2E3138 | N | CallElevator | Elevator | 1 | 0,0 |  |
| MALL_WC_N_STALLS | MALL_WC_N | Toilet stall block (5 stalls) | Fixture | 20,8,5 | -25,4,-97 | 0 | SmoothPlastic | #E8E4DC | Y | EnterStall | Hide_Stall | 1 | 0,0 | Each stall 4 wide; doors lockable 10 s; counts as hiding spot |
| MALL_WC_N_SINKS | MALL_WC_N | Sink counter (4 basins) + mirror | Fixture | 3,4,12 | -38,2,-86 | 0 | Granite | #3A3F47 | Y | WashHands | NPCIdle | 1 | 0,0 |  |
| MALL_WC_N_NPCSPAWN | MALL_WC_N | NPC spawn/despawn point | NPCSpawn | 2,5,2 | -15,2.5,-86 | 0 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 | Out of sight from atrium |
| MALL_JAN_CART_01 | MALL_JANITOR | Janitor cart | Prop | 3,4,5 | 13,2,-88 | 0 | Plastic | #FFC845 | Y | TakeMop | DisguiseProp | 1 | 0,0 | Taking mop sets disguise role JANITOR |
| MALL_JAN_SINK_01 | MALL_JANITOR | Mop sink | Fixture | 4,3,3 | 20,1.5,-88 | 90 | Concrete | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| MALL_C_WINPLAT_01 | MALL_C_CLOTH | Display window platform | Fixture | 3,1,18 | -42.5,0.5,13 | 0 | Wood | #2E3138 | Y | - | - | 2 | 0,38 | Z 4..22 and 42..60 |
| MALL_C_MANNEQUIN_01 | MALL_C_CLOTH | Mannequin (faceless white) | Display | 2,6,2 | -42.5,4,7 | 0 | SmoothPlastic | #F4F1EA | Y | Inspect | - | 3 | 0,6 | Window 1; outfits rotate each round |
| MALL_C_MANNEQUIN_02 | MALL_C_CLOTH | Mannequin (faceless white) | Display | 2,6,2 | -42.5,4,45 | 0 | SmoothPlastic | #F4F1EA | Y | Inspect | - | 3 | 0,6 | Window 2; a Survivor may 'Pose' here (Freeze ability) |
| MALL_C_RACKROUND_01 | MALL_C_CLOTH | Round clothing rack | Fixture | 5,5,5 | -56,2.5,12 | 0 | Metal | #B8BDC4 | Y | Browse | NPCBrowse | 2 | -14,0 |  |
| MALL_C_RACKROUND_02 | MALL_C_CLOTH | Round clothing rack | Fixture | 5,5,5 | -56,2.5,52 | 0 | Metal | #B8BDC4 | Y | Browse | NPCBrowse | 2 | -14,0 |  |
| MALL_C_RACKWALL_S | MALL_C_CLOTH | Wall rail with shelves (south wall) | Fixture | 12,8,2 | -60,4,1.5 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 2 | -16,0 |  |
| MALL_C_RACKWALL_N | MALL_C_CLOTH | Wall rail with shelves (north wall) | Fixture | 12,8,2 | -60,4,62.5 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 2 | -16,0 |  |
| MALL_C_COUNTER_01 | MALL_C_CLOTH | Cashier counter with register | Fixture | 4,4,12 | -82,2,32 | 0 | Wood | #2E3138 | Y | Pay | Cashier | 1 | 0,0 | Cashier NPC stands west at X -86 |
| MALL_C_TEETABLE_01 | MALL_C_CLOTH | Folded T-shirt table | Furniture | 8,3,4 | -80,1.5,6 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 2 | 0,52 | Z 6 and 58 |
| MALL_C_FITCABIN_01 | MALL_C_CLOTH | Fitting room cabin (curtain) | Hide | 6,9,6 | -106,4.5,7 | 0 | Wood | #F4F1EA | Y | EnterFitting | Hide_FittingRoom | 5 | 0,7 | Z 7..35; inside: mirror + hook + stool; Quick Change station |
| MALL_C_MIRROR_01 | MALL_C_CLOTH | Freestanding mirror | Fixture | 0.5,8,4 | -91,4,10 | 0 | Glass | #DDEEF5 | Y | CheckOutfit | - | 2 | 0,26 | Z 10 and 36 |
| MALL_C_FITBENCH_01 | MALL_C_CLOTH | Waiting bench | Furniture | 8,3.5,3 | -97,1.75,2 | 0 | Fabric | #7A6A8E | Y | Sit | SeatController | 1 | 0,0 |  |
| MALL_C_STOR_SHELF_01 | MALL_C_STOR | Stock shelving | Fixture | 2,10,12 | -108,5,54 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| MALL_C_STOR_BOXES_01 | MALL_C_STOR | Garment boxes stack | Hide | 4,5,4 | -95,2.5,58 | 0 | Cardboard | #C49A6C | Y | HideInBox | Hide_Crate | 1 | 0,0 | Material = Cardboard texture on SmoothPlastic |
| MALL_C_KEYSPOT_01 | MALL_C_STOR | Keycard candidate spot (hook) | Objective | 1,1,1 | -95,0.5,48 | 0 | Metal | #FFC845 | N | PickKeycard | Obj_Keycard | 1 | 0,0 | Objective MO05 candidate A |
| MALL_D_WINPLAT_01 | MALL_D_ELEC | Display window platform | Fixture | 3,1,18 | 42.5,0.5,13 | 0 | Wood | #2E3138 | Y | - | - | 2 | 0,38 |  |
| MALL_D_WINTV_01 | MALL_D_ELEC | Window TV on stand (65in) | Display | 2,6,10 | 42.5,4,13 | 0 | SmoothPlastic | #111111 | Y | - | TVScreens | 2 | 0,38 | Plays fake ad loop (SurfaceGui) |
| MALL_D_PHONETABLE_01 | MALL_D_ELEC | Phone display table (6 phones) | Fixture | 5,3.5,8 | 56,1.75,12 | 0 | SmoothPlastic | #F4F1EA | Y | TryPhone | NPCBrowse | 2 | 14,0 | X 56 and 70 |
| MALL_D_LAPTOPTABLE_01 | MALL_D_ELEC | Laptop display table (4 laptops) | Fixture | 5,3.5,8 | 56,1.75,52 | 0 | SmoothPlastic | #F4F1EA | Y | TryLaptop | NPCBrowse | 2 | 14,0 |  |
| MALL_D_SHELFWALL_S | MALL_D_ELEC | Accessory wall shelf (south) | Fixture | 12,8,2 | 60,4,1.5 | 0 | SmoothPlastic | #2E3138 | Y | Browse | NPCBrowse | 2 | 16,0 |  |
| MALL_D_SHELFWALL_N | MALL_D_ELEC | Accessory wall shelf (north) | Fixture | 12,8,2 | 60,4,62.5 | 0 | SmoothPlastic | #2E3138 | Y | Browse | NPCBrowse | 2 | 16,0 |  |
| MALL_D_COUNTER_01 | MALL_D_ELEC | Service counter (Genius-style bar) | Fixture | 4,4,12 | 82,2,32 | 0 | SmoothPlastic | #1FA3A3 | Y | AskService | Cashier | 1 | 0,0 | Staff NPC at X 86 |
| MALL_D_TVWALL_01 | MALL_D_ELEC | TV wall (12 screens) | WallDecor | 1,12,40 | 109.5,8,22 | 0 | SmoothPlastic | #111111 | N | - | TVScreens | 1 | 0,0 | Shows synchronized nature footage; Hunter 'Cameras' ability cannot see here |
| MALL_D_GAMEKIOSK_01 | MALL_D_ELEC | Gaming demo kiosk | Fixture | 6,4,4 | 100,2,8 | 0 | SmoothPlastic | #7B2FF7 | Y | PlayDemo | NPCIdle | 1 | 0,0 | Survivor may 'play' (idle emote) to blend |
| MALL_D_HEADBAR_01 | MALL_D_ELEC | Headphone test bar | Fixture | 8,4,3 | 107,2,30 | 90 | SmoothPlastic | #2E3138 | Y | TryHeadphones | NPCIdle | 1 | 0,0 |  |
| MALL_D_STOR_SHELF_01 | MALL_D_STOR | Stock shelving | Fixture | 2,10,12 | 108,5,54 | 0 | Metal | #8D8F91 | Y | - | - | 1 | 0,0 |  |
| MALL_D_ROUTER_01 | MALL_D_STOR | Network rack + router | Objective | 3,7,3 | 95,3.5,58 | 0 | Metal | #2E3138 | Y | ResetRouter | Obj_Router | 1 | 0,0 | Objective MO12 |
| MALL_D_KEYSPOT_01 | MALL_D_STOR | Keycard candidate spot | Objective | 1,1,1 | 100,0.5,48 | 0 | Metal | #FFC845 | N | PickKeycard | Obj_Keycard | 1 | 0,0 | MO05 candidate B |
| MALL_F_SHELF_01 | MALL_F_SUPER | Grocery aisle gondola (double-sided) | Fixture | 2,8,42 | -140,4,-35 | 0 | Metal | #F4F1EA | Y | Browse | NPCShop | 6 | 12,0 | X -140..-80 step 12; Z -56..-14; colored product blocks per aisle |
| MALL_F_CHECKOUT_N | MALL_F_SUPER | Checkout counter with belt | Fixture | 10,4,3 | -61,2,-60 | 0 | SmoothPlastic | #2E3138 | Y | Pay | Cashier | 2 | 0,8 | Z -60 and -52 |
| MALL_F_CHECKOUT_S | MALL_F_SUPER | Checkout counter with belt | Fixture | 10,4,3 | -61,2,-16 | 0 | SmoothPlastic | #2E3138 | Y | Pay | Cashier | 2 | 0,8 | Z -16 and -8 |
| MALL_F_RECEIPT_01 | MALL_F_SUPER | Receipt printer (exit code) | Display | 1,1,1 | -61,4.5,-8 | 0 | SmoothPlastic | #F4F1EA | N | ReadCode | Obj_ReceiptCode | 1 | 0,0 | Objective MO09; sits on checkout S2 |
| MALL_F_FRIDGE_W1 | MALL_F_SUPER | Glass-door fridge wall | Fixture | 4,9,18 | -157.5,4.5,-57 | 0 | Glass | #DDEEF5 | Y | OpenFridge | NPCShop | 1 | 0,0 |  |
| MALL_F_FRIDGE_W2 | MALL_F_SUPER | Glass-door fridge wall | Fixture | 4,9,18 | -157.5,4.5,-20 | 0 | Glass | #DDEEF5 | Y | OpenFridge | NPCShop | 1 | 0,0 |  |
| MALL_F_PRODUCE_01 | MALL_F_SUPER | Produce island (fruit crates) | Fixture | 6,3,20 | -150,1.5,-35 | 0 | WoodPlanks | #8B5E3C | Y | PickFruit | NPCShop | 1 | 0,0 |  |
| MALL_F_FREEZER_01 | MALL_F_SUPER | Chest freezer island | Fixture | 20,3.5,4 | -75,1.75,-78 | 0 | SmoothPlastic | #F4F1EA | Y | Browse | NPCShop | 1 | 0,0 |  |
| MALL_F_FRIDGE_N1 | MALL_F_SUPER | Dairy fridge wall | Fixture | 23,9,4 | -87.5,4.5,-97.5 | 0 | Glass | #DDEEF5 | Y | OpenFridge | NPCShop | 1 | 0,0 |  |
| MALL_F_FRIDGE_N2 | MALL_F_SUPER | Frozen fridge wall | Fixture | 23,9,4 | -52.5,4.5,-97.5 | 0 | Glass | #DDEEF5 | Y | OpenFridge | NPCShop | 1 | 0,0 |  |
| MALL_F_BASKETS_01 | MALL_F_SUPER | Basket stack | Prop | 3,3,3 | -44,1.5,-4 | 0 | Plastic | #FF6B5A | Y | TakeBasket | DisguiseProp | 1 | 0,0 | Carrying a basket lowers suspicion gain by 10% inside FRESHWAY |
| MALL_F_CARTBAY_01 | MALL_F_SUPER | Cart bay | Fixture | 16,4,6 | -50,2,-66 | 0 | Metal | #B8BDC4 | Y | TakeCart | CartPush | 1 | 0,0 |  |
| MALL_F_STOR_RACK_01 | MALL_F_STOR | Pallet rack | Fixture | 4,12,24 | -157,6,-85 | 0 | Metal | #E67E22 | Y | - | - | 1 | 0,0 |  |
| MALL_F_STOR_PALLET_01 | MALL_F_STOR | Pallet with boxes | Hide | 4,4,4 | -130,2,-90 | 0 | WoodPlanks | #C49A6C | Y | HideBehind | Hide_Crate | 2 | 0,8 |  |
| MALL_F_OFF_DESK_01 | MALL_F_OFFICE | Office desk + monitor | Furniture | 6,3,3 | -110,1.5,-94 | 0 | Wood | #C8A27A | Y | - | - | 1 | 0,0 |  |
| MALL_E_TABLESET_R1 | MALL_E_FOOD | Table set (table + 4 chairs) | Furniture | 8,3,8 | 60,1.5,-60 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 5 | 20,0 | Row Z -60 |
| MALL_E_TABLESET_R2 | MALL_E_FOOD | Table set (table + 4 chairs) | Furniture | 8,3,8 | 60,1.5,-40 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 5 | 20,0 | Row Z -40 |
| MALL_E_TABLESET_R3 | MALL_E_FOOD | Table set (table + 4 chairs) | Furniture | 8,3,8 | 60,1.5,-20 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 5 | 20,0 | Row Z -20 |
| MALL_E_TRASH_01 | MALL_E_FOOD | Tray return + trash station | Fixture | 2,4,2 | 45,2,-52 | 0 | Metal | #2E3138 | Y | ReturnTray | NPCIdle | 2 | 110,0 |  |
| MALL_E_TRASH_03 | MALL_E_FOOD | Trash bin | Prop | 2,4,2 | 100,2,-3 | 0 | Metal | #2E3138 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K1_COUNTER | MALL_E_K1 | Serving counter BURGER BARN | Fixture | 16,4,3 | 55,2,-86 | 0 | SmoothPlastic | #C0392B | Y | Order | FoodCounter | 1 | 0,0 | Menu board above |
| MALL_E_K2_COUNTER | MALL_E_K2 | Serving counter NOODLE NOVA | Fixture | 16,4,3 | 79,2,-86 | 0 | SmoothPlastic | #E67E22 | Y | Order | FoodCounter | 1 | 0,0 |  |
| MALL_E_K3_COUNTER | MALL_E_K3 | Serving counter SLICE ORBIT | Fixture | 16,4,3 | 103,2,-86 | 0 | SmoothPlastic | #27AE60 | Y | Order | FoodCounter | 1 | 0,0 |  |
| MALL_E_K4_COUNTER | MALL_E_K4 | Serving counter TACO TORNADO | Fixture | 16,4,3 | 127,2,-86 | 0 | SmoothPlastic | #FFC845 | Y | Order | FoodCounter | 1 | 0,0 |  |
| MALL_E_K5_COUNTER | MALL_E_K5 | Serving counter SWIRL SCOOPS | Fixture | 16,4,3 | 151,2,-86 | 0 | SmoothPlastic | #E84393 | Y | Order | FoodCounter | 1 | 0,0 |  |
| MALL_E_K1_FRIDGE | MALL_E_K1 | Kitchen fridge | Fixture | 4,8,3 | 43.5,4,-98 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K1_COOK | MALL_E_K1 | Grill line | Fixture | 7,4,3 | 59.5,2,-98 | 0 | Metal | #5A5F66 | Y | Cook | NPCWork | 1 | 0,0 |  |
| MALL_E_K2_FRIDGE | MALL_E_K2 | Kitchen fridge | Fixture | 4,8,3 | 67.5,4,-98 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K2_COOK | MALL_E_K2 | Wok station | Fixture | 7,4,3 | 83.5,2,-98 | 0 | Metal | #5A5F66 | Y | Cook | NPCWork | 1 | 0,0 |  |
| MALL_E_K3_FRIDGE | MALL_E_K3 | Kitchen fridge | Fixture | 4,8,3 | 91.5,4,-98 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K3_COOK | MALL_E_K3 | Pizza oven + gas valve | Objective | 7,4,3 | 107.5,2,-98 | 0 | Brick | #8B4A3C | Y | CloseGasValve | Obj_GasValve | 1 | 0,0 | Objective MO07 |
| MALL_E_K4_FRIDGE | MALL_E_K4 | Kitchen fridge | Fixture | 4,8,3 | 115.5,4,-98 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K4_COOK | MALL_E_K4 | Flat-top griddle | Fixture | 7,4,3 | 131.5,2,-98 | 0 | Metal | #5A5F66 | Y | Cook | NPCWork | 1 | 0,0 |  |
| MALL_E_K5_FRIDGE | MALL_E_K5 | Ice cream freezer | Fixture | 4,8,3 | 139.5,4,-98 | 0 | Metal | #B8BDC4 | Y | - | - | 1 | 0,0 |  |
| MALL_E_K5_COOK | MALL_E_K5 | Soft-serve machine | Fixture | 7,4,3 | 155.5,2,-98 | 0 | Metal | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| MALL_PETS_AQUA_01 | MALL_PETS | Aquarium wall (3 tanks) | Fixture | 4,8,30 | 157.5,4,20 | 0 | Glass | #4FC3F7 | Y | WatchFish | NPCLook | 1 | 0,0 | Bubbles + fish (client animated) |
| MALL_PETS_CAGES_01 | MALL_PETS | Small-pet cage shelf | Fixture | 20,6,3 | 135,3,38 | 0 | Metal | #B8BDC4 | Y | WatchPets | NPCLook | 1 | 0,0 |  |
| MALL_PETS_COUNTER_01 | MALL_PETS | Pet shop counter | Fixture | 10,4,3 | 120,2,30 | 0 | Wood | #C8A27A | Y | Pay | Cashier | 1 | 0,0 |  |
| MALL_JL_TICKET_01 | MALL_J_LOBBY | Parking ticket machine | Interactive | 3,7,2 | -150,3.5,118 | 180 | Metal | #1FA3A3 | Y | PayTicket | Obj_ParkingTicket | 3 | 8,0 | Objective MO03 (any machine) |
| MALL_JL_BENCH_01 | MALL_J_LOBBY | Bench | Furniture | 8,3.5,3 | -115,1.75,104 | 90 | WoodPlanks | #C8A27A | Y | Sit | SeatController | 1 | 0,0 | Faces west |
| MALL_JL_SIGN_01 | MALL_J_LOBBY | PARKING / P sign (lightbox) | Signage | 0.3,4,10 | -159.6,11,80 | 0 | Neon | #1F6FEB | N | - | - | 1 | 0,0 | Above exit door |
| MALL_WC_W_STALLS | MALL_WC_W | Toilet stall block | Fixture | 20,8,5 | -135,4,3 | 0 | SmoothPlastic | #E8E4DC | Y | EnterStall | Hide_Stall | 1 | 0,0 |  |
| MALL_WC_W_NPCSPAWN | MALL_WC_W | NPC spawn/despawn point | NPCSpawn | 2,5,2 | -150,2.5,20 | 0 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 |  |
| MALL_WC_E_STALLS | MALL_WC_E | Toilet stall block | Fixture | 20,8,5 | 135,4,43 | 0 | SmoothPlastic | #E8E4DC | Y | EnterStall | Hide_Stall | 1 | 0,0 |  |
| MALL_WC_E_NPCSPAWN | MALL_WC_E | NPC spawn/despawn point | NPCSpawn | 2,5,2 | 150,2.5,55 | 0 | Plastic | #FFFFFF | N | - | NPCSpawner | 1 | 0,0 |  |
| MALL_BLOOM_STAND_01 | MALL_BLOOM | Flower bucket stand (3 tiers) | Fixture | 6,4,3 | -95,2,110 | 0 | WoodPlanks | #8B5E3C | Y | SmellFlowers | NPCLook | 3 | 14,0 |  |
| MALL_BLOOM_COUNTER_01 | MALL_BLOOM | Florist work counter | Fixture | 12,4,4 | -52,2,114 | 0 | Wood | #C8A27A | Y | Pay | Cashier | 1 | 0,0 |  |
| MALL_BLOOM_ARCH_01 | MALL_BLOOM | Flower arch photo spot | Fixture | 10,12,2 | -95,6,88 | 0 | SmoothPlastic | #E84393 | Y | TakePhoto | NPCIdle | 1 | 0,0 |  |
| MALL_BOOKS_SHELF_01 | MALL_BOOKS | Bookshelf (5 shelves) | Fixture | 12,8,2 | 55,4,118 | 0 | Wood | #8B5E3C | Y | Browse | NPCBrowse | 3 | 16,0 |  |
| MALL_BOOKS_TABLE_01 | MALL_BOOKS | New releases table | Furniture | 6,3,4 | 60,1.5,108 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 2 | 30,0 |  |
| MALL_BOOKS_ARMCHAIR_01 | MALL_BOOKS | Reading armchair | Furniture | 3,4,3 | 100,2,90 | 0 | Fabric | #2E5E4E | Y | Sit|Read | SeatController | 2 | 0,8 |  |
| MALL_TOYS_SHELF_01 | MALL_TOYS | Toy gondola | Fixture | 2,7,20 | 125,3.5,104 | 0 | SmoothPlastic | #FFC845 | Y | Browse | NPCBrowse | 2 | 20,0 | X 125 and 145 |
| MALL_TOYS_MASCOT_01 | MALL_TOYS | Mascot costume rack (BRICKY BEAR) | Hide | 4,8,4 | 155,4,88 | 0 | Fabric | #C49A6C | Y | WearMascot | Hide_Mascot | 1 | 0,0 | Wear for 20 s: body replaced by mascot; mascots are also worn by NPC staff |
| MALL_K_EXIT_SIGN_01 | MALL_K_EXITE | EXIT lightbox (green) | Signage | 0.3,2,6 | 159.6,10,72 | 0 | Neon | #2ECC71 | N | - | - | 1 | 0,0 |  |
| MALL_K_EXIT_BAR_01 | MALL_K_EXITE | Emergency push bar + lock box | Objective | 1,4,6 | 158.5,2,72 | 0 | Metal | #C0392B | N | ForceExit | ExitDoorController | 1 | 0,0 | Exit K1 mechanism |
| MALL_SVC_EXITSIGN_01 | MALL_SVC | Staff signage + fire extinguisher | WallDecor | 0.3,3,2 | -159.6,4,-105 | 0 | SmoothPlastic | #C0392B | N | - | - | 1 | 0,0 |  |
| MALL_I_RACK_W | MALL_I_STOR | Pallet rack (west wall) | Fixture | 4,14,26 | -37.5,7,-125 | 0 | Metal | #E67E22 | Y | - | - | 1 | 0,0 |  |
| MALL_I_RACK_N | MALL_I_STOR | Pallet rack (north wall) | Fixture | 38,14,4 | 39,7,-137.5 | 0 | Metal | #E67E22 | Y | - | - | 1 | 0,0 |  |
| MALL_I_PALLET_01 | MALL_I_STOR | Pallet with shrink-wrapped boxes | Hide | 4,5,4 | -20,2.5,-125 | 0 | WoodPlanks | #C49A6C | Y | HideBehind | Hide_Crate | 4 | 8,0 | X -20..4 |
| MALL_I_PACKAGES_01 | MALL_I_STOR | Delivery package pile | Objective | 6,3,6 | 40,1.5,-120 | 0 | SmoothPlastic | #C49A6C | Y | PickPackage | Obj_Delivery | 1 | 0,0 | Objective MO08 pickup |
| MALL_I_FORKLIFT_01 | MALL_I_STOR | Forklift (parked) | Prop | 4,7,8 | 25,3.5,-123 | 0 | Metal | #FFC845 | Y | - | - | 1 | 0,0 |  |
| MALL_I_CRATE_01 | MALL_I_STOR | Large crate with lid | Hide | 5,5,5 | -30,2.5,-115 | 0 | WoodPlanks | #8B5E3C | Y | HideInCrate | Hide_Crate | 1 | 0,0 |  |
| MALL_LOCK_BANK_01 | MALL_LOCKERS | Locker bank (10 lockers) | Hide | 20,8,2 | -70,4,-138.5 | 0 | Metal | #5A7D9A | Y | HideInLocker | Hide_Locker | 1 | 0,0 | 2 lockers enterable |
| MALL_LOCK_BENCH_01 | MALL_LOCKERS | Locker room bench | Furniture | 10,2,2 | -70,1,-128 | 0 | WoodPlanks | #C8A27A | Y | Sit | SeatController | 1 | 0,0 |  |
| MALL_LOCK_UNIFORM_01 | MALL_LOCKERS | Staff uniform rack | Interactive | 6,7,2 | -50,3.5,-138.5 | 0 | Metal | #B8BDC4 | Y | TakeUniform | DisguiseUniform | 1 | 0,0 | Sets disguise role STAFF (allowed in staff areas without suspicion) |
| MALL_MECH_GEN_01 | MALL_MECH | Backup generator | Objective | 16,10,10 | 85,5,-128 | 0 | Metal | #27AE60 | Y | RestartGenerator | Obj_Generator | 1 | 0,0 | Objective MO01; loud start-up sound alerts Hunter (radius 120) |
| MALL_MECH_PANEL_01 | MALL_MECH | Electrical panel | WallDecor | 6,8,0.5 | 70,5,-139.5 | 0 | Metal | #8D8F91 | N | - | - | 1 | 0,0 |  |
| MALL_WASTE_COMPACTOR_01 | MALL_WASTE | Trash compactor | Fixture | 12,10,10 | -140,5,-128 | 0 | Metal | #5A5F66 | Y | - | - | 1 | 0,0 |  |
| MALL_WASTE_DUMPSTER_01 | MALL_WASTE | Dumpster (lid) | Hide | 8,5,5 | -115,2.5,-132 | 0 | Metal | #27AE60 | Y | HideInDumpster | Hide_Crate | 1 | 0,0 |  |
| MALL_FREIGHT_DESK_01 | MALL_FREIGHT | Freight desk + clipboard | Objective | 8,3,3 | 135,1.5,-132 | 0 | Wood | #C8A27A | Y | DeliverPackage | Obj_Delivery | 1 | 0,0 | Objective MO08 drop-off |
| MALL_FREIGHT_KEYSPOT_01 | MALL_FREIGHT | Keycard candidate spot | Objective | 1,1,1 | 150,0.5,-125 | 0 | Metal | #FFC845 | N | PickKeycard | Obj_Keycard | 1 | 0,0 | MO05 candidate C |
| MALL_G_RAIL_W1 | MALL_G_BALC_W | Glass railing | Railing | 0.4,3.5,60 | -20,21.75,-20 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 | Void edge Z -50..10; steel handrail on top |
| MALL_G_RAIL_W2 | MALL_G_BALC_W | Glass railing | Railing | 0.4,3.5,52 | -20,21.75,44 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 | Void edge Z 18..70 |
| MALL_G_RAIL_E1 | MALL_G_BALC_E | Glass railing | Railing | 0.4,3.5,60 | 20,21.75,-20 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 |  |
| MALL_G_RAIL_E2 | MALL_G_BALC_E | Glass railing | Railing | 0.4,3.5,52 | 20,21.75,44 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 |  |
| MALL_G_RAIL_BC_S | MALL_G_BRIDGE_C | Glass railing (bridge south edge) | Railing | 12.8,3.5,0.4 | -13.4,21.75,18 | 0 | Glass | #BFE3F0 | Y | - | - | 2 | 26.8,0 | X -19.8..-7 and 7..19.8 (escalator gap) |
| MALL_G_RAIL_BC_N | MALL_G_BRIDGE_C | Glass railing (bridge north edge) | Railing | 12.8,3.5,0.4 | -13.4,21.75,10 | 0 | Glass | #BFE3F0 | Y | - | - | 2 | 26.8,0 |  |
| MALL_G_RAIL_BN | MALL_G_BRIDGE_N | Glass railing | Railing | 39.6,3.5,0.4 | 0,21.75,-50 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 |  |
| MALL_G_RAIL_BS | MALL_G_BRIDGE_S | Glass railing | Railing | 39.6,3.5,0.4 | 0,21.75,70 | 0 | Glass | #BFE3F0 | Y | - | - | 1 | 0,0 |  |
| MALL_G_BENCH_W | MALL_G_BALC_W | Balcony bench | Furniture | 8,3.5,3 | -38,21.75,25 | 270 | WoodPlanks | #C8A27A | Y | Sit | SeatController | 2 | 0,-55 | Z 25 and -30; faces void |
| MALL_G_BENCH_E | MALL_G_BALC_E | Balcony bench | Furniture | 8,3.5,3 | 38,21.75,25 | 90 | WoodPlanks | #C8A27A | Y | Sit | SeatController | 2 | 0,-55 |  |
| MALL_G_TELESCOPE_01 | MALL_G_BRIDGE_N | Coin binocular (overlook) | Interactive | 2,5,2 | 0,22.5,-52.5 | 180 | Metal | #1FA3A3 | Y | LookThrough | ZoomView | 1 | 0,0 | Gives 2x zoom view of atrium for 6 s (both roles) |
| MALL_G_LOUNGE_SOFA_01 | MALL_G_LOUNGE | Lounge sofa (3-seat) | Furniture | 10,4,4 | -20,22,112 | 180 | Fabric | #2E5E4E | Y | Sit | SeatController | 2 | 40,0 | Faces glass facade? no - faces north toward atrium |
| MALL_G_LOUNGE_TABLE_01 | MALL_G_LOUNGE | Coffee table | Furniture | 6,2,3 | -20,21,106 | 0 | Wood | #C8A27A | Y | - | - | 2 | 40,0 |  |
| MALL_G_LOUNGE_PLANT_01 | MALL_G_LOUNGE | Tall planter | Furniture | 4,10,4 | 0,25,116 | 0 | Concrete | #D9D4CA | Y | - | - | 1 | 0,0 |  |
| MALL_H_MONWALL_01 | MALL_H_SEC | CCTV monitor wall (16 screens) | WallDecor | 24,10,2 | -25,25,-98.5 | 0 | SmoothPlastic | #111111 | N | ViewCameras | CameraSystem | 1 | 0,0 |  |
| MALL_H_CONSOLE_01 | MALL_H_SEC | Security console desk | Objective | 20,3.5,4 | -25,21.75,-92 | 0 | SmoothPlastic | #2E3138 | Y | LoopFootage | Obj_CCTVLoop | 1 | 0,0 | Objective MO06 (Survivor) / Cameras ability (Hunter) |
| MALL_H_CHAIR_01 | MALL_H_SEC | Office chair | Furniture | 2,4,2 | -31,22,-88 | 0 | Fabric | #2E3138 | Y | Sit | SeatController | 3 | 6,0 |  |
| MALL_H_KEYRACK_01 | MALL_H_SEC | Key cabinet | WallDecor | 0.5,4,3 | -39.6,24,-84 | 0 | Metal | #8D8F91 | N | - | - | 1 | 0,0 |  |
| MALL_H_HUNTERSPAWN | MALL_H_SEC | Hunter spawn (holding room) | Spawn | 2,5,2 | -25,22.5,-83 | 180 | Plastic | #C0392B | N | - | RoundManager | 1 | 0,0 | Hunter faces door; screen blackout during hiding phase |
| MALL_OFF_DESK_01 | MALL_OFFICE | Manager desk | Furniture | 6,3,3 | 16,21.5,-94 | 0 | Wood | #C8A27A | Y | - | - | 1 | 0,0 |  |
| MALL_OFF_PA_01 | MALL_OFFICE | PA microphone console | Objective | 3,4,2 | 19,22,-90 | 0 | Metal | #2E3138 | Y | MakeAnnouncement | Obj_PA | 1 | 0,0 | Objective MO10 |
| MALL_OFF_KEYSPOT_01 | MALL_OFFICE | Keycard candidate spot | Objective | 1,1,1 | 12,20.5,-86 | 0 | Metal | #FFC845 | N | PickKeycard | Obj_Keycard | 1 | 0,0 | MO05 candidate D |
| MALL_G_ST_RACK_01 | MALL_G_STRIDE | Shoe wall | Fixture | 30,10,2 | -75,25,78.5 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 1 | 0,0 |  |
| MALL_G_ST_ROUND_01 | MALL_G_STRIDE | Sportswear round rack | Fixture | 5,5,5 | -90,22.5,35 | 0 | Metal | #B8BDC4 | Y | Browse | NPCBrowse | 2 | 30,0 |  |
| MALL_G_ST_TREAD_01 | MALL_G_STRIDE | Treadmill demo | Fixture | 4,5,8 | -100,22.5,60 | 0 | Metal | #2E3138 | Y | TryTreadmill | NPCIdle | 1 | 0,0 |  |
| MALL_G_LU_SOFA_01 | MALL_G_LUMEN | Showroom sofa | Furniture | 10,4,4 | -80,22,-25 | 0 | Fabric | #7A6A8E | Y | Sit | SeatController | 1 | 0,0 |  |
| MALL_G_LU_BED_01 | MALL_G_LUMEN | Showroom bed (hide under) | Hide | 8,3,10 | -95,21.5,5 | 0 | Fabric | #F4F1EA | Y | HideUnderBed | Hide_UnderBed | 1 | 0,0 |  |
| MALL_G_LU_LAMPS_01 | MALL_G_LUMEN | Lamp display table | Fixture | 8,6,4 | -60,23,-32 | 0 | Wood | #C8A27A | Y | Browse | NPCBrowse | 1 | 0,0 |  |
| MALL_G_AR_CAB_R1 | MALL_G_ARCADE | Arcade cabinet | Fixture | 3,7,3 | -150,23.5,-95 | 0 | SmoothPlastic | #7B2FF7 | Y | PlayArcade | NPCIdle | 8 | 6,0 |  |
| MALL_G_AR_CAB_R2 | MALL_G_ARCADE | Arcade cabinet | Fixture | 3,7,3 | -150,23.5,-60 | 0 | SmoothPlastic | #1FA3A3 | Y | PlayArcade | NPCIdle | 8 | 6,0 |  |
| MALL_G_AR_CLAW_01 | MALL_G_ARCADE | Claw machine | Fixture | 4,7,4 | -60,23.5,-95 | 0 | Glass | #E84393 | Y | PlayClaw | NPCIdle | 3 | 6,0 |  |
| MALL_G_AR_PRIZE_01 | MALL_G_ARCADE | Prize counter (fuse pickup) | Objective | 12,4,3 | -100,22,-44 | 0 | SmoothPlastic | #FFC845 | Y | ClaimFuse | Obj_Fuse | 1 | 0,0 | Objective MO11 pickup |
| MALL_G_GL_ISLAND_01 | MALL_G_GLOW | Cosmetics island | Fixture | 8,4,8 | 60,22,50 | 0 | SmoothPlastic | #F8C8DC | Y | TryMakeup | NPCBrowse | 2 | 30,0 | X 60 and 90 |
| MALL_G_GL_MIRROR_01 | MALL_G_GLOW | Vanity mirror wall | WallDecor | 30,8,0.5 | 75,25,79.5 | 0 | Glass | #DDEEF5 | N | - | - | 1 | 0,0 |  |
| MALL_G_VE_CASE_01 | MALL_G_VELVET | Jewelry glass case | Fixture | 8,4,3 | 60,22,-30 | 0 | Glass | #E8D9A8 | Y | Browse | NPCBrowse | 3 | 0,15 | Z -30..0 |
| MALL_G_VE_SAFE_01 | MALL_G_VELVET | Back safe | Fixture | 4,6,4 | 105,23,-35 | 0 | Metal | #5A5F66 | Y | - | - | 1 | 0,0 |  |
| MALL_G_CI_CONC_01 | MALL_G_CINEMA | Concession counter | Fixture | 30,4,4 | 130,22,-92 | 0 | SmoothPlastic | #C0392B | Y | BuyPopcorn | Cashier | 1 | 0,0 |  |
| MALL_G_CI_PODIUM_01 | MALL_G_CINEMA | Ticket podium | Fixture | 2,4,2 | 90,22,-50 | 0 | Metal | #FFC845 | Y | ShowTicket | NPCIdle | 1 | 0,0 |  |
| MALL_G_CI_FUSEBOX_01 | MALL_G_CINEMA | Projector fuse box | Objective | 1,6,4 | 158.5,23,-70 | 0 | Metal | #8D8F91 | Y | InsertFuse | Obj_Fuse | 1 | 0,0 | Objective MO11 drop-off |
| MALL_G_CI_POSTER_01 | MALL_G_CINEMA | Movie poster lightbox (original films) | WallDecor | 6,9,0.3 | 60,25,-99.6 | 0 | Neon | #FFFFFF | N | - | - | 4 | 15,0 | Films: 'Moon Diner' 'Quiet Penguins' 'The Last Elevator' 'Turbo Grandma' |
| MALL_G_CF_COUNTER_01 | MALL_G_CAFE | Cafe counter + espresso machine | Fixture | 16,4,4 | -75,22,117 | 0 | Wood | #8B5E3C | Y | Order | FoodCounter | 1 | 0,0 |  |
| MALL_G_CF_TABLE_01 | MALL_G_CAFE | Cafe table + 2 chairs | Furniture | 5,3,5 | -95,21.5,88 | 0 | Wood | #C8A27A | Y | Sit|Eat | SeatController | 3 | 15,0 | X -95..-65 Z 88 |
| MALL_G_KD_PLAY_01 | MALL_G_KIDS | Play structure (slides + tunnel) | Hide | 20,10,16 | 80,25,104 | 0 | SmoothPlastic | #FFC845 | Y | EnterTunnel | Hide_Tunnel | 1 | 0,0 |  |
| MALL_G_KD_BALLPIT_01 | MALL_G_KIDS | Ball pit | Hide | 10,2,10 | 100,21,90 | 0 | SmoothPlastic | #1FA3A3 | P | DiveInBallPit | Hide_BallPit | 1 | 0,0 | Non-colliding for players; NPC-avoid |
| MALL_X_ESC_EPAD | MALL_X_EPAD | Escape zone K1 | EscapeZone | 18,10,22 | 170,5,72 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 | Invisible trigger |
| MALL_X_ESC_DOCK | MALL_X_DOCK | Escape zone K2 | EscapeZone | 30,10,16 | 10,5,-160 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MALL_X_ESC_YARD | MALL_X_YARD | Escape zone K3 | EscapeZone | 20,10,20 | -175,5,-40 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MALL_X_ESC_PARK | MALL_X_PARK | Escape zone K4 (beyond barrier) | EscapeZone | 30,10,8 | -230,5,165 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MALL_X_ESC_PLAZA | MALL_X_PLAZA | Escape zone K5 | EscapeZone | 60,10,20 | 0,5,150 | 0 | ForceField | #2ECC71 | N | - | EscapeZone | 1 | 0,0 |  |
| MALL_X_BARRIER_01 | MALL_X_PARK | Parking barrier arm | Interactive | 16,4,1 | -230,2,155 | 0 | Metal | #FFC845 | Y | RaiseBarrier | Obj_Barrier | 1 | 0,0 | Objective MO04; lowered = blocks lane |
| MALL_X_BOOTH_01 | MALL_X_PARK | Barrier ticket booth | Fixture | 6,8,6 | -246,4,155 | 0 | SmoothPlastic | #F4F1EA | Y | - | - | 1 | 0,0 |  |
| MALL_X_CAR_R1 | MALL_X_PARK | Parked car (sedan/hatch variants) | Prop | 16,6,8 | -280,3,16 | 0 | SmoothPlastic | #7F8C8D | Y | HideBehindCar | - | 6 | 0,24 | Body colors random from palette |
| MALL_X_CAR_R2 | MALL_X_PARK | Parked car | Prop | 16,6,8 | -205,3,16 | 0 | SmoothPlastic | #7F8C8D | Y | HideBehindCar | - | 6 | 0,24 |  |
| MALL_X_FENCE_PARK | MALL_X_PARK | Perimeter fence (south) with gate gap | Exterior | 140,10,1 | -230,5,0.5 | 0 | DiamondPlate | #5A5F66 | Y | - | - | 1 | 0,0 | Separates parking from service yard |
| MALL_X_BOLLARD_01 | MALL_X_PLAZA | Bollards | Prop | 1,3,1 | -30,1.5,128 | 0 | Metal | #2E3138 | Y | - | - | 7 | 10,0 |  |
| MALL_X_PLANTER_01 | MALL_X_PLAZA | Plaza planter with palm | Prop | 6,18,6 | -60,9,140 | 0 | Concrete | #D9D4CA | Y | - | - | 2 | 120,0 |  |
| MALL_X_DOCKTRUCK_01 | MALL_X_DOCK | Delivery truck (parked) | Prop | 10,12,24 | 45,6,-158 | 0 | Metal | #F4F1EA | Y | HideBehind | - | 1 | 0,0 |  |
| MALL_SPAWN_S01 | MALL_C_CLOTH | Survivor spawn S01 | Spawn | 2,5,2 | -60,2.5,40 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S02 | MALL_D_ELEC | Survivor spawn S02 | Spawn | 2,5,2 | 60,2.5,40 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S03 | MALL_F_SUPER | Survivor spawn S03 | Spawn | 2,5,2 | -110,2.5,-20 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S04 | MALL_E_FOOD | Survivor spawn S04 | Spawn | 2,5,2 | 90,2.5,-10 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S05 | MALL_TOYS | Survivor spawn S05 | Spawn | 2,5,2 | 135,2.5,110 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S06 | MALL_BLOOM | Survivor spawn S06 | Spawn | 2,5,2 | -75,2.5,95 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S07 | MALL_BOOKS | Survivor spawn S07 | Spawn | 2,5,2 | 75,2.5,95 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S08 | MALL_B_ATRIUM | Survivor spawn S08 | Spawn | 2,5,2 | -30,2.5,-20 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S09 | MALL_G_STRIDE | Survivor spawn S09 | Spawn | 2,5,2 | -75,22.5,40 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S10 | MALL_G_VELVET | Survivor spawn S10 | Spawn | 2,5,2 | 75,22.5,-5 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S11 | MALL_G_LOUNGE | Survivor spawn S11 | Spawn | 2,5,2 | 0,22.5,95 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_SPAWN_S12 | MALL_G_ARCADE | Survivor spawn S12 | Spawn | 2,5,2 | -100,22.5,-78 | 0 | Plastic | #2ECC71 | N | - | RoundManager | 1 | 0,0 | Survivor start point (shuffled) |
| MALL_E_PHOTOBOOTH_01 | MALL_E_FOOD | Photo booth SNAPPY (curtain; enter) | Hide | 4,8,6 | 157,4,-40 | 0 | SmoothPlastic | #F2994A | Y | EnterBooth | Hide_Curtain | 1 | 0,0 | Public GF hide added in balance pass 2 |
| MALL_D_VRBOOTH_01 | MALL_D_ELEC | VR demo booth (enclosed; enter) | Hide | 6,8,6 | 47,4,40 | 0 | Glass | #2E3138 | Y | TryVR | Hide_Tunnel | 1 | 0,0 | Public GF hide added in balance pass 2 |
| MALL_F_DISPLAY_01 | MALL_F_SUPER | Cereal-box display tower (hide behind) | Hide | 6,9,6 | -57,4.5,-43 | 0 | Cardboard | #E8B931 | Y | HideBehind | Hide_Curtain | 1 | 0,0 | Public GF hide added in balance pass 2 |
