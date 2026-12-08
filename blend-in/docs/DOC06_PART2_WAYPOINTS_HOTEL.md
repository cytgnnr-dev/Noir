# DOC06 NPC & Pathfinding - Part 2: Waypoint Graph & Routes - GRAND HOTEL

Status: **Specified** (generated; every edge checked by validate.py: stays inside rooms, crosses walls only through doors with 0.9-stud margin, keeps 1-stud NPC radius from colliding objects; cross-floor edges only via links). Not implemented, not tested.

Links are bidirectional unless prefixed with `>`. Floor Y: EXT=0, B1=-16, GF=0, F2=24, F3=40, F4=56.


| WPID | Floor | X | Z | Room | Tags | Links |
|---|---|---|---|---|---|---|
| H_LB_S | GF | 0 | 74 | HOT_B_LOBBY | Idle | H_LB_FOOT H_LB_SW H_LB_SE |
| H_LB_FOOT | GF | 0 | 66 | HOT_B_LOBBY | Look | H_GL_W1 H_GL_E1 |
| H_LB_SW | GF | -30 | 72 | HOT_B_LOBBY |  | H_LB_W |
| H_LB_SE | GF | 30 | 72 | HOT_B_LOBBY |  | H_LB_E |
| H_LB_W | GF | -32 | 45 | HOT_B_LOBBY | Queue | H_RS_E H_LB_NW |
| H_LB_E | GF | 32 | 45 | HOT_B_LOBBY | Sit | H_PL_W H_LB_NE |
| H_LB_NW | GF | -28 | 16 | HOT_B_LOBBY |  | H_KH_W |
| H_LB_NE | GF | 28 | 16 | HOT_B_LOBBY |  | H_KH_E |
| H_RC_ST | GF | -46 | 26 | HOT_B_LOBBY | Staff | H_SCW_N |
| H_KH_W | GF | -20 | -5 | HOT_K_HALL |  | H_KH_C H_SCW H_BELL |
| H_KH_C | GF | 0 | -5 | HOT_K_HALL | Idle | H_KH_E H_EL2_GF |
| H_KH_E | GF | 20 | -5 | HOT_K_HALL |  | H_SP_L H_ICE |
| H_BELL | GF | -25 | -26 | HOT_BELL | Staff |  |
| H_ICE | GF | 25 | -26 | HOT_ICE_GF | Interact |  |
| H_EL2_GF | GF | 0 | -26 | HOT_ELEV_G2 | Elevator | H_EL2_F2 |
| H_SCW | GF | -51 | -5 | HOT_SCW | Staff | H_SCW_N H_SA_GF H_KT_E |
| H_SCW_N | GF | -46 | 0 | HOT_SCW | Staff |  |
| H_RS_E | GF | -58 | 50 | HOT_E_REST | Queue | H_RS_M |
| H_RS_M | GF | -70 | 50 | HOT_E_REST |  | H_RS_W H_RS_KOUT |
| H_RS_W | GF | -95 | 55 | HOT_E_REST |  | H_RS_TER H_RS_KIN |
| H_RS_TER | GF | -114 | 55 | HOT_E_REST | Look |  |
| H_RS_KIN | GF | -100 | 16 | HOT_E_REST | Staff | H_KT_KIN |
| H_RS_KOUT | GF | -75 | 16 | HOT_E_REST | Staff | H_KT_KOUT |
| H_KT_KIN | GF | -100 | 4 | HOT_F_KITCHEN | Staff | H_KT_KW |
| H_KT_KW | GF | -110 | 4 | HOT_F_KITCHEN | Staff | H_KT_W |
| H_KT_W | GF | -110 | -15 | HOT_F_KITCHEN | Staff|Work | H_KT_C |
| H_KT_KOUT | GF | -75 | 4 | HOT_F_KITCHEN | Staff | H_KT_E H_KT_C |
| H_KT_E | GF | -66 | -5 | HOT_F_KITCHEN | Staff | H_KT_C |
| H_KT_C | GF | -80 | -15 | HOT_F_KITCHEN | Staff|Work | H_KT_N |
| H_KT_N | GF | -90 | -40 | HOT_F_KITCHEN | Staff|Work | H_NC_K |
| H_SP_L | GF | 45 | -5 | HOT_SPA_LOBBY | Queue | H_SP_ST H_SP_IN H_SP_PL |
| H_SP_ST | GF | 51 | -12 | HOT_SPA_LOBBY |  | H_SB_GF |
| H_SP_PL | GF | 55 | 0 | HOT_SPA_LOBBY |  | H_PL_DOOR |
| H_SP_IN | GF | 70 | -5 | HOT_S_SPA |  | H_SP_C |
| H_SP_C | GF | 85 | -25 | HOT_S_SPA | Idle | H_SP_SAUNA H_SP_N |
| H_SP_SAUNA | GF | 100 | -30 | HOT_S_SPA | Hide |  |
| H_SP_N | GF | 90 | -40 | HOT_S_SPA | Staff | H_NC_E |
| H_PL_DOOR | GF | 55 | 16 | HOT_R_POOL |  | H_PL_NW |
| H_PL_W | GF | 60 | 50 | HOT_R_POOL | Look | H_PL_SW H_PL_NW |
| H_PL_SW | GF | 62 | 69 | HOT_R_POOL |  | H_PL_S |
| H_PL_S | GF | 90 | 69 | HOT_R_POOL | Sit | H_PL_SE |
| H_PL_SE | GF | 116 | 69 | HOT_R_POOL |  | H_PL_E |
| H_PL_E | GF | 115 | 45 | HOT_R_POOL | Look | H_PL_NE |
| H_PL_NE | GF | 116 | 18 | HOT_R_POOL |  | H_PL_N |
| H_PL_N | GF | 90 | 18 | HOT_R_POOL | Interact | H_PL_NW |
| H_PL_NW | GF | 62 | 18 | HOT_R_POOL |  |  |
| H_NC_W | GF | -100 | -52 | HOT_N_CORR | Staff | H_NC_K H_RCV |
| H_NC_K | GF | -90 | -52 | HOT_N_CORR | Staff | H_NC_BRK |
| H_NC_BRK | GF | -65 | -52 | HOT_N_CORR | Staff | H_NC_A H_BRK |
| H_NC_A | GF | -51 | -52 | HOT_N_CORR | Staff | H_NC_SEC H_SA_GF |
| H_NC_SEC | GF | -35 | -52 | HOT_N_CORR | Staff | H_NC_HK H_SEC |
| H_NC_HK | GF | -24 | -52 | HOT_N_CORR | Staff | H_NC_C H_HK |
| H_NC_C | GF | 0 | -52 | HOT_N_CORR | Staff | H_NC_LUG H_SVCEL_GF H_LCK |
| H_NC_LUG | GF | 24 | -52 | HOT_N_CORR | Staff | H_NC_ENG H_LUG |
| H_NC_ENG | GF | 40 | -52 | HOT_N_CORR | Staff | H_NC_B H_ENG |
| H_NC_B | GF | 51 | -52 | HOT_N_CORR | Staff | H_NC_E H_SB_GF |
| H_NC_E | GF | 90 | -52 | HOT_N_CORR | Staff | H_PLANT |
| H_RCV | GF | -100 | -64 | HOT_RECEIVING | Staff |  |
| H_BRK | GF | -65 | -64 | HOT_N_BREAK | Staff|Sit |  |
| H_SEC | GF | -35 | -63 | HOT_T_SEC | Restricted |  |
| H_HK | GF | -24 | -45 | HOT_O_HKSTOR | Staff |  |
| H_LCK | GF | 0 | -66 | HOT_LOCKERS | Staff |  |
| H_LUG | GF | 24 | -44 | HOT_LUGGAGE | Staff |  |
| H_ENG | GF | 40 | -66 | HOT_ENGINEER | Staff |  |
| H_PLANT | GF | 90 | -66 | HOT_PLANT | Staff |  |
| H_SVCEL_GF | GF | 0 | -42 | HOT_ELEV_SVC | Elevator | H_SVCEL_B1 |
| H_SA_GF | GF | -51 | -34 | HOT_STAIR_A | Stair | H_SA_B1 H_SA_F2 |
| H_SB_GF | GF | 51 | -34 | HOT_STAIR_B | Stair | H_SB_B1 H_SB_F2 |
| H_SA_B1 | B1 | -51 | -34 | HOT_STAIR_A | Stair | H_B1_SPW H_U_NC_A |
| H_SB_B1 | B1 | 51 | -34 | HOT_STAIR_B | Stair | H_B1_SPE H_U_NC_B |
| H_B1_SPW | B1 | -51 | -12 | HOT_U_SPINE | Staff | H_B1_SP0 H_LA_E |
| H_B1_SP0 | B1 | 0 | -5 | HOT_U_SPINE | Staff | H_B1_SPE H_GA_C H_B1_SPS |
| H_B1_SPE | B1 | 51 | -12 | HOT_U_SPINE | Staff |  |
| H_B1_SPS | B1 | -24 | -12 | HOT_U_SPINE | Staff | H_B1_ST |
| H_B1_ST | B1 | -24 | -28 | HOT_U_STORE | Staff |  |
| H_LA_E | B1 | -66 | -5 | HOT_M_LAUNDRY | Staff | H_LA_C |
| H_LA_C | B1 | -80 | -20 | HOT_M_LAUNDRY | Staff|Work | H_LA_N |
| H_LA_N | B1 | -90 | -42 | HOT_M_LAUNDRY | Staff|Work | H_U_NC_L |
| H_GA_C | B1 | 0 | 30 | HOT_U_GARAGE | Staff | H_GA_W |
| H_GA_W | B1 | -100 | 30 | HOT_U_GARAGE | Staff | H_GA_GATE |
| H_GA_GATE | B1 | -110 | 55 | HOT_U_GARAGE | Interact |  |
| H_U_NC_L | B1 | -90 | -52 | HOT_U_NCORR | Staff | H_U_NC_A H_GEN |
| H_U_NC_A | B1 | -51 | -52 | HOT_U_NCORR | Staff | H_U_NC_C |
| H_U_NC_C | B1 | 0 | -52 | HOT_U_NCORR | Staff | H_U_NC_B H_SVCEL_B1 |
| H_U_NC_B | B1 | 51 | -52 | HOT_U_NCORR | Staff | H_U_NC_E |
| H_U_NC_E | B1 | 90 | -52 | HOT_U_NCORR | Staff | H_WINE |
| H_GEN | B1 | -90 | -60 | HOT_U_GEN | Restricted |  |
| H_WINE | B1 | 90 | -62 | HOT_U_WINE | Staff |  |
| H_SVCEL_B1 | B1 | 0 | -42 | HOT_ELEV_SVC | Elevator |  |
| H_GL_W1 | F2 | -20 | 14 | HOT_GAL | Look | H_GL_N H_GL_NW |
| H_GL_E1 | F2 | 20 | 14 | HOT_GAL | Look | H_GL_N H_GL_NE |
| H_GL_N | F2 | 0 | 14 | HOT_GAL | Look | H_KH2_C |
| H_GL_NW | F2 | -46 | 14 | HOT_GAL |  | H_GL_W |
| H_GL_W | F2 | -46 | 60 | HOT_GAL | Look | H_BR_E |
| H_GL_NE | F2 | 46 | 14 | HOT_GAL |  | H_GL_E2 H_F2E |
| H_GL_E2 | F2 | 46 | 28 | HOT_GAL |  | H_GL_E H_CF_B |
| H_GL_E | F2 | 46 | 62 | HOT_GAL | Look | H_CF_A |
| H_BR_E | F2 | -60 | 60 | HOT_Q_BALLROOM |  | H_BR_C |
| H_BR_C | F2 | -85 | 45 | HOT_Q_BALLROOM | Dance | H_BR_D |
| H_BR_D | F2 | -80 | 16 | HOT_Q_BALLROOM |  | H_FOY |
| H_FOY | F2 | -88 | -5 | HOT_Q_FOYER | Idle | H_F2W H_PANTRY |
| H_PANTRY | F2 | -90 | -30 | HOT_Q_PANTRY | Staff |  |
| H_F2W | F2 | -45 | -5 | HOT_F2_WCORR |  | H_KH2_C H_F2W_S |
| H_F2W_S | F2 | -51 | -12 | HOT_F2_WCORR |  | H_SA_F2 |
| H_KH2_C | F2 | 0 | -5 | HOT_K_HALL2 | Idle | H_F2E H_EL2_F2 |
| H_F2E | F2 | 45 | -5 | HOT_F2_ECORR |  | H_BIZ_IN H_F2E_S |
| H_F2E_S | F2 | 51 | -12 | HOT_F2_ECORR |  | H_SB_F2 |
| H_BIZ_IN | F2 | 66 | -5 | HOT_P_BIZ |  | H_BIZ |
| H_BIZ | F2 | 90 | -20 | HOT_P_BIZ | Interact |  |
| H_CF_A | F2 | 85 | 72 | HOT_P_CONF_A | Sit |  |
| H_CF_B | F2 | 85 | 38 | HOT_P_CONF_B | Sit |  |
| H_EL2_F2 | F2 | 0 | -26 | HOT_ELEV_G2 | Elevator | H_EL2_F3 |
| H_SA_F2 | F2 | -51 | -34 | HOT_STAIR_A | Stair | H_SA_F3 |
| H_SB_F2 | F2 | 51 | -34 | HOT_STAIR_B | Stair | H_SB_F3 |
| H_EL2_F3 | F3 | 0 | -26 | HOT_ELEV_G2 | Elevator | H_C3_C H_EL2_F4 |
| H_SA_F3 | F3 | -51 | -34 | HOT_STAIR_A | Stair | H_C3_A H_SA_F4 |
| H_SB_F3 | F3 | 51 | -34 | HOT_STAIR_B | Stair | H_C3_B H_SB_F4 |
| H_C3_W | F3 | -105 | -15 | HOT_J_CORR3 |  | H_C3_65 H_R304_D H_R301_D |
| H_C3_65 | F3 | -65 | -15 | HOT_J_CORR3 |  | H_C3_A H_R306_D |
| H_C3_A | F3 | -51 | -15 | HOT_J_CORR3 |  | H_C3_25 |
| H_C3_25 | F3 | -25 | -15 | HOT_J_CORR3 |  | H_C3_C H_R308_D |
| H_C3_C | F3 | 0 | -15 | HOT_J_CORR3 | Idle | H_C3_15 |
| H_C3_15 | F3 | 15 | -15 | HOT_J_CORR3 |  | H_C3_B H_R310_D |
| H_C3_B | F3 | 51 | -15 | HOT_J_CORR3 |  | H_C3_95 |
| H_C3_95 | F3 | 95 | -15 | HOT_J_CORR3 |  | H_R314_D H_R317_D |
| H_R301_D | F3 | -105 | -26 | HOT_H_301 |  | H_R301_I |
| H_R301_I | F3 | -109 | -32 | HOT_H_301 | Idle |  |
| H_R304_D | F3 | -105 | -4 | HOT_H_304 |  | H_R304_I |
| H_R304_I | F3 | -109 | 2 | HOT_H_304 | Idle |  |
| H_R306_D | F3 | -65 | -4 | HOT_H_306 |  | H_R306_I |
| H_R306_I | F3 | -69 | 2 | HOT_H_306 | Idle |  |
| H_R308_D | F3 | -25 | -4 | HOT_H_308 |  | H_R308_I |
| H_R308_I | F3 | -29 | 2 | HOT_H_308 | Idle |  |
| H_R310_D | F3 | 15 | -4 | HOT_H_310 |  | H_R310_I |
| H_R310_I | F3 | 11 | 2 | HOT_H_310 | Idle |  |
| H_R314_D | F3 | 95 | -4 | HOT_H_314 |  | H_R314_I |
| H_R314_I | F3 | 91 | 2 | HOT_H_314 | Idle |  |
| H_R317_D | F3 | 95 | -26 | HOT_H_317 |  | H_R317_I |
| H_R317_I | F3 | 91 | -32 | HOT_H_317 | Idle |  |
| H_EL2_F4 | F4 | 0 | -26 | HOT_ELEV_G2 | Elevator | H_C4_C |
| H_SA_F4 | F4 | -51 | -34 | HOT_STAIR_A | Stair | H_C4_A |
| H_SB_F4 | F4 | 51 | -34 | HOT_STAIR_B | Stair | H_C4_B |
| H_C4_SW | F4 | -75 | -15 | HOT_J_CORR4 |  | H_C4_65 H_SW_C |
| H_C4_65 | F4 | -65 | -15 | HOT_J_CORR4 |  | H_C4_A H_R402_D |
| H_C4_A | F4 | -51 | -15 | HOT_J_CORR4 |  | H_C4_25 |
| H_C4_25 | F4 | -25 | -15 | HOT_J_CORR4 |  | H_C4_C |
| H_C4_C | F4 | 0 | -15 | HOT_J_CORR4 | Idle | H_C4_15 |
| H_C4_15 | F4 | 15 | -15 | HOT_J_CORR4 |  | H_C4_B |
| H_C4_B | F4 | 51 | -15 | HOT_J_CORR4 |  | H_C4_75 |
| H_C4_75 | F4 | 75 | -15 | HOT_J_CORR4 |  | H_SE_C H_R410_D |
| H_R402_D | F4 | -65 | -4 | HOT_H_402 |  | H_R402_I |
| H_R402_I | F4 | -69 | 2 | HOT_H_402 | Idle |  |
| H_R410_D | F4 | 75 | -26 | HOT_H_410 |  | H_R410_I |
| H_R410_I | F4 | 71 | -32 | HOT_H_410 | Idle |  |
| H_SW_C | F4 | -100 | -15 | HOT_I_SUITE_W | Idle | H_SW_LIV H_SW_BED |
| H_SW_LIV | F4 | -100 | -3 | HOT_I_SUITE_W | Sit |  |
| H_SW_BED | F4 | -100 | -30 | HOT_I_SUITE_W | Idle |  |
| H_SE_C | F4 | 100 | -15 | HOT_I_SUITE_E | Idle | H_SE_LIV H_SE_BED |
| H_SE_LIV | F4 | 100 | -3 | HOT_I_SUITE_E | Sit |  |
| H_SE_BED | F4 | 100 | -30 | HOT_I_SUITE_E | Idle |  |
| H_KH2_E | F2 | 25 | -14 | HOT_K_HALL2 | Staff | H_KH2_C H_NE2 |
| H_NE2 | F2 | 25 | -26 | HOT_NOOKE2 | Staff | H_KH2_E H_NE2B |
| H_NE2B | F2 | 31.5 | -28 | HOT_NOOKE2 | Staff | H_NE2 H_AV |
| H_AV | F2 | 31.5 | -40 | HOT_AV | Staff|Work | H_NE2B |
| H_C3_31 | F3 | 31.5 | -15 | HOT_J_CORR3 |  | H_C3_15 H_C3_B H_NE3 |
| H_NE3 | F3 | 31.5 | -26 | HOT_NOOKE3 | Idle | H_C3_31 H_CH3 |
| H_CH3 | F3 | 31.5 | -40 | HOT_CHUTE3 | Staff|Work | H_NE3 |
| H_C4_31 | F4 | 31.5 | -15 | HOT_J_CORR4 |  | H_C4_15 H_C4_B H_NE4 |
| H_NE4 | F4 | 31.5 | -26 | HOT_NOOKE4 | Idle | H_C4_31 H_CH4 |
| H_CH4 | F4 | 31.5 | -40 | HOT_CHUTE4 | Staff|Work | H_NE4 |
| H_C4_W31 | F4 | -31.5 | -15 | HOT_J_CORR4 |  | H_C4_25 H_C4_A H_NW4 |
| H_NW4 | F4 | -31.5 | -26 | HOT_NOOKW4 | Staff | H_C4_W31 H_HK4 |
| H_HK4 | F4 | -31.5 | -40 | HOT_O_HK4 | Staff|Work | H_NW4 |

