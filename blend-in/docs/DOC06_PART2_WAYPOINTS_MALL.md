# DOC06 NPC & Pathfinding - Part 2: Waypoint Graph & Routes - MEGA MALL

Status: **Specified** (generated; every edge checked by validate.py: stays inside rooms, crosses walls only through doors with 0.9-stud margin, keeps 1-stud NPC radius from colliding objects; cross-floor edges only via links). Not implemented, not tested.

Links are bidirectional unless prefixed with `>`. Floor Y: EXT=0, GF=0, UF=20.


| WPID | Floor | X | Z | Room | Tags | Links |
|---|---|---|---|---|---|---|
| M_VEST | GF | 0 | 116 | MALL_A_VEST | Idle|Look | M_HALL_S |
| M_HALL_S | GF | 0 | 106 | MALL_A_HALL | Idle | M_HALL_W M_HALL_E |
| M_HALL_N | GF | 0 | 85 | MALL_A_HALL | Look | M_HALL_W M_HALL_E M_AT_C1 |
| M_HALL_W | GF | -30 | 96 | MALL_A_HALL |  | M_BL_C M_ATM M_AT_SW |
| M_HALL_E | GF | 30 | 96 | MALL_A_HALL |  | M_BK_C M_CARTS M_AT_SE |
| M_ATM | GF | -26 | 114 | MALL_A_HALL | Interact |  |
| M_CARTS | GF | 26 | 110 | MALL_A_HALL | Interact |  |
| M_AT_C1 | GF | 0 | 66 | MALL_B_ATRIUM | Look | M_AT_SW M_AT_SE M_ESC_SU_B M_ESC_SD_B |
| M_ESC_SU_B | GF | -4 | 59 | MALL_B_ATRIUM | Escalator | >M_ESC_SU_T |
| M_ESC_SD_B | GF | 4 | 59 | MALL_B_ATRIUM | Escalator |  |
| M_AT_SW | GF | -30 | 70 | MALL_B_ATRIUM |  | M_WP_E M_AT_W1 |
| M_AT_SE | GF | 30 | 70 | MALL_B_ATRIUM |  | M_EP_W M_AT_E1 |
| M_AT_W1 | GF | -30 | 32 | MALL_B_ATRIUM | Look | M_CL_MID M_AT_W2 M_AT_MIDW |
| M_AT_E1 | GF | 30 | 32 | MALL_B_ATRIUM | Look | M_EL_MID M_AT_E2 M_AT_MIDE |
| M_AT_MIDW | GF | -14 | 14 | MALL_B_ATRIUM | Idle | M_AT_MIDE M_AT_W2 |
| M_AT_MIDE | GF | 14 | 14 | MALL_B_ATRIUM | Idle | M_AT_E2 |
| M_AT_W2 | GF | -30 | -10 | MALL_B_ATRIUM |  | M_AT_W3 |
| M_AT_E2 | GF | 30 | -10 | MALL_B_ATRIUM |  | M_AT_E3 |
| M_AT_W3 | GF | -30 | -34 | MALL_B_ATRIUM |  | M_SM_ENT M_ESC_NU_B M_AT_NW M_FOUNT_W |
| M_AT_E3 | GF | 30 | -34 | MALL_B_ATRIUM |  | M_FC_ENT M_ESC_ND_B M_AT_NE M_FOUNT_E |
| M_ESC_NU_B | GF | -4 | -31 | MALL_B_ATRIUM | Escalator | >M_ESC_NU_T |
| M_ESC_ND_B | GF | 4 | -31 | MALL_B_ATRIUM | Escalator |  |
| M_FOUNT_W | GF | -14 | -40 | MALL_B_ATRIUM | Look|Interact |  |
| M_FOUNT_E | GF | 14 | -40 | MALL_B_ATRIUM | Look|Interact |  |
| M_AT_NW | GF | -24 | -52 | MALL_B_ATRIUM |  | M_NL_W |
| M_AT_NE | GF | 24 | -52 | MALL_B_ATRIUM |  | M_NL_E |
| M_NL_W | GF | -25 | -68 | MALL_B_NLAND |  | M_WC_N M_NL_C |
| M_NL_C | GF | 0 | -68 | MALL_B_NLAND |  | M_ELEV_G M_NL_E |
| M_NL_E | GF | 31 | -68 | MALL_B_NLAND |  | M_STAIR_G M_FC_NL |
| M_WC_N | GF | -25 | -88 | MALL_WC_N | Despawn |  |
| M_ELEV_G | GF | 0 | -82 | MALL_ELEV | Elevator | M_ELEV_U |
| M_STAIR_G | GF | 31 | -82 | MALL_STAIR_N | Stair | M_STAIR_U M_SVC_S |
| M_CL_MID | GF | -63 | 32 | MALL_C_CLOTH | Browse | M_CL_R1 M_CL_R2 M_CL_CASH M_CL_SW |
| M_CL_R1 | GF | -63 | 12 | MALL_C_CLOTH | Browse |  |
| M_CL_R2 | GF | -63 | 52 | MALL_C_CLOTH | Browse |  |
| M_CL_CASH | GF | -77 | 32 | MALL_C_CLOTH | Queue |  |
| M_CL_SW | GF | -74 | 22 | MALL_C_CLOTH |  | M_CL_FIT |
| M_CL_FIT | GF | -98 | 22 | MALL_C_CLOTH | Idle | M_CL_CAB3 M_CL_STOR |
| M_CL_CAB3 | GF | -106 | 21 | MALL_C_CLOTH | Inside|Hide |  |
| M_CL_STOR | GF | -100 | 54 | MALL_C_STOR | Staff |  |
| M_EL_MID | GF | 63 | 32 | MALL_D_ELEC | Browse | M_EL_R1 M_EL_R2 M_EL_CASH M_EL_SE |
| M_EL_R1 | GF | 63 | 12 | MALL_D_ELEC | Browse |  |
| M_EL_R2 | GF | 63 | 52 | MALL_D_ELEC | Browse |  |
| M_EL_CASH | GF | 77 | 32 | MALL_D_ELEC | Queue |  |
| M_EL_SE | GF | 74 | 22 | MALL_D_ELEC |  | M_EL_TV |
| M_EL_TV | GF | 98 | 22 | MALL_D_ELEC | Look | M_EL_STOR |
| M_EL_STOR | GF | 100 | 54 | MALL_D_STOR | Staff |  |
| M_SM_ENT | GF | -48 | -34 | MALL_F_SUPER |  | M_SM_FRONT M_SM_EXN M_SM_EXS |
| M_SM_FRONT | GF | -70 | -34 | MALL_F_SUPER |  | M_SM_N0 M_SM_S0 |
| M_SM_N0 | GF | -72 | -56 | MALL_F_SUPER |  | M_SM_CKN M_SM_N1 |
| M_SM_S0 | GF | -72 | -12 | MALL_F_SUPER |  | M_SM_CKS M_SM_S1 |
| M_SM_CKN | GF | -61 | -56 | MALL_F_SUPER | Queue | M_SM_EXN |
| M_SM_CKS | GF | -61 | -12 | MALL_F_SUPER | Queue | M_SM_EXS |
| M_SM_EXN | GF | -50 | -56 | MALL_F_SUPER |  |  |
| M_SM_EXS | GF | -50 | -12 | MALL_F_SUPER |  |  |
| M_SM_N1 | GF | -86 | -63 | MALL_F_SUPER |  | M_SM_A1 M_SM_N2 M_SM_FR1 |
| M_SM_N2 | GF | -110 | -63 | MALL_F_SUPER |  | M_SM_A2 M_SM_N3 |
| M_SM_N3 | GF | -138 | -63 | MALL_F_SUPER |  | M_SM_STOR |
| M_SM_A1 | GF | -86 | -35 | MALL_F_SUPER | Shop | M_SM_S1 |
| M_SM_A2 | GF | -110 | -35 | MALL_F_SUPER | Shop | M_SM_S2 |
| M_SM_A3 | GF | -134 | -35 | MALL_F_SUPER | Shop | M_SM_S3 M_SM_N3 |
| M_SM_S1 | GF | -86 | -7 | MALL_F_SUPER |  | M_SM_S2 |
| M_SM_S2 | GF | -110 | -7 | MALL_F_SUPER |  | M_SM_S3 |
| M_SM_S3 | GF | -134 | -7 | MALL_F_SUPER |  |  |
| M_SM_FR1 | GF | -90 | -85 | MALL_F_SUPER | Shop | M_SM_FR3 |
| M_SM_FR3 | GF | -70 | -88 | MALL_F_SUPER | Shop | M_SM_FR2 M_SVC_1 |
| M_SM_FR2 | GF | -55 | -85 | MALL_F_SUPER | Shop |  |
| M_SM_STOR | GF | -140 | -85 | MALL_F_STOR | Staff | M_SVC_WS |
| M_FC_ENT | GF | 48 | -30 | MALL_E_FOOD |  | M_FC_A |
| M_FC_A | GF | 70 | -30 | MALL_E_FOOD |  | M_FC_M M_FC_D M_FC_S1 |
| M_FC_M | GF | 90 | -30 | MALL_E_FOOD |  | M_FC_B M_FC_G |
| M_FC_B | GF | 110 | -30 | MALL_E_FOOD |  | M_FC_N M_FC_E |
| M_FC_N | GF | 130 | -30 | MALL_E_FOOD |  | M_FC_C M_FC_H M_FC_S3 |
| M_FC_C | GF | 150 | -30 | MALL_E_FOOD |  | M_FC_F |
| M_FC_D | GF | 70 | -70 | MALL_E_FOOD |  | M_FC_E M_FC_Q1 M_FC_Q2 M_FC_NL |
| M_FC_E | GF | 110 | -70 | MALL_E_FOOD |  | M_FC_F M_FC_Q3 M_FC_Q4 M_FC_S2 |
| M_FC_F | GF | 150 | -70 | MALL_E_FOOD |  | M_FC_Q5 |
| M_FC_Q1 | GF | 52 | -78 | MALL_E_FOOD | Queue |  |
| M_FC_Q2 | GF | 76 | -78 | MALL_E_FOOD | Queue |  |
| M_FC_Q3 | GF | 100 | -78 | MALL_E_FOOD | Queue |  |
| M_FC_Q4 | GF | 124 | -78 | MALL_E_FOOD | Queue |  |
| M_FC_Q5 | GF | 148 | -78 | MALL_E_FOOD | Queue |  |
| M_FC_NL | GF | 48 | -68 | MALL_E_FOOD |  |  |
| M_FC_G | GF | 90 | -10 | MALL_E_FOOD | Idle |  |
| M_FC_H | GF | 130 | -10 | MALL_E_FOOD |  | M_PET |
| M_FC_S1 | GF | 60 | -37 | MALL_E_FOOD | Sit|Eat |  |
| M_FC_S2 | GF | 100 | -57 | MALL_E_FOOD | Sit|Eat |  |
| M_FC_S3 | GF | 140 | -17 | MALL_E_FOOD | Sit|Eat |  |
| M_PET | GF | 135 | 20 | MALL_PETS | Look |  |
| M_WP_E | GF | -50 | 72 | MALL_W_PASS |  | M_WP_M |
| M_WP_M | GF | -75 | 72 | MALL_W_PASS |  | M_WP_W M_BL_C |
| M_WP_W | GF | -100 | 72 | MALL_W_PASS |  | M_JL_C |
| M_BL_C | GF | -75 | 100 | MALL_BLOOM | Look |  |
| M_JL_C | GF | -135 | 72 | MALL_J_LOBBY |  | M_JL_TIX M_WC_W M_JL_DOOR |
| M_JL_TIX | GF | -142 | 112 | MALL_J_LOBBY | Interact |  |
| M_JL_DOOR | GF | -150 | 80 | MALL_J_LOBBY | Idle |  |
| M_WC_W | GF | -135 | 20 | MALL_WC_W | Despawn |  |
| M_EP_W | GF | 50 | 72 | MALL_E_PASS |  | M_EP_M |
| M_EP_M | GF | 75 | 72 | MALL_E_PASS |  | M_EP_E M_BK_C |
| M_EP_E | GF | 100 | 72 | MALL_E_PASS |  | M_EX_C |
| M_BK_C | GF | 75 | 100 | MALL_BOOKS | Browse |  |
| M_EX_C | GF | 135 | 72 | MALL_K_EXITE |  | M_EX_DOOR M_TOY_C M_WC_E |
| M_EX_DOOR | GF | 152 | 72 | MALL_K_EXITE | Idle |  |
| M_TOY_C | GF | 135 | 100 | MALL_TOYS | Browse |  |
| M_WC_E | GF | 135 | 52 | MALL_WC_E | Despawn |  |
| M_SVC_W | GF | -130 | -105 | MALL_SVC | Staff | M_SVC_1 M_WASTE M_SVC_WS |
| M_SVC_WS | GF | -140 | -105 | MALL_SVC | Staff |  |
| M_SVC_1 | GF | -70 | -105 | MALL_SVC | Staff | M_SVC_C M_LOCK |
| M_SVC_C | GF | 10 | -105 | MALL_SVC | Staff | M_SVC_S M_STOR_C |
| M_SVC_S | GF | 31 | -105 | MALL_SVC | Staff | M_SVC_2 |
| M_SVC_2 | GF | 85 | -105 | MALL_SVC | Staff | M_SVC_K3 M_MECH |
| M_SVC_K3 | GF | 100 | -105 | MALL_SVC | Staff | M_K3 M_SVC_E |
| M_SVC_E | GF | 135 | -105 | MALL_SVC | Staff | M_FREIGHT |
| M_K3 | GF | 100 | -92 | MALL_E_K3 | Staff|Work |  |
| M_STOR_C | GF | 10 | -125 | MALL_I_STOR | Staff |  |
| M_LOCK | GF | -70 | -125 | MALL_LOCKERS | Staff |  |
| M_MECH | GF | 85 | -115 | MALL_MECH | Staff |  |
| M_FREIGHT | GF | 135 | -120 | MALL_FREIGHT | Staff |  |
| M_WASTE | GF | -130 | -118 | MALL_WASTE | Staff |  |
| M_ESC_SU_T | UF | -4 | 16 | MALL_G_BRIDGE_C | Escalator | M_UBR_C |
| M_ESC_SD_T | UF | 4 | 16 | MALL_G_BRIDGE_C | Escalator | >M_ESC_SD_B |
| M_ESC_NU_T | UF | -4 | 12 | MALL_G_BRIDGE_C | Escalator | M_UBR_C |
| M_ESC_ND_T | UF | 4 | 12 | MALL_G_BRIDGE_C | Escalator | >M_ESC_ND_B |
| M_UBR_C | UF | 0 | 14 | MALL_G_BRIDGE_C | Look | M_ESC_SD_T M_ESC_ND_T M_UB_W3 M_UB_E3 |
| M_UB_W1 | UF | -30 | 74 | MALL_G_BALC_W |  | M_UBS M_UL_W M_UB_W2 |
| M_UB_W2 | UF | -30 | 50 | MALL_G_BALC_W | Look | M_ST_C M_UB_W3 |
| M_UB_W3 | UF | -30 | 14 | MALL_G_BALC_W | Look | M_UB_W4 |
| M_UB_W4 | UF | -30 | -10 | MALL_G_BALC_W |  | M_LU_C M_UB_W5 |
| M_UB_W5 | UF | -30 | -51 | MALL_G_BALC_W |  | M_AR_2 M_UN_W M_UBN |
| M_UB_E1 | UF | 30 | 74 | MALL_G_BALC_E |  | M_UBS M_UL_E M_UB_E2 |
| M_UB_E2 | UF | 30 | 50 | MALL_G_BALC_E | Look | M_GL_C M_UB_E3 |
| M_UB_E3 | UF | 30 | 14 | MALL_G_BALC_E | Look | M_UB_E4 |
| M_UB_E4 | UF | 30 | -10 | MALL_G_BALC_E |  | M_VE_C M_UB_E5 |
| M_UB_E5 | UF | 30 | -51 | MALL_G_BALC_E |  | M_CI_2 M_UN_E M_UBN |
| M_UBS | UF | 0 | 75 | MALL_G_BRIDGE_S | Look | M_UL_C |
| M_UBN | UF | 0 | -57 | MALL_G_BRIDGE_N | Look | M_UN_C |
| M_UL_W | UF | -30 | 100 | MALL_G_LOUNGE |  | M_UL_C M_CF_C |
| M_UL_C | UF | 0 | 100 | MALL_G_LOUNGE | Idle | M_UL_E |
| M_UL_E | UF | 30 | 100 | MALL_G_LOUNGE |  | M_KD_C |
| M_CF_C | UF | -75 | 100 | MALL_G_CAFE | Queue |  |
| M_KD_C | UF | 60 | 90 | MALL_G_KIDS | Look |  |
| M_ST_C | UF | -75 | 50 | MALL_G_STRIDE | Browse |  |
| M_LU_C | UF | -75 | -10 | MALL_G_LUMEN | Browse |  |
| M_AR_2 | UF | -60 | -55 | MALL_G_ARCADE | Interact | M_AR_C |
| M_AR_C | UF | -100 | -75 | MALL_G_ARCADE | Interact |  |
| M_GL_C | UF | 75 | 40 | MALL_G_GLOW | Browse |  |
| M_VE_C | UF | 75 | -10 | MALL_G_VELVET | Browse |  |
| M_CI_2 | UF | 60 | -55 | MALL_G_CINEMA |  | M_CI_C |
| M_CI_C | UF | 100 | -70 | MALL_G_CINEMA | Queue |  |
| M_UN_W | UF | -25 | -68 | MALL_G_NLAND |  | M_UN_C M_SEC_C |
| M_UN_C | UF | 0 | -68 | MALL_G_NLAND |  | M_ELEV_U M_UN_O |
| M_UN_O | UF | 16 | -68 | MALL_G_NLAND |  | M_UN_E M_OFF_C |
| M_UN_E | UF | 31 | -68 | MALL_G_NLAND |  | M_STAIR_U |
| M_SEC_C | UF | -25 | -81 | MALL_H_SEC | Restricted |  |
| M_OFF_C | UF | 15 | -84 | MALL_OFFICE | Staff |  |
| M_ELEV_U | UF | 0 | -82 | MALL_ELEV | Elevator |  |
| M_STAIR_U | UF | 31 | -82 | MALL_STAIR_N | Stair |  |

