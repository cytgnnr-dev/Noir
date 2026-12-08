# DOC07 - Gameplay & Objectives

Status: **Specified**. Object IDs and coordinates below are taken from `data/objects_*.csv` (validated). Not implemented, not tested.

## 1. Objective system rules

| Rule | Value |
|---|---|
| Objectives per map | 12 (requirement: at least 10) |
| Required R | 5 if S <= 8, else 6 (S = Survivors at round start) |
| Active per round | R + 2, chosen by the round seed |
| Progress per completion | 100 / R percent (bar capped at 100 %) |
| Selection constraints | max 2 active per area code; at least 1 active on each floor that has objectives; if an active objective has a prerequisite (marked **Req**), the prerequisite is also forced active and counts toward R + 2 |
| Interaction | ProximityPrompt (range 8, server checks <= 10). Holds are cancelled by moving > 3 studs, by being caught, or by entering Exposed. |
| Co-op | Two Survivors on the same hold objective: duration x 0.6. |
| Noise | **Quiet**: no cue. **Local**: 3D sound radius 60. **Loud**: Hunter gets a 3-second map ping at the object (icon, no player position). |
| Suspicion | +3 / s while doing any objective (DOC01 5.4). |
| Completion feedback | Survivors: HUD tick + progress bar animation + event feed line. Hunter: event feed "Objective completed" (no location unless Loud). |
| Failure | Minigame errors reset the step (not the whole objective) and emit a Local noise. |
| Carry objectives | Carried item (fuse, package, painting, linen bag) is visible in hand; carrier walks at 11 (NPC 12) - a subtle tell. Drop on catch; dropped item returns to its pickup after 20 s. |
| Keys | MO05 keycard / HO04 master key / MU12 keycard: picked up by one Survivor, unlocks all Restricted doors **for that Survivor only**, lost on catch (respawns at its candidate spot after 20 s). |

### 1.1 Map-specific seeded rules
- **GRAND HOTEL - occupied rooms:** each round the seed marks 14 of the 28 standard guest rooms as *Occupied* (do-not-disturb hanger on the handle; door Locked for players and NPCs; its 3 hides unavailable). Never occupied: rooms that contain NPC route waypoints (301, 304, 306, 308, 310, 314, 317, 402) and room 410 (has waypoints). So the 14 occupied rooms are drawn from the other 19 rooms. Active hides per round: 42 in guest rooms + 22 elsewhere = 64 (instead of 106). Survivor spawn S09 is in room 310, which is never locked.

Legend for the tables: **Dur** = base hold or minigame time; **Noise**; **Req** = prerequisite; **Effect** = extra world effect besides progress.

## 2. MEGA MALL (MO01-MO12)

| ID | Name | Object (room) | Position | Interaction | Dur | Noise | Req | Effect / counter-play |
|---|---|---|---|---|---|---|---|---|
| MO01 | Restart the generator | MALL_MECH_GEN_01 (MALL_MECH) | (85, 5, -128) | 3-step minigame: prime (hold 2 s), choke (timing bar), pull (hold 3 s) | 8 s | Loud | - | Red pulse light turns white. Hunter can camp the single service door. |
| MO02 | Reset the fire alarm panel | MALL_B_FIREPANEL_01 (MALL_B_NLAND) | (-38.5, 3, -68) | Enter 4-symbol sequence shown on panel | 6 s | Local | - | Alarm chirp stops. Public location, NPCs pass by. |
| MO03 | Pay a parking ticket | MALL_JL_TICKET_01 (MALL_J_LOBBY) | (-150, 3.5, 118) | Hold | 5 s | Quiet | - | Ticket item in inventory; enables MO04. |
| MO04 | Raise the parking barrier | MALL_X_BARRIER_01 (MALL_X_PARK) | (-230, 2, 155) | Hold with ticket | 4 s | Local | MO03 | Barrier up; exit lane K4 clear. Outside, very exposed. |
| MO05 | Find the security keycard | One live spot of 4: MALL_C_KEYSPOT_01 (-95,0.5,48), MALL_D_KEYSPOT_01 (100,0.5,48), MALL_FREIGHT_KEYSPOT_01 (150,0.5,-125), MALL_OFF_KEYSPOT_01 (12,20.5,-86) | see left | Search (hold) at the spot; empty spots say "Nothing here" | 3 s | Quiet | - | Keycard opens Restricted doors (security room). |
| MO06 | Loop the CCTV footage | MALL_H_CONSOLE_01 (MALL_H_SEC) | (-25, 21.75, -92) | Hold | 6 s | Local | MO05 | Hunter cameras off 30 s. Next to Hunter spawn. |
| MO07 | Close the gas valve | MALL_E_K3_COOK (MALL_E_K3) | (107.5, 2, -98) | Turn valve: rotate input 3 times | 5 s | Local | - | Oven flame off. Staff room: disguise recommended. |
| MO08 | Deliver a package | Pickup MALL_I_PACKAGES_01 (40,1.5,-120) -> drop MALL_FREIGHT_DESK_01 (135,1.5,-132) | - | Carry ~100 studs through the service corridor | 2 s + walk | Quiet | - | Carried box visible. |
| MO09 | Read the receipt code | MALL_F_RECEIPT_01 (MALL_F_SUPER) | (-61, 4.5, -8) | Read 4-digit code; enter it at the same printer | 4 s | Quiet | - | Printer prints a coupon (flavour). |
| MO10 | Make a PA announcement | MALL_OFF_PA_01 (MALL_OFFICE) | (19, 22, -90) | Hold mic button | 5 s | Loud (announcement map-wide) | - | NPCs walk toward the entrance hall for 20 s (crowd cover). |
| MO11 | Fix the cinema power | Pickup MALL_G_AR_PRIZE_01 (-100,22,-44) -> install MALL_G_CI_FUSEBOX_01 (158.5,23,-70) | - | Claim fuse (2 s), carry across UF (~260 studs), insert (4 s) | 6 s + walk | Local | - | Cinema lights/music on; NPCs gather in cinema lobby 20 s. |
| MO12 | Reset the router | MALL_D_ROUTER_01 (MALL_D_STOR) | (95, 3.5, 58) | Hold; mid-way press button when LED turns green | 6 s | Quiet | - | Electronics TV wall reboots (flicker). |

