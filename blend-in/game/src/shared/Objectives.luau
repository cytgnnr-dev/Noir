-- BLEND IN - objective definitions (DOC07). Object IDs are base ObjIDs from data/objects_*.csv
-- (an ID with Count > 1 matches every expanded instance "<ID>#n").
-- Prototype simplification: every minigame of DOC07 is a hold of the listed duration.
-- kind: "hold" (default) | "key" (one live spot among candidates) | "carry" (pick up at step 1, deliver at step 2)
-- Multi-step "hold" objectives (codes) advance team-wide: step 1 must be done before step 2 opens.
local Objectives = {}

Objectives.MALL = {
	{
		id = "MO01",
		name = "Restart the generator",
		loud = true,
		steps = { { objs = { "MALL_MECH_GEN_01" }, hold = 8, label = "Restart" } },
	},
	{ id = "MO02", name = "Reset the fire alarm panel", steps = { { objs = { "MALL_B_FIREPANEL_01" }, hold = 6, label = "Reset" } } },
	{ id = "MO03", name = "Pay a parking ticket", steps = { { objs = { "MALL_JL_TICKET_01" }, hold = 5, label = "Pay ticket" } } },
	{
		id = "MO04",
		name = "Raise the parking barrier",
		req = "MO03",
		steps = { { objs = { "MALL_X_BARRIER_01" }, hold = 4, label = "Raise" } },
	},
	{
		id = "MO05",
		name = "Find the security keycard",
		kind = "key",
		steps = {
			{
				objs = { "MALL_C_KEYSPOT_01", "MALL_D_KEYSPOT_01", "MALL_FREIGHT_KEYSPOT_01", "MALL_OFF_KEYSPOT_01" },
				hold = 3,
				label = "Search",
			},
		},
	},
	{
		id = "MO06",
		name = "Loop the CCTV footage",
		req = "MO05",
		steps = { { objs = { "MALL_H_CONSOLE_01" }, hold = 6, label = "Loop footage" } },
	},
	{ id = "MO07", name = "Close the gas valve", steps = { { objs = { "MALL_E_K3_COOK" }, hold = 5, label = "Close valve" } } },
	{
		id = "MO08",
		name = "Deliver a package",
		kind = "carry",
		steps = {
			{ objs = { "MALL_I_PACKAGES_01" }, hold = 2, label = "Pick up package" },
			{ objs = { "MALL_FREIGHT_DESK_01" }, hold = 2, label = "Deliver" },
		},
	},
	{
		id = "MO09",
		name = "Read the receipt code",
		steps = {
			{ objs = { "MALL_F_RECEIPT_01" }, hold = 2, label = "Read code" },
			{ objs = { "MALL_F_RECEIPT_01" }, hold = 2, label = "Enter code" },
		},
	},
	{
		id = "MO10",
		name = "Make a PA announcement",
		loud = true,
		steps = { { objs = { "MALL_OFF_PA_01" }, hold = 5, label = "Announce" } },
	},
	{
		id = "MO11",
		name = "Fix the cinema power",
		kind = "carry",
		steps = {
			{ objs = { "MALL_G_AR_PRIZE_01" }, hold = 2, label = "Claim fuse" },
			{ objs = { "MALL_G_CI_FUSEBOX_01" }, hold = 4, label = "Insert fuse" },
		},
	},
	{ id = "MO12", name = "Reset the router", steps = { { objs = { "MALL_D_ROUTER_01" }, hold = 6, label = "Reset" } } },
}

Objectives.HOTEL = {
	{
		id = "HO01",
		name = "Restart the emergency generator",
		loud = true,
		steps = { { objs = { "HOT_U_GENSET" }, hold = 8, label = "Restart" } },
	},
	{ id = "HO02", name = "Shut down the pool pump", steps = { { objs = { "HOT_PLANT_PUMP" }, hold = 5, label = "Shut down" } } },
	{
		id = "HO03",
		name = "Restore ballroom power",
		kind = "carry",
		steps = {
			{ objs = { "HOT_ENG_FUSE" }, hold = 2, label = "Take fuse" },
			{ objs = { "HOT_AV_RACK" }, hold = 4, label = "Install fuse" },
		},
	},
	{
		id = "HO04",
		name = "Find the master key",
		kind = "key",
		steps = { { objs = { "HOT_C_KEYBOARD", "HOT_HK4_KEY", "HOT_SW_SAFE" }, hold = 3, label = "Search" } },
	},
	{ id = "HO05", name = "Shut the kitchen gas main", steps = { { objs = { "HOT_F_STOVES" }, hold = 5, label = "Turn valve" } } },
	{
		id = "HO06",
		name = "Loop the CCTV footage",
		req = "HO04",
		steps = { { objs = { "HOT_T_CONSOLE" }, hold = 6, label = "Loop footage" } },
	},
	{ id = "HO07", name = "Start the gala music", loud = true, steps = { { objs = { "HOT_Q_DJ" }, hold = 5, label = "Play music" } } },
	{ id = "HO08", name = "Start the slideshow", steps = { { objs = { "HOT_P_PROJ" }, hold = 4, label = "Start" } } },
	{
		id = "HO09",
		name = "Open the receiving door",
		steps = {
			{ objs = { "HOT_N_ROTA" }, hold = 2, label = "Read code" },
			{ objs = { "HOT_RCV_KEYPAD" }, hold = 4, label = "Enter code" },
		},
	},
	{ id = "HO10", name = "Fix the laundry steam valve", steps = { { objs = { "HOT_M_IRON" }, hold = 6, label = "Fix valve" } } },
	{
		id = "HO11",
		name = "Open the garage gate",
		loud = true,
		steps = { { objs = { "HOT_U_GATEPANEL" }, hold = 5, label = "Open gate" } },
	},
	{
		id = "HO12",
		name = "Send linen down the chute",
		kind = "carry",
		steps = {
			{ objs = { "HOT_HK3_CART", "HOT_C3_HKCART" }, hold = 2, label = "Take linen bag" },
			{ objs = { "HOT_CHUTE3_H", "HOT_CHUTE4_H" }, hold = 2, label = "Drop in chute" },
		},
	},
}

