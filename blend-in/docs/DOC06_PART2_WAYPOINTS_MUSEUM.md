# DOC06 NPC & Pathfinding - Part 2: Waypoint Graph & Routes - THE MUSEUM

Status: **Specified** (generated; every edge checked by validate.py: stays inside rooms, crosses walls only through doors with 0.9-stud margin, keeps 1-stud NPC radius from colliding objects; cross-floor edges only via links). Not implemented, not tested.

Links are bidirectional unless prefixed with `>`. Floor Y: EXT=0, B1=-16, GF=0, UF=24.


| WPID | Floor | X | Z | Room | Tags | Links |
|---|---|---|---|---|---|---|
| U_VEST | GF | 0 | 106 | MUS_B_LOBBY | Idle|Look | U_LB_SW U_LB_SE |
| U_LB_SW | GF | -14 | 104 | MUS_B_LOBBY | Idle | U_VEST U_LB_W U_GS_WF U_GF_C |
| U_LB_SE | GF | 14 | 104 | MUS_B_LOBBY | Idle | U_VEST U_LB_E U_GS_EF U_CF_C |
| U_LB_W | GF | -14 | 85 | MUS_B_LOBBY | Look | U_LB_SW U_LB_NW |
| U_LB_E | GF | 14 | 85 | MUS_B_LOBBY | Look | U_LB_SE U_LB_NE |
| U_LB_NW | GF | -14 | 64 | MUS_B_LOBBY | Idle | U_LB_W U_LB_CW |
| U_LB_NE | GF | 14 | 64 | MUS_B_LOBBY | Idle | U_LB_E U_LB_CE |
| U_LB_CW | GF | -14 | 46 | MUS_B_LOBBY | Idle | U_LB_NW U_LB_C U_LB_ARCW |
| U_LB_CE | GF | 14 | 46 | MUS_B_LOBBY | Idle | U_LB_NE U_LB_C U_LB_ARCE |
| U_LB_C | GF | 0 | 46 | MUS_B_LOBBY | Idle|Look | U_LB_CW U_LB_CE U_SC_S |
| U_LB_ARCW | GF | -44 | 46 | MUS_B_LOBBY | Idle | U_LB_CW U_DN_E |
| U_LB_ARCE | GF | 44 | 46 | MUS_B_LOBBY | Idle | U_LB_CE U_AN_ARCH |
| U_GS_WF | GF | -26 | 99 | MUS_B_LOBBY | Stair | U_LB_SW U_GS_WT |
| U_GS_EF | GF | 26 | 99 | MUS_B_LOBBY | Stair | U_LB_SE U_GS_ET |
| U_GF_C | GF | -40 | 104 | MUS_I_GIFT | Browse | U_LB_SW U_GF_W U_GF_S |
| U_GF_W | GF | -44 | 90 | MUS_I_GIFT | Browse | U_GF_C U_GF_S U_DN_GE |
| U_GF_S | GF | -40 | 78 | MUS_I_GIFT | Browse | U_GF_C U_GF_W |
| U_CF_C | GF | 40 | 104 | MUS_J_CAFE | Idle | U_LB_SE U_CF_Q |
| U_CF_Q | GF | 42 | 96 | MUS_J_CAFE | Queue|Order | U_CF_C U_CF_SEAT |
| U_CF_SEAT | GF | 42 | 75 | MUS_J_CAFE | Sit|Eat | U_CF_Q |
| U_DN_E | GF | -56 | 50 | MUS_D_DINO | Idle | U_LB_ARCW U_DN_MID |
| U_DN_MID | GF | -75 | 55 | MUS_D_DINO | Look | U_DN_E U_DN_SE U_DN_N |
| U_DN_SE | GF | -75 | 82 | MUS_D_DINO | Look | U_DN_MID U_DN_GE U_DN_S |
| U_DN_GE | GF | -56 | 90 | MUS_D_DINO | Idle | U_GF_W U_DN_SE |
| U_DN_S | GF | -100 | 82 | MUS_D_DINO | Look | U_DN_SE U_DN_DIG |
| U_DN_DIG | GF | -120 | 78 | MUS_D_DINO | Look|Work | U_DN_S U_DN_SW |
| U_DN_SW | GF | -120 | 58 | MUS_D_DINO | Look | U_DN_DIG U_DN_W |
| U_DN_W | GF | -140 | 58 | MUS_D_DINO | Look | U_DN_SW U_DN_NW U_DN_EXIT |
| U_DN_NW | GF | -140 | 30 | MUS_D_DINO | Look | U_DN_W U_DN_EXIT U_DN_NWS |
| U_DN_EXIT | GF | -146 | 40 | MUS_D_DINO | Exit | U_DN_W U_DN_NW |
| U_DN_N | GF | -80 | 42 | MUS_D_DINO | Look | U_DN_MID U_DN_RAPN |
| U_DN_RAPN | GF | -95 | 22 | MUS_D_DINO | Look | U_DN_N U_DN_RAPW U_DN_RAPNE |
| U_DN_RAPNE | GF | -65 | 22 | MUS_D_DINO | Idle | U_DN_RAPN U_DN_RAPE |
| U_DN_RAPE | GF | -65 | 5 | MUS_D_DINO | Look | U_DN_RAPNE U_SC_W |
| U_DN_RAPW | GF | -97 | -2 | MUS_D_DINO | Look | U_DN_RAPN U_DN_SPINE |
| U_DN_SPINE | GF | -100 | -25 | MUS_D_DINO | Idle | U_DN_RAPW U_DN_NWS U_SPN_DN |
| U_DN_NWS | GF | -140 | -20 | MUS_D_DINO | Look | U_DN_SPINE U_DN_NW |
| U_SC_S | GF | 0 | 30 | MUS_H_SCIENCE | Look | U_LB_C U_SC_W U_SC_E |
| U_SC_W | GF | -30 | 5 | MUS_H_SCIENCE | Look|Work | U_SC_S U_SC_N U_SC_NW U_DN_RAPE |
| U_SC_E | GF | 30 | 5 | MUS_H_SCIENCE | Look|Work | U_SC_S U_SC_N U_SC_NE2 U_SP_W |
| U_SC_N | GF | 0 | -22 | MUS_H_SCIENCE | Look | U_SC_W U_SC_E U_SC_NG U_SC_NF |
| U_SC_NW | GF | -41 | -24 | MUS_H_SCIENCE | Idle | U_SC_W U_SW_GF |
| U_SC_NE2 | GF | 41 | -24 | MUS_H_SCIENCE | Idle | U_SC_E U_SE_GF |
| U_SC_NG | GF | -16 | -24 | MUS_H_SCIENCE | Staff | U_SC_N U_GD_C |
| U_SC_NF | GF | 16 | -24 | MUS_H_SCIENCE | Staff | U_SC_N U_FA_C |
| U_GD_C | GF | -16 | -36 | MUS_GUARD | Staff|Idle | U_SC_NG U_GD_N |
| U_GD_N | GF | -16 | -52 | MUS_GUARD | Staff | U_GD_C U_NS_GD |
| U_FA_C | GF | 16 | -36 | MUS_FIRSTAID | Staff|Idle | U_SC_NF U_FA_N |
| U_FA_N | GF | 16 | -52 | MUS_FIRSTAID | Staff | U_FA_C U_NS_FA |
| U_SW_GF | GF | -41 | -44 | MUS_STAIR_W | Stair | U_SC_NW U_NS_W U_SW_GFW U_SW_B1 U_SW_UF |
| U_SW_GFW | GF | -46 | -34 | MUS_STAIR_W | Stair | U_SW_GF U_SPN_E |
| U_SE_GF | GF | 41 | -44 | MUS_STAIR_E | Stair | U_SC_NE2 U_NS_E U_SP_STW U_SE_B1 U_SE_UF |
| U_NS_W | GF | -41 | -64 | MUS_N_STAFF | Staff | U_SW_GF U_NS_LK |
| U_NS_LK | GF | -30 | -64 | MUS_N_STAFF | Staff | U_NS_W U_NS_GD U_LK_N |
| U_NS_GD | GF | -16 | -64 | MUS_N_STAFF | Staff | U_NS_LK U_GD_N U_NS_C |
| U_NS_C | GF | 0 | -64 | MUS_N_STAFF | Staff | U_NS_GD U_NS_FA U_FR_GF |
| U_NS_FA | GF | 16 | -64 | MUS_N_STAFF | Staff | U_NS_C U_FA_N U_NS_EL |
| U_NS_EL | GF | 30 | -64 | MUS_N_STAFF | Staff | U_NS_FA U_NS_E U_EL_N |
| U_NS_E | GF | 41 | -64 | MUS_N_STAFF | Staff | U_NS_EL U_SE_GF |
| U_FR_GF | GF | 0 | -78 | MUS_FREIGHT | Elevator | U_NS_C U_FR_B1 U_FR_UF |
| U_LK_N | GF | -30 | -74 | MUS_LOCKERS | Staff | U_NS_LK U_LK_S |
| U_LK_S | GF | -30 | -98 | MUS_LOCKERS | Staff | U_LK_N U_LK_UNIF U_SV_LK |
| U_LK_UNIF | GF | -14 | -96 | MUS_LOCKERS | Staff|Work | U_LK_S |
| U_EL_N | GF | 30 | -74 | MUS_ELECTRICAL | Staff | U_NS_EL U_EL_S |
| U_EL_S | GF | 30 | -98 | MUS_ELECTRICAL | Staff | U_EL_N U_EL_BRK U_SV_EL |
| U_EL_BRK | GF | 42 | -96 | MUS_ELECTRICAL | Staff|Work | U_EL_S |
| U_SV_W | GF | -46 | -106 | MUS_N_SVC | Staff | U_SV_LK U_RS_S |
| U_SV_LK | GF | -30 | -106 | MUS_N_SVC | Staff | U_SV_W U_LK_S U_SV_EL |
| U_SV_EL | GF | 30 | -106 | MUS_N_SVC | Staff | U_SV_LK U_EL_S U_SV_SP |
| U_SV_SP | GF | 100 | -106 | MUS_N_SVC | Staff | U_SV_EL U_SP_STAFF U_SV_EX |
| U_SV_EX | GF | 146 | -106 | MUS_N_SVC | Exit | U_SV_SP |
| U_SP_STAFF | GF | 100 | -96 | MUS_F_SPACE | Staff | U_SV_SP U_SP_MID |
| U_SP_MID | GF | 95 | -70 | MUS_F_SPACE | Look | U_SP_STAFF U_SP_NW U_SP_MODE |
| U_SP_NW | GF | 60 | -60 | MUS_F_SPACE | Look | U_SP_MID U_SP_C U_SP_STW |
| U_SP_STW | GF | 56 | -44 | MUS_F_SPACE | Idle | U_SE_GF U_SP_NW U_SP_C |
| U_SP_C | GF | 75 | -30 | MUS_F_SPACE | Look|Work | U_SP_NW U_SP_STW U_SP_W |
| U_SP_W | GF | 60 | -10 | MUS_F_SPACE | Idle | U_SC_E U_SP_C U_SP_S |
| U_SP_S | GF | 100 | 0 | MUS_F_SPACE | Look | U_SP_W U_SP_E U_AN_S |
| U_SP_E | GF | 141 | -10 | MUS_F_SPACE | Look | U_SP_S U_SP_NE |
| U_SP_NE | GF | 141 | -65 | MUS_F_SPACE | Look | U_SP_E U_SP_MODE |
| U_SP_MODE | GF | 110 | -62 | MUS_F_SPACE | Idle | U_SP_NE U_SP_MID U_SP_MOD |
| U_SP_MOD | GF | 125 | -45 | MUS_F_SPACE | Inside|Look | U_SP_MODE |
| U_AN_S | GF | 100 | 20 | MUS_E_ANCIENT | Look | U_SP_S U_AN_C |
| U_AN_ARCH | GF | 56 | 50 | MUS_E_ANCIENT | Idle | U_LB_ARCE U_AN_C |
| U_AN_C | GF | 100 | 50 | MUS_E_ANCIENT | Look | U_AN_S U_AN_ARCH U_AN_GATE U_AN_EXIT |
| U_AN_GATE | GF | 100 | 80 | MUS_E_ANCIENT | Look | U_AN_C U_AN_SARC U_AN_STONE |
| U_AN_SARC | GF | 82 | 100 | MUS_E_ANCIENT | Look | U_AN_GATE |
| U_AN_STONE | GF | 125 | 80 | MUS_E_ANCIENT | Look|Work | U_AN_GATE |
| U_AN_EXIT | GF | 144 | 62 | MUS_E_ANCIENT | Exit | U_AN_C |
| U_SPN_E | GF | -56 | -34 | MUS_SPINE | Staff | U_SW_GFW U_SPN_RS |
| U_SPN_RS | GF | -70 | -34 | MUS_SPINE | Staff | U_SPN_E U_SPN_DN U_RS_N |
| U_SPN_DN | GF | -100 | -34 | MUS_SPINE | Staff | U_SPN_RS U_SPN_LD U_DN_SPINE |
| U_SPN_LD | GF | -120 | -34 | MUS_SPINE | Staff | U_SPN_DN U_LD_N |
| U_RS_N | GF | -70 | -44 | MUS_L_RESTORE | Staff | U_SPN_RS U_RS_EASEL U_RS_C |
| U_RS_EASEL | GF | -70 | -54 | MUS_L_RESTORE | Staff|Work | U_RS_N |
| U_RS_C | GF | -80 | -75 | MUS_L_RESTORE | Staff | U_RS_N U_RS_SE U_LD_E |
| U_RS_SE | GF | -56 | -80 | MUS_L_RESTORE | Staff|Work | U_RS_C U_RS_S |
| U_RS_S | GF | -56 | -106 | MUS_L_RESTORE | Staff | U_RS_SE U_SV_W |
| U_LD_N | GF | -120 | -44 | MUS_K_LOAD | Staff | U_SPN_LD U_LD_C |
| U_LD_E | GF | -100 | -75 | MUS_K_LOAD | Staff | U_RS_C U_LD_C |
| U_LD_C | GF | -120 | -75 | MUS_K_LOAD | Staff|Work | U_LD_N U_LD_E U_LD_S |
| U_LD_S | GF | -120 | -104 | MUS_K_LOAD | Staff|Exit | U_LD_C U_LD_KP |
| U_LD_KP | GF | -106 | -104 | MUS_K_LOAD | Staff|Work | U_LD_S |
| U_SW_B1 | B1 | -41 | -44 | MUS_STAIR_W | Stair | U_SW_GF U_B1_SW U_RD_W |
| U_SE_B1 | B1 | 41 | -44 | MUS_STAIR_E | Stair | U_SE_GF U_B1_SE U_RD_E |
| U_FR_B1 | B1 | 0 | -78 | MUS_FREIGHT | Elevator | U_FR_GF U_FR_UF U_B1_C U_AR_S |
| U_RD_W | B1 | -26 | -44 | MUS_O_READING | Idle|Read | U_SW_B1 U_RD_C |
| U_RD_E | B1 | 26 | -44 | MUS_O_READING | Idle|Read | U_SE_B1 U_RD_C |
| U_RD_C | B1 | 0 | -50 | MUS_O_READING | Idle | U_RD_W U_RD_E U_B1_C |
| U_B1_SW | B1 | -41 | -64 | MUS_B1_CORR | Staff | U_SW_B1 U_B1_AW |
| U_B1_AW | B1 | -30 | -64 | MUS_B1_CORR | Staff | U_B1_SW U_B1_C U_AR_W U_B1_PUMP |
| U_B1_C | B1 | 0 | -64 | MUS_B1_CORR | Staff | U_B1_AW U_B1_AE U_RD_C U_FR_B1 |
| U_B1_AE | B1 | 30 | -64 | MUS_B1_CORR | Staff | U_B1_C U_B1_SE U_AR_E |
| U_B1_SE | B1 | 41 | -64 | MUS_B1_CORR | Staff | U_B1_AE U_SE_B1 |
| U_B1_PUMP | B1 | -70 | -64 | MUS_B1_CORR | Staff | U_B1_AW U_PM_C U_B1_DEEP |
| U_B1_DEEP | B1 | -100 | -64 | MUS_B1_CORR | Staff | U_B1_PUMP U_DP_N U_B1_COLD |
| U_B1_COLD | B1 | -120 | -64 | MUS_B1_CORR | Staff | U_B1_DEEP U_CV_C |
| U_PM_C | B1 | -70 | -54 | MUS_PUMP | Staff|Work | U_B1_PUMP |
| U_CV_C | B1 | -120 | -48 | MUS_O_COLD | Staff|Look | U_B1_COLD |
| U_DP_N | B1 | -100 | -74 | MUS_K_DEEP | Staff | U_B1_DEEP U_DP_C |
| U_DP_C | B1 | -100 | -88 | MUS_K_DEEP | Staff|Look | U_DP_N U_DP_E U_DP_W |
| U_DP_E | B1 | -56 | -90 | MUS_K_DEEP | Staff | U_DP_C U_AR_WD |
| U_DP_W | B1 | -140 | -85 | MUS_K_DEEP | Staff|Look | U_DP_C |
| U_AR_W | B1 | -30 | -74 | MUS_O_ARCHIVE | Staff | U_B1_AW U_AR_WA |
| U_AR_WA | B1 | -33.5 | -80 | MUS_O_ARCHIVE | Staff|Work | U_AR_W U_AR_WS |
| U_AR_WS | B1 | -33.5 | -104 | MUS_O_ARCHIVE | Staff | U_AR_WA U_AR_S U_AR_WE |
| U_AR_WE | B1 | -47 | -102 | MUS_O_ARCHIVE | Staff | U_AR_WS U_AR_WD |
| U_AR_WD | B1 | -47 | -90 | MUS_O_ARCHIVE | Staff | U_AR_WE U_DP_E |
| U_AR_S | B1 | 0 | -100 | MUS_O_ARCHIVE | Staff|Work | U_AR_WS U_AR_ES U_FR_B1 |
| U_AR_ES | B1 | 33.5 | -104 | MUS_O_ARCHIVE | Staff | U_AR_S U_AR_EA |
| U_AR_EA | B1 | 33.5 | -80 | MUS_O_ARCHIVE | Staff|Work | U_AR_ES U_AR_E |
| U_AR_E | B1 | 30 | -74 | MUS_O_ARCHIVE | Staff | U_AR_EA U_B1_AE |
| U_GS_WT | UF | -26 | 57 | MUS_UF_MEZZ | Stair | U_GS_WF U_MZ_W |
| U_GS_ET | UF | 26 | 57 | MUS_UF_MEZZ | Stair | U_GS_EF U_MZ_E |
| U_MZ_W | UF | -40 | 50 | MUS_UF_MEZZ | Look | U_GS_WT U_MZ_C U_BL_S |
| U_MZ_C | UF | 0 | 50 | MUS_UF_MEZZ | Look|Idle | U_MZ_W U_MZ_E U_VT_S |
| U_MZ_E | UF | 40 | 50 | MUS_UF_MEZZ | Look | U_GS_ET U_MZ_C U_GA_W |
| U_BL_S | UF | -57 | 50 | MUS_D_BALC | Look | U_MZ_W U_BL_N U_BL_MID |
| U_BL_N | UF | -57 | -20 | MUS_D_BALC | Look | U_BL_S |
| U_BL_MID | UF | -57 | 95 | MUS_D_BALC | Look | U_BL_S |
| U_GA_W | UF | 56 | 50 | MUS_G_ART | Idle | U_MZ_E U_GA_C U_GA_SW |
| U_GA_C | UF | 75 | 50 | MUS_G_ART | Look | U_GA_W U_GA_MID U_GA_NW |
| U_GA_NW | UF | 75 | 25 | MUS_G_ART | Look | U_GA_C U_GA_NE |
| U_GA_MID | UF | 100 | 60 | MUS_G_ART | Look | U_GA_C U_GA_E |
| U_GA_E | UF | 125 | 60 | MUS_G_ART | Look | U_GA_MID U_GA_NE U_GA_SE |
| U_GA_NE | UF | 125 | 25 | MUS_G_ART | Look | U_GA_E U_GA_NW |
| U_GA_SE | UF | 125 | 95 | MUS_G_ART | Look | U_GA_E U_GA_SW |
| U_GA_SW | UF | 65 | 95 | MUS_G_ART | Look | U_GA_SE U_GA_W |
| U_VT_S | UF | 0 | 32 | MUS_P_VAULT | Look | U_MZ_C U_VT_W U_VT_E |
| U_VT_W | UF | -20 | 0 | MUS_P_VAULT | Look | U_VT_S U_VT_N |
| U_VT_E | UF | 20 | 0 | MUS_P_VAULT | Look | U_VT_S U_VT_N |
| U_VT_N | UF | 0 | -14 | MUS_P_VAULT | Staff | U_VT_W U_VT_E U_US_C |
| U_US_C | UF | 0 | -25 | MUS_UF_STAFF | Staff | U_VT_N U_US_SEC U_US_CUR |
| U_US_SEC | UF | -16 | -25 | MUS_UF_STAFF | Staff | U_US_C U_US_W U_SEC_C |
| U_US_W | UF | -41 | -25 | MUS_UF_STAFF | Staff | U_US_SEC U_SW_UF |
| U_US_CUR | UF | 16 | -25 | MUS_UF_STAFF | Staff | U_US_C U_US_E U_CUR_C |
| U_US_E | UF | 41 | -25 | MUS_UF_STAFF | Staff | U_US_CUR U_SE_UF |
| U_SW_UF | UF | -41 | -44 | MUS_STAIR_W | Stair | U_SW_GF U_US_W U_NC_W |
| U_SE_UF | UF | 41 | -44 | MUS_STAIR_E | Stair | U_SE_GF U_US_E U_NC_E |
| U_SEC_C | UF | -16 | -38 | MUS_M_SEC | Staff | U_US_SEC U_SEC_W |
| U_SEC_W | UF | -28 | -44 | MUS_M_SEC | Staff|Work | U_SEC_C U_SEC_SW |
| U_SEC_SW | UF | -28 | -56 | MUS_M_SEC | Staff | U_SEC_W U_SEC_N |
| U_SEC_N | UF | -16 | -56 | MUS_M_SEC | Staff | U_SEC_SW U_NC_SEC |
| U_CUR_C | UF | 16 | -38 | MUS_CURATOR | Staff|Work | U_US_CUR |
| U_NC_W | UF | -41 | -64 | MUS_UF_NCORR | Staff | U_SW_UF U_NC_OF |
| U_NC_OF | UF | -30 | -64 | MUS_UF_NCORR | Staff | U_NC_W U_NC_SEC U_OF_N |
| U_NC_SEC | UF | -16 | -64 | MUS_UF_NCORR | Staff | U_NC_OF U_SEC_N U_NC_C |
| U_NC_C | UF | 0 | -64 | MUS_UF_NCORR | Staff | U_NC_SEC U_NC_SV U_FR_UF |
| U_NC_SV | UF | 30 | -64 | MUS_UF_NCORR | Staff | U_NC_C U_NC_E U_SV_N |
| U_NC_E | UF | 41 | -64 | MUS_UF_NCORR | Staff | U_NC_SV U_SE_UF |
| U_FR_UF | UF | 0 | -78 | MUS_FREIGHT | Elevator | U_FR_GF U_FR_B1 U_NC_C |
| U_OF_N | UF | -30 | -74 | MUS_OFFICES | Staff | U_NC_OF U_OF_W |
| U_OF_W | UF | -45 | -80 | MUS_OFFICES | Staff|Work | U_OF_N |
| U_SV_N | UF | 30 | -74 | MUS_SERVER | Staff | U_NC_SV U_SV_C |
| U_SV_C | UF | 30 | -92 | MUS_SERVER | Staff|Work | U_SV_N |