## 3. GRAND HOTEL (HO01-HO12)

| ID | Name | Object (room) | Position | Interaction | Dur | Noise | Req | Effect / counter-play |
|---|---|---|---|---|---|---|---|---|
| HO01 | Restart the emergency generator | HOT_U_GENSET (HOT_U_GEN, B1) | (-90, -11, -70) | 3-step minigame | 8 s | Loud | - | B1 lights stop flickering. |
| HO02 | Shut down the pool pump | HOT_PLANT_PUMP (HOT_PLANT) | (75, 4, -70) | Hold | 5 s | Local | - | Pool waves stop; fog vents into pool hall 20 s (vision cover). |
| HO03 | Restore ballroom power | Pickup HOT_ENG_FUSE (56,2,-66) GF -> install HOT_AV_RACK (24,28,-46) F2 | - | Take fuse (2 s), carry up one floor, install (4 s) | 6 s + walk | Local | - | Ballroom and gallery lights to full brightness. |
| HO04 | Find the master key | One live spot of 3: HOT_C_KEYBOARD (-49.6,6,26) lobby, HOT_HK4_KEY (-30,56.5,-36) F4 HK closet, HOT_SW_SAFE (-118.5,61,-15) suite 411 | see left | Search (3 s); the safe needs a 3-digit dial minigame (code shown on a note in suite 412) | 3-8 s | Quiet | - | Master key opens Restricted doors (security room). |
| HO05 | Shut the kitchen gas main | HOT_F_STOVES (HOT_F_KITCHEN) | (-108, 2, -45.5) | Turn valve | 5 s | Local | - | Range flames off; chefs NPCs idle. |
| HO06 | Loop the CCTV footage | HOT_T_CONSOLE (HOT_T_SEC) | (-35, 1.75, -73) | Hold | 6 s | Local | HO04 | Hunter cameras off 30 s. |
| HO07 | Start the gala music | HOT_Q_DJ (HOT_Q_BALLROOM, F2) | (-104, 26, 60) | Pick 3 tracks in order shown on a setlist | 5 s | Loud (music) | - | Ballroom NPCs dance for the rest of the round (dance-floor cover). |
| HO08 | Start the slideshow | HOT_P_PROJ (HOT_P_CONF_B, F2) | (100, 27.5, 28) | Hold | 4 s | Local | - | Conference NPCs gather 20 s; room lights dim. |
| HO09 | Open the receiving door | Read HOT_N_ROTA (-79.2,5,-66) -> enter at HOT_RCV_KEYPAD (-119,4.5,-58) | - | Read 4-digit code (2 s), type it (keypad UI) | 6 s | Quiet | - | Roll-up door unlocked for the final phase (exit V2 still opens only by escape logic). |
| HO10 | Fix the laundry steam valve | HOT_M_IRON (HOT_M_LAUNDRY, B1) | (-70, -13.5, 0) | Turn valve + release pressure at the right moment | 6 s | Local | - | Steam stops; laundry noise drops (footsteps audible). |
| HO11 | Open the garage gate | HOT_U_GATEPANEL (HOT_U_GARAGE, B1) | (-117, -13.5, 55) | Hold | 5 s | Loud (gate motor) | - | Ramp gate raised; exit V3 can open in the final phase. |
| HO12 | Send linen down the chute | Take bag from a HK cart (HOT_C3_HKCART F3 or HK closets) -> HOT_CHUTE3_H (24,42,-47) or HOT_CHUTE4_H (24,58,-47) | - | Carry, then drop (2 s) | 2 s + walk | Local (whoosh in B1) | - | Laundry receives the bag (flavour). |

## 4. THE MUSEUM (MU01-MU12)