Total waypoints: 173

## Routes

| RouteID | Name | Length (wps) | Sequence |
|---|---|---|---|
| R_H01 | Arrival - Check-in - Room 310 | 25 | H_LB_S H_LB_SW H_LB_W H_LB_NW H_KH_W H_KH_C H_EL2_GF H_EL2_F2 H_EL2_F3 H_C3_C H_C3_15 H_R310_D H_R310_I H_R310_D H_C3_15 H_C3_C H_EL2_F3 H_EL2_F2 H_EL2_GF H_KH_C H_KH_W H_LB_NW H_LB_W H_LB_SW H_LB_S |
| R_H02 | Dinner at THE GILDED FORK | 13 | H_LB_S H_LB_SW H_LB_W H_RS_E H_RS_M H_RS_W H_RS_TER H_RS_W H_RS_M H_RS_E H_LB_W H_LB_SW H_LB_S |
| R_H03 | Pool and Spa Afternoon | 27 | H_LB_S H_LB_SE H_LB_E H_PL_W H_PL_SW H_PL_S H_PL_SE H_PL_E H_PL_NE H_PL_N H_PL_NW H_PL_DOOR H_SP_PL H_SP_L H_SP_IN H_SP_C H_SP_SAUNA H_SP_C H_SP_IN H_SP_L H_KH_E H_KH_C H_KH_W H_LB_NW H_LB_W H_LB_SW H_LB_S |
| R_H04 | Grand Stair Promenade & Ballroom | 15 | H_LB_S H_LB_FOOT H_GL_W1 H_GL_NW H_GL_W H_BR_E H_BR_C H_BR_D H_FOY H_F2W H_KH2_C H_GL_N H_GL_E1 H_LB_FOOT H_LB_S |
| R_H05 | Conference Attendee | 17 | H_KH2_C H_F2E H_GL_NE H_GL_E2 H_CF_B H_GL_E2 H_GL_E H_CF_A H_GL_E H_GL_E2 H_GL_NE H_F2E H_BIZ_IN H_BIZ H_BIZ_IN H_F2E H_KH2_C |
| R_H06 | Guest Floor 3 Stroll | 39 | H_C3_C H_C3_25 H_C3_A H_C3_65 H_C3_W H_R304_D H_R304_I H_R304_D H_C3_W H_R301_D H_R301_I H_R301_D H_C3_W H_C3_65 H_R306_D H_R306_I H_R306_D H_C3_65 H_C3_A H_C3_25 H_R308_D H_R308_I H_R308_D H_C3_25 H_C3_C H_C3_15 H_C3_B H_C3_95 H_R314_D H_R314_I H_R314_D H_C3_95 H_R317_D H_R317_I H_R317_D H_C3_95 H_C3_B H_C3_15 H_C3_C |
| R_H07 | Suite VIP (F4) | 33 | H_EL2_F4 H_C4_C H_C4_25 H_C4_A H_C4_65 H_C4_SW H_SW_C H_SW_LIV H_SW_C H_SW_BED H_SW_C H_C4_SW H_C4_65 H_R402_D H_R402_I H_R402_D H_C4_65 H_C4_A H_C4_25 H_C4_C H_C4_15 H_C4_B H_C4_75 H_SE_C H_SE_LIV H_SE_C H_SE_BED H_SE_C H_C4_75 H_C4_B H_C4_15 H_C4_C H_EL2_F4 |
| R_H08 | Housekeeping Round (HOUSEKEEPER role) | 22 | H_SVCEL_GF H_NC_C H_NC_HK H_HK H_NC_HK H_NC_SEC H_NC_A H_SA_GF H_SA_B1 H_U_NC_A H_U_NC_L H_LA_N H_LA_C H_LA_E H_B1_SPW H_SA_B1 H_SA_GF H_NC_A H_NC_SEC H_NC_HK H_NC_C H_SVCEL_GF |
| R_H09 | Kitchen Service (CHEF/WAITER role) | 18 | H_KT_C H_KT_W H_KT_KW H_KT_KIN H_RS_KIN H_RS_W H_RS_M H_RS_KOUT H_KT_KOUT H_KT_C H_KT_N H_NC_K H_NC_W H_RCV H_NC_W H_NC_K H_KT_N H_KT_C |
| R_H10 | Security Patrol (GUARD role) | 18 | H_SEC H_NC_SEC H_NC_A H_SA_GF H_SCW H_KH_W H_KH_C H_KH_E H_SP_L H_SP_ST H_SB_GF H_NC_B H_NC_ENG H_NC_LUG H_NC_C H_NC_HK H_NC_SEC H_SEC |
| R_H11 | Housekeeping Upper Service (chutes + AV) | 43 | H_EL2_F4 H_C4_C H_C4_15 H_C4_31 H_NE4 H_CH4 H_NE4 H_C4_31 H_C4_15 H_C4_C H_C4_25 H_C4_W31 H_NW4 H_HK4 H_NW4 H_C4_W31 H_C4_25 H_C4_C H_EL2_F4 H_EL2_F3 H_C3_C H_C3_15 H_C3_31 H_NE3 H_CH3 H_NE3 H_C3_31 H_C3_15 H_C3_C H_EL2_F3 H_EL2_F2 H_KH2_C H_KH2_E H_NE2 H_NE2B H_AV H_NE2B H_NE2 H_KH2_E H_KH2_C H_EL2_F2 H_EL2_F3 H_EL2_F4 |