Objectives.MUSEUM = {
	{ id = "MU01", name = "Reset the main breakers", steps = { { objs = { "MUS_EL_BREAKER" }, hold = 6, label = "Reset" } } },
	{ id = "MU02", name = "Excavate a fossil", steps = { { objs = { "MUS_D_DIGPIT" }, hold = 6, label = "Dig" } } },
	{
		id = "MU03",
		name = "Run the launch simulation",
		loud = true,
		steps = { { objs = { "MUS_F_MISSION" }, hold = 5, label = "Launch" } },
	},
	{
		id = "MU04",
		name = "Replace the forged painting",
		kind = "carry",
		steps = {
			{ objs = { "MUS_L_EASEL" }, hold = 6, label = "Restore painting" },
			{ objs = { "MUS_G_PAINT_P" }, hold = 2, label = "Hang painting" },
		},
	},
	{ id = "MU05", name = "Align the calendar stone", steps = { { objs = { "MUS_E_STONE" }, hold = 6, label = "Align" } } },
	{
		id = "MU06",
		name = "Loop the CCTV footage",
		req = "MU12",
		steps = { { objs = { "MUS_M_CONSOLE" }, hold = 6, label = "Loop footage" } },
	},
	{ id = "MU07", name = "Search the archive records", steps = { { objs = { "MUS_O_TERMINAL" }, hold = 5, label = "Search" } } },
	{ id = "MU08", name = "Drain the sump", steps = { { objs = { "MUS_PUMP" }, hold = 5, label = "Drain" } } },
	{ id = "MU09", name = "Open the loading bay", req = "MU07", steps = { { objs = { "MUS_K_KEYPAD" }, hold = 3, label = "Enter code" } } },
	{ id = "MU10", name = "Vault heist", loud = true, req = "MU12", steps = { { objs = { "MUS_P_CASE" }, hold = 4, label = "Lift gem" } } },
	{ id = "MU11", name = "Charge the plasma orb", steps = { { objs = { "MUS_H_PLASMA" }, hold = 6, label = "Charge" } } },
	{ id = "MU12", name = "Take the staff keycard", kind = "key", steps = { { objs = { "MUS_I_TILL" }, hold = 3, label = "Open till" } } },
}

-- disguise sources (DOC01 5.3): ObjID -> role
Objectives.DISGUISES = {
	MALL_LOCK_UNIFORM_01 = "STAFF",
	MALL_JAN_CART_01 = "JANITOR",
	HOT_F_UNIFORM = "CHEF",
	HOT_O_UNIFORM = "HOUSEKEEPER",
	HOT_S_ROBES = "SPA_GUEST",
	HOT_R_TOWELS = "SWIMMER",
	MUS_GUARD_UNIF = "GUARD",
	MUS_LCK_UNIF = "DOCENT",
	MUS_L_COAT = "CONSERVATOR",
}

-- hides that hold 3 (locker banks)
Objectives.HIDE_CAPACITY = { Hide_Locker = 3 }

-- hotel occupied-room rule (DOC07 1.1): rooms that are never occupied
Objectives.HOTEL_NEVER_OCCUPIED = {
	HOT_H_301 = true,
	HOT_H_304 = true,
	HOT_H_306 = true,
	HOT_H_308 = true,
	HOT_H_310 = true,
	HOT_H_314 = true,
	HOT_H_317 = true,
	HOT_H_402 = true,
	HOT_H_410 = true,
}
Objectives.HOTEL_OCCUPIED_COUNT = 14

return Objectives