Total waypoints: 175

## Routes

| RouteID | Name | Length (wps) | Sequence |
|---|---|---|---|
| R_U01 | Family Dino Tour | 24 | U_VEST U_LB_SW U_LB_W U_LB_NW U_LB_CW U_LB_ARCW U_DN_E U_DN_MID U_DN_SE U_DN_S U_DN_DIG U_DN_SW U_DN_W U_DN_NW U_DN_W U_DN_SW U_DN_DIG U_DN_S U_DN_SE U_DN_GE U_GF_W U_GF_C U_LB_SW U_VEST |
| R_U02 | Science Kid Loop | 7 | U_LB_C U_SC_S U_SC_W U_SC_N U_SC_E U_SC_S U_LB_C |
| R_U03 | Space Fan | 15 | U_LB_C U_SC_S U_SC_E U_SP_W U_SP_C U_SP_NW U_SP_MID U_SP_MODE U_SP_NE U_SP_E U_SP_S U_SP_W U_SC_E U_SC_S U_LB_C |
| R_U04 | Ancient World Walk | 17 | U_LB_CE U_LB_ARCE U_AN_ARCH U_AN_C U_AN_GATE U_AN_SARC U_AN_GATE U_AN_STONE U_AN_GATE U_AN_C U_AN_S U_SP_S U_SP_W U_SC_E U_SC_S U_LB_C U_LB_CE |
| R_U05 | Art Lover Upstairs | 16 | U_LB_SE U_GS_EF U_GS_ET U_MZ_E U_GA_W U_GA_C U_GA_NW U_GA_NE U_GA_E U_GA_SE U_GA_SW U_GA_W U_MZ_E U_GS_ET U_GS_EF U_LB_SE |
| R_U06 | Balcony Overlook | 17 | U_LB_SW U_GS_WF U_GS_WT U_MZ_W U_BL_S U_BL_N U_BL_S U_BL_MID U_BL_S U_MZ_W U_MZ_C U_VT_S U_MZ_C U_MZ_W U_GS_WT U_GS_WF U_LB_SW |
| R_U07 | Gift and Cafe Visitor | 16 | U_VEST U_LB_SW U_GF_C U_GF_S U_GF_W U_GF_C U_LB_SW U_VEST U_LB_SE U_CF_C U_CF_Q U_CF_SEAT U_CF_Q U_CF_C U_LB_SE U_VEST |
| R_U08 | Guard Patrol | 24 | U_GD_C U_SC_NG U_SC_N U_SC_W U_DN_RAPE U_DN_RAPNE U_DN_RAPN U_DN_N U_DN_MID U_DN_E U_LB_ARCW U_LB_CW U_LB_C U_LB_CE U_LB_ARCE U_AN_ARCH U_AN_C U_AN_S U_SP_S U_SP_W U_SC_E U_SC_N U_SC_NG U_GD_C |
| R_U09 | Conservator Shift | 29 | U_LK_S U_LK_N U_NS_LK U_NS_W U_SW_GF U_SW_GFW U_SPN_E U_SPN_RS U_RS_N U_RS_EASEL U_RS_N U_RS_C U_LD_E U_LD_C U_LD_S U_LD_KP U_LD_S U_LD_C U_LD_N U_SPN_LD U_SPN_DN U_SPN_RS U_SPN_E U_SW_GFW U_SW_GF U_NS_W U_NS_LK U_LK_N U_LK_S |
| R_U10 | Archivist Basement Round | 29 | U_FR_B1 U_B1_C U_B1_AW U_AR_W U_AR_WA U_AR_WS U_AR_S U_AR_ES U_AR_EA U_AR_E U_B1_AE U_B1_C U_RD_C U_RD_W U_SW_B1 U_B1_SW U_B1_AW U_B1_PUMP U_B1_DEEP U_DP_N U_DP_C U_DP_W U_DP_C U_DP_N U_B1_DEEP U_B1_PUMP U_B1_AW U_B1_C U_FR_B1 |
| R_U11 | Security Office Rounds | 26 | U_SEC_C U_US_SEC U_US_C U_VT_N U_VT_W U_VT_S U_VT_E U_VT_N U_US_C U_US_CUR U_CUR_C U_US_CUR U_US_E U_SE_UF U_NC_E U_NC_SV U_SV_N U_SV_C U_SV_N U_NC_SV U_NC_C U_NC_SEC U_SEC_N U_SEC_SW U_SEC_W U_SEC_C |