| ID | Name | Object (room) | Position | Interaction | Dur | Noise | Req | Effect / counter-play |
|---|---|---|---|---|---|---|---|---|
| MU01 | Reset the main breakers | MUS_EL_BREAKER (MUS_ELECTRICAL) | (42, 4, -100) | Flip 6 switches to match the diagram | 6 s | Local | - | Staff corridor lights restored. |
| MU02 | Excavate a fossil | MUS_D_DIGPIT (MUS_D_DINO) | (-137, 0.5, 75) | Dig at 3 spots (hold 2 s each) | 6 s | Quiet | - | NPC kids gather at the pit (cover). |
| MU03 | Run the launch simulation | MUS_F_MISSION (MUS_F_SPACE) | (58, 2, -30) | Hold; countdown 10 s plays after completion | 5 s | Loud (countdown + steam) | - | Space Hall filled with smoke 15 s (vision cover). |
| MU04 | Replace the forged painting | Restore at MUS_L_EASEL (-70,4,-60) -> hang at MUS_G_PAINT_P (100,30,42.5) UF | - | Restore minigame (match 4 colour patches, 6 s), carry painting through staff stair to UF, hang (2 s) | 8 s + walk | Quiet | - | One of the two partition paintings changes. |
| MU05 | Align the calendar stone | MUS_E_STONE (MUS_E_ANCIENT) | (125, 5, 90) | Rotate 3 rings to the seeded symbol (shown on a plaque in the hall) | 6 s | Local (stone grind) | - | Hidden compartment glows (flavour). |
| MU06 | Loop the CCTV footage | MUS_M_CONSOLE (MUS_M_SEC, UF) | (-16, 25.75, -52) | Hold | 6 s | Local | MU12 | Hunter cameras off 30 s. |
| MU07 | Search the archive records | MUS_O_TERMINAL (MUS_O_ARCHIVE, B1) | (0, -14, -106) | Search UI: pick the right shipment line (3 choices) | 5 s | Quiet | - | Reveals the loading-bay code (used by MU09). |
| MU08 | Drain the sump | MUS_PUMP (MUS_PUMP, B1) | (-70, -13, -48) | Hold + valve timing | 5 s | Local | - | B1 water puddles disappear (footstep splash sound removed). |
| MU09 | Open the loading bay | MUS_K_KEYPAD (MUS_K_LOAD) | (-106, 4.5, -109) | Type the code from MU07 | 3 s | Quiet | MU07 | Roll-up door unlocked for the final phase (exit Q2). |
| MU10 | Vault heist | MUS_P_CASE (MUS_P_VAULT, UF) | (0, 27, 10) | Cross the laser grid during off cycles (4 s on / 4 s off), hold 4 s at the case | 4 s | Loud if a beam is crossed while on | MU12 | Gem placed in a decoy case (flavour); highest risk objective. |
| MU11 | Charge the plasma orb | MUS_H_PLASMA (MUS_H_SCIENCE) | (-25, 3, 25) | Keep a slider inside a moving band | 6 s | Local (crackle) | - | Science Hall lights pulse purple 10 s. |
| MU12 | Take the staff keycard | MUS_I_TILL (MUS_I_GIFT) | (-33, 2, 68) | Open till drawer | 3 s | Quiet | - | Keycard opens Restricted doors (vault, security, server room, cold vault). |

## 5. Hunter gameplay loop
1. **Hiding phase (30 s):** blind in the holding room; listens to the map's ambience only.
2. **Main phase:** patrol high-overview points (map-specific, see DOC03-05 section 10), react to Loud pings, check objectives that are active (Hunter HUD lists active objective names, not locations), search hides selectively, use cameras when not looped, use Sprint Sense against runners.
3. **Final phase:** choose which exit(s) to guard. If only one exit opens, its location is shown to everybody.

## 6. Survivor gameplay loop
1. **Hiding phase:** learn active objectives (names + room names), pick a local NPC behaviour, optionally grab a disguise.
2. **Main phase:** move with NPC flow, do objectives in pairs (x0.6 duration), avoid sprinting, use hides when chased.
3. **Final phase:** reach an exit while NPCs evacuate (NPCs walk toward the exits, giving cover).

## 7. Balance targets (to verify in playtests, DOC10)

| Metric | Target |
|---|---|
| Survivor win rate | 45-55 % per map |
| Rounds reaching 100 % progress | 35-50 % |
| Average catches per round | S x 0.45 |
| False tags per Hunter round | 2-5 |
| Hide usage | 20-40 % of survivors use at least one hide |
| Objective completion time | median 20-40 s incl. travel |

## 8. Consistency review
- Every objective ID MO01-MO12, HO01-HO12, MU01-MU12 maps to at least one object in the data (checked by grep over `objects_*.csv`).
- Every prerequisite is on the same map and has no circular dependency: MO03->MO04, MO05->MO06, HO04->HO06, MU07->MU09, MU12->MU06, MU12->MU10.
- Every objective's room is reachable from the map's start room (validator BFS) and has at least one NPC waypoint within the room or the adjacent corridor, except MALL_X_PARK (MO04, exterior: NPCs do not go outside; intended high-exposure objective). HOT_AV, HOT_O_HK4, HOT_CHUTE3 and HOT_CHUTE4 had no waypoints in the first check; 13 waypoints and route R_H11 (housekeeping) were added to fix this.
- Durations and noise levels are design values, untested.
