-- BLEND IN - builds a greybox map Model from generated data (ServerStorage.MapData.<MAP>).
-- Geometry: ground, floor slabs, walls (with door gaps and lintels), ramps/stairs as wedges,
-- door blockers (Restricted, exits), objects as boxes with attributes, teleport prompts for
-- multi-floor stair cores and elevators.
local MapBuilder = {}

local FLOOR_COL = Color3.fromHex("D9D4C7")
local EXT_COL = Color3.fromHex("9AA58C")
local GROUND_COL = Color3.fromHex("6F8F5A")
local WALL_COL = Color3.fromHex("EDEAE3")
local RAMP_COL = Color3.fromHex("B8B2A6")

local function part(parent, name, size, cf, color, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function hex(s, fallback)
	if type(s) == "string" and #s >= 6 then
		local ok, c = pcall(Color3.fromHex, s)
		if ok then
			return c
		end
	end
	return fallback
end

local function material(name)
	local ok, m = pcall(function()
		return Enum.Material[name]
	end)
	if ok and m then
		return m
	end
	return Enum.Material.SmoothPlastic
end

-- returns the blocker part for a door opening (wall axis X: plane x = coord; Z: plane z = coord)
function MapBuilder.doorPart(parent, d, color, group, transparency)
	local size, pos
	if d.wall == "X" then
		size = Vector3.new(1.2, d.h, d.w)
		pos = Vector3.new(d.coord, d.base + d.h / 2, d.c)
	else
		size = Vector3.new(d.w, d.h, 1.2)
		pos = Vector3.new(d.c, d.base + d.h / 2, d.coord)
	end
	local p = part(parent, "Door_" .. d.id, size, CFrame.new(pos), color, Enum.Material.Glass)
	p.Transparency = transparency or 0.4
	p.CollisionGroup = group
	p:SetAttribute("DoorID", d.id)
	return p
end

-- point to stand on in room `rid` on floor `fl` (a waypoint of that room if any, else room centre)
function MapBuilder.standPoint(data, rid, fl)
	local fy = data.floors[fl][1]
	for _, w in pairs(data.wps) do
		if w.room == rid and w.fl == fl then
			return Vector3.new(w.x, fy + 3, w.z)
		end
	end
	local r = data.rooms[rid].rects[1]
	return Vector3.new((r[1] + r[2]) / 2, fy + 3, (r[3] + r[4]) / 2)
end

local SKIP_CAT = { Stair = true, Escalator = true } -- built as wedges (except blocks below)
local BLOCK_STAIRS = { HOT_B_STAIR_L = true }
local NO_COLLIDE_CAT = {
	Spawn = true,
	NPCSpawn = true,
	EscapeZone = true,
	Decal = true,
	Light = true,
	Ceiling = true,
	Hanging = true,
	Water = true,
	Signage = true,
}

function MapBuilder.build(mapName, data)
	local model = Instance.new("Model")
	model.Name = "Map_" .. mapName
	local geo = Instance.new("Folder")
	geo.Name = "Geometry"
	geo.Parent = model
	local objs = Instance.new("Folder")
	objs.Name = "Objects"
	objs.Parent = model
	local doors = Instance.new("Folder")
	doors.Name = "Doors"
	doors.Parent = model
	local tps = Instance.new("Folder")
	tps.Name = "Teleports"
	tps.Parent = model

	-- ground (top at -0.05 so it never z-fights with GF slabs)
	for i, g in ipairs(data.ground) do
		local sx, sz = g[2] - g[1], g[4] - g[3]
		if sx > 0 and sz > 0 then
			part(
				geo,
				"Ground" .. i,
				Vector3.new(sx, 2, sz),
				CFrame.new((g[1] + g[2]) / 2, -1.05, (g[3] + g[4]) / 2),
				GROUND_COL,
				Enum.Material.Grass
			)
		end
	end
	-- floor slabs (1 thick, top = floor Y)
	for i, s in ipairs(data.slabs) do
		local room = data.rooms[s[6]]
		local col = (room and room.kind == "Exterior") and EXT_COL or FLOOR_COL
		local p = part(
			geo,
			"Slab" .. i,
			Vector3.new(s[2] - s[1], 1, s[4] - s[3]),
			CFrame.new((s[1] + s[2]) / 2, s[5] - 0.5, (s[3] + s[4]) / 2),
			col
		)
		p:SetAttribute("Room", s[6])
	end
	-- walls
	for i, w in ipairs(data.walls) do
		local size = Vector3.new(w[2] - w[1], w[6] - w[5], w[4] - w[3])
		if size.X > 0.05 and size.Y > 0.05 and size.Z > 0.05 then
			part(geo, "Wall" .. i, size, CFrame.new((w[1] + w[2]) / 2, (w[5] + w[6]) / 2, (w[3] + w[4]) / 2), WALL_COL)
		end
	end
	-- ramps / stairs / escalators: WedgePart, high side = local +Z, rotated so it rises toward dir
	for i, r in ipairs(data.ramps) do
		local x0, x1, z0, z1, y0, y1, dir = r[1], r[2], r[3], r[4], r[5], r[6], r[7]
		local w = Instance.new("WedgePart")
		w.Name = "Ramp" .. i
		w.Anchored = true
		w.Color = RAMP_COL
		w.Material = Enum.Material.Concrete
		local centre = CFrame.new((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
		if dir == "-X" then
			w.Size = Vector3.new(z1 - z0, y1 - y0, x1 - x0)
			w.CFrame = centre * CFrame.Angles(0, -math.pi / 2, 0)
		else -- "-Z"
			w.Size = Vector3.new(x1 - x0, y1 - y0, z1 - z0)
			w.CFrame = centre * CFrame.Angles(0, math.pi, 0)
		end
		w.Parent = geo
	end
	-- door blockers: Restricted (keycard) and exits (removed when the exit opens)
	for _, d in ipairs(data.doors) do
		if d.exit ~= "" then
			local p = MapBuilder.doorPart(doors, d, Color3.fromHex("E67E22"), "ExitDoor", 0.3)
			p:SetAttribute("ExitID", d.exit)
		elseif d.access == "Restricted" then
			MapBuilder.doorPart(doors, d, Color3.fromHex("C0392B"), "RestrictedDoor", 0.5)
		end
	end
	-- objects
	for _, o in ipairs(data.objects) do
		if SKIP_CAT[o.cat] and not BLOCK_STAIRS[o.id] then
			continue
		end
		local p = part(
			objs,
			o.id,
			Vector3.new(math.max(o.sx, 0.2), math.max(o.sy, 0.2), math.max(o.sz, 0.2)),
			CFrame.new(o.x, o.y, o.z) * CFrame.Angles(0, math.rad(o.rot), 0),
			hex(o.col, Color3.fromHex("A0A0A0")),
			material(o.mat)
		)
		p.CanCollide = (o.coll == "Y") and not NO_COLLIDE_CAT[o.cat]
		if o.mat == "Glass" then
			p.Transparency = 0.4
		end
		if o.cat == "Water" then
			p.Transparency = 0.35
		elseif o.cat == "Spawn" or o.cat == "NPCSpawn" then
			p.Transparency = 1
		elseif o.cat == "EscapeZone" then
			p.Transparency = 1 -- shown when the exit opens
			p.Material = Enum.Material.ForceField
			p.Color = Color3.fromHex("2ECC71")
		elseif o.cat == "Light" then
			local l = Instance.new("PointLight")
			l.Range = 24
			l.Brightness = 1.5
			l.Parent = p
		end
		p:SetAttribute("ObjID", o.id)
		p:SetAttribute("Base", (string.split(o.id, "#"))[1])
		p:SetAttribute("Room", o.room)
		p:SetAttribute("Cat", o.cat)
		p:SetAttribute("Script", o.script)
		p:SetAttribute("Interact", o.inter)
		p:SetAttribute("Label", o.name)
	end
	-- teleports for multi-floor cores (stair towers, elevators): one prompt per neighbour floor
	local order = {}
	for fl, v in pairs(data.floors) do
		if fl ~= "EXT" then
			table.insert(order, { fl, v[1] })
		end
	end
	table.sort(order, function(a, b)
		return a[2] < b[2]
	end)
	for _, l in ipairs(data.links) do
		if l.a == l.b then
			local set = {}
			for _, f in ipairs(l.fa) do
				set[f] = true
			end
			for _, f in ipairs(l.fb) do
				set[f] = true
			end
			local fls = {}
			for _, f in ipairs(order) do
				if set[f[1]] then
					table.insert(fls, f[1])
				end
			end
			for i, f in ipairs(fls) do
				local pos = MapBuilder.standPoint(data, l.a, f)
				local anchor =
					part(tps, l.id .. "_" .. f, Vector3.new(2, 2, 2), CFrame.new(pos), Color3.fromHex("F2C94C"), Enum.Material.Neon)
				anchor.CanCollide = false
				anchor.Transparency = 0.5
				for _, nb in ipairs({ fls[i + 1], fls[i - 1] }) do
					if nb then
						local pr = Instance.new("ProximityPrompt")
						pr.ActionText = ((nb == fls[i + 1]) and "Up to " or "Down to ") .. nb
						pr.ObjectText = (l.type == "Elevator") and "Elevator" or "Stairs"
						pr.KeyboardKeyCode = (nb == fls[i + 1]) and Enum.KeyCode.E or Enum.KeyCode.F
						pr.HoldDuration = 0.5
						pr.MaxActivationDistance = 8
						pr.RequiresLineOfSight = false
						pr:SetAttribute("TeleportTo", nb)
						pr:SetAttribute("TeleportRoom", l.a)
						pr.Parent = anchor
					end
				end
			end
		end
	end
	return model
end

return MapBuilder