Total waypoints: 157

## Routes

| RouteID | Name | Length (wps) | Sequence |
|---|---|---|---|
| R_M01 | Window Shopper (GF fashion + tech) | 22 | M_HALL_N M_HALL_W M_AT_SW M_AT_W1 M_CL_MID M_CL_R1 M_CL_MID M_CL_R2 M_CL_MID M_CL_CASH M_CL_MID M_AT_W1 M_AT_MIDW M_AT_MIDE M_AT_E1 M_EL_MID M_EL_R2 M_EL_MID M_AT_E1 M_AT_SE M_HALL_E M_HALL_N |
| R_M02 | Grocery Run (all aisles + checkout) | 22 | M_AT_W2 M_AT_W3 M_SM_ENT M_SM_FRONT M_SM_N0 M_SM_N1 M_SM_A1 M_SM_S1 M_SM_S2 M_SM_A2 M_SM_N2 M_SM_N3 M_SM_A3 M_SM_S3 M_SM_S2 M_SM_S1 M_SM_S0 M_SM_CKS M_SM_EXS M_SM_ENT M_AT_W3 M_AT_W2 |
| R_M03 | Fresh & Frozen | 14 | M_SM_ENT M_SM_FRONT M_SM_N0 M_SM_N1 M_SM_FR1 M_SM_FR3 M_SM_FR2 M_SM_FR3 M_SM_FR1 M_SM_N1 M_SM_N0 M_SM_CKN M_SM_EXN M_SM_ENT |
| R_M04 | Lunch Break (queue + eat) | 26 | M_AT_E2 M_AT_E3 M_FC_ENT M_FC_A M_FC_D M_FC_Q2 M_FC_D M_FC_A M_FC_S1 M_FC_A M_FC_M M_FC_G M_FC_M M_FC_B M_FC_E M_FC_Q3 M_FC_E M_FC_S2 M_FC_E M_FC_D M_FC_NL M_NL_E M_NL_C M_NL_W M_AT_NW M_AT_W3 |
| R_M05 | Upper Loop via south escalators | 21 | M_AT_C1 M_ESC_SU_B M_ESC_SU_T M_UBR_C M_UB_W3 M_UB_W2 M_ST_C M_UB_W2 M_UB_W1 M_UL_W M_UL_C M_UL_E M_UB_E1 M_UB_E2 M_GL_C M_UB_E2 M_UB_E3 M_UBR_C M_ESC_SD_T M_ESC_SD_B M_AT_C1 |
| R_M06 | Arcade & Cinema via north escalators | 23 | M_AT_W3 M_ESC_NU_B M_ESC_NU_T M_UBR_C M_UB_W3 M_UB_W4 M_UB_W5 M_AR_2 M_AR_C M_AR_2 M_UB_W5 M_UBN M_UB_E5 M_CI_2 M_CI_C M_CI_2 M_UB_E5 M_UB_E4 M_UB_E3 M_UBR_C M_ESC_ND_T M_ESC_ND_B M_AT_E3 |
| R_M07 | Parking Arrival Walk | 24 | M_JL_DOOR M_JL_C M_JL_TIX M_JL_C M_WP_W M_WP_M M_BL_C M_HALL_W M_HALL_N M_AT_C1 M_AT_SE M_EP_W M_EP_M M_BK_C M_EP_M M_EP_E M_EX_C M_TOY_C M_EX_C M_EP_E M_EP_M M_EP_W M_AT_SE M_AT_E1 |
| R_M08 | Restroom & Fountain Loop | 18 | M_AT_W3 M_FOUNT_W M_AT_W3 M_AT_NW M_NL_W M_WC_N M_NL_W M_NL_C M_NL_E M_AT_NE M_AT_E3 M_FOUNT_E M_AT_E3 M_AT_E2 M_AT_MIDE M_AT_MIDW M_AT_W2 M_AT_W3 |
| R_M09 | Staff Service Loop (STAFF role only) | 27 | M_STAIR_G M_SVC_S M_SVC_C M_STOR_C M_SVC_C M_SVC_1 M_LOCK M_SVC_1 M_SVC_W M_SVC_WS M_SM_STOR M_SVC_WS M_SVC_W M_SVC_1 M_SVC_C M_SVC_S M_SVC_2 M_SVC_K3 M_K3 M_SVC_K3 M_SVC_E M_FREIGHT M_SVC_E M_SVC_K3 M_SVC_2 M_SVC_S M_STAIR_G |
| R_M10 | Pets & Dessert | 19 | M_AT_E3 M_FC_ENT M_FC_A M_FC_M M_FC_B M_FC_N M_FC_H M_PET M_FC_H M_FC_N M_FC_C M_FC_F M_FC_Q5 M_FC_F M_FC_E M_FC_D M_FC_A M_FC_ENT M_AT_E3 |
| R_M11 | Security Guard Patrol (GUARD role only) | 18 | M_UN_C M_UN_W M_SEC_C M_UN_W M_UB_W5 M_UBN M_UN_C M_UN_O M_OFF_C M_UN_O M_UN_E M_STAIR_U M_STAIR_G M_NL_E M_NL_C M_ELEV_G M_ELEV_U M_UN_C |
