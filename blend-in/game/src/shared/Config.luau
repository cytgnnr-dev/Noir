--!strict
-- BLEND IN - tunables (DOC01 4 / 5, DOC07 1). Change MIN_PLAYERS back to 8 for live servers.
local Config = {
	-- players
	MIN_PLAYERS = 2, -- DOC01: 8. Lowered so a Studio "Local Server" test with 2-3 clients starts a round.
	SOLO_TEST = true, -- 1 player alone: round starts without Hunter (explore maps, objectives, hides)
	FAST_LOBBY_AT = 12, -- lobby countdown skips to 5 s at this player count

	-- phase durations (s)
	LOBBY = 20,
	VOTE = 10,
	HIDING = 30,
	MAIN = 180,
	FINAL = 45,
	RESULTS = 10,

	-- movement
	WALK = 12,
	SPRINT = 20,
	CARRY_WALK = 11,
	HUNTER_WALK = 14,
	HUNTER_SPRINT = 22,
	NPC_WALK = 12,

	-- NPCs
	NPC_COUNT = 32, -- DOC01; lower (e.g. 16) if Studio is slow

	-- suspicion (DOC01 5.4)
	SUS_DECAY = 4,
	SUS_SPRINT = 12,
	SUS_JUMP = 15,
	SUS_STAFF = 6,
	SUS_RESTRICTED = 10,
	SUS_STILL = 5,
	SUS_STILL_AFTER = 12,
	SUS_OBJECTIVE = 3,
	SUS_BUMP_HUNTER = 20,
	EXPOSED_TIME = 5,
	IDLE_ACTION_TIME = 8, -- an idle action (sit, browse...) counts as "not standing still" this long

	-- hides (DOC01 5.5)
	HIDE_MAX = 45,
	HIDE_ENTER = 1,
	SEARCH_TIME = 2,

	-- hunter (DOC01 5.6)
	CATCH_RANGE = 6,
	CATCH_COOLDOWN = 1.5,
	FALSE_TAG_STUN = 3,
	FALSE_TAG_PANIC_RADIUS = 30,
	FALSE_TAG_PANIC_TIME = 6,
	FALSE_TAG_LOCK_COUNT = 3,
	FALSE_TAG_LOCK_WINDOW = 30,
	FALSE_TAG_LOCK_TIME = 10,
	SENSE_COOLDOWN = 45,
	SENSE_RADIUS = 40,
	SENSE_WINDOW = 3,

	-- objectives (DOC07 1)
	PROMPT_RANGE = 8,
	SERVER_RANGE = 12,
	LOUD_PING_TIME = 3,
	KEY_RESPAWN = 20,

	LOBBY_POS = Vector3.new(0, 1000, 0),
	MAPS = { "MALL", "HOTEL", "MUSEUM" },
	MAP_NAMES = { MALL = "MEGA MALL", HOTEL = "GRAND HOTEL", MUSEUM = "THE MUSEUM" },
}

-- disguise roles: body colours (torso/arms = shirt, legs = trousers) and whether staff areas are free
Config.ROLES = {
	HUNTER = { shirt = Color3.fromHex("1B1B22"), pants = Color3.fromHex("1B1B22"), staff = true },
	STAFF = { shirt = Color3.fromHex("2E5E8C"), pants = Color3.fromHex("2E3138"), staff = true },
	JANITOR = { shirt = Color3.fromHex("5B7F3A"), pants = Color3.fromHex("3B4A2A"), staff = true },
	CHEF = { shirt = Color3.fromHex("F4F1EA"), pants = Color3.fromHex("2E3138"), staff = true },
	HOUSEKEEPER = { shirt = Color3.fromHex("6B4C9A"), pants = Color3.fromHex("2E3138"), staff = true },
	SPA_GUEST = { shirt = Color3.fromHex("EDE6DA"), pants = Color3.fromHex("EDE6DA"), staff = false },
	SWIMMER = { shirt = Color3.fromHex("3FB6E8"), pants = Color3.fromHex("3FB6E8"), staff = false },
	GUARD = { shirt = Color3.fromHex("23324A"), pants = Color3.fromHex("1E2533"), staff = true },
	DOCENT = { shirt = Color3.fromHex("8C2E3A"), pants = Color3.fromHex("2E3138"), staff = true },
	CONSERVATOR = { shirt = Color3.fromHex("D9D2C3"), pants = Color3.fromHex("4A4A4A"), staff = true },
}

-- staff NPC roles per map (a disguise is not a tell because NPCs wear the same)
Config.MAP_ROLES = {
	MALL = { "STAFF", "JANITOR" },
	HOTEL = { "CHEF", "HOUSEKEEPER", "SPA_GUEST", "SWIMMER" },
	MUSEUM = { "GUARD", "DOCENT", "CONSERVATOR" },
}

-- civilian outfits shared by NPCs and Survivors (shirt, pants)
Config.CIVILIAN = {
	{ "C0392B", "2C3E50" },
	{ "2980B9", "34495E" },
	{ "27AE60", "7F8C8D" },
	{ "F39C12", "2C3E50" },
	{ "8E44AD", "95A5A6" },
	{ "ECF0F1", "34495E" },
	{ "D35400", "1F2D3D" },
	{ "16A085", "BDC3C7" },
	{ "7F8C8D", "2C3E50" },
	{ "E84393", "2D3436" },
	{ "FDCB6E", "636E72" },
	{ "6C5CE7", "2D3436" },
}
Config.SKIN = { "F1C27D", "E0AC69", "C68642", "8D5524", "FFDBAC", "D1A684" }

return Config
