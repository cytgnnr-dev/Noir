-- BLEND IN - round flow and all server-side mechanics (DOC01, DOC07).
-- Server-authoritative: clients only send intents (sprint, catch, sense, vote) through ReplicatedStorage.Net.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")
local PhysicsService = game:GetService("PhysicsService")
local Lighting = game:GetService("Lighting")

local Config = require(ReplicatedStorage.Shared.Config)
local Defs = require(ReplicatedStorage.Shared.Objectives)
local MapBuilder = require(script.Parent.MapBuilder)
local Avatars = require(script.Parent.Avatars)
local NPCService = require(script.Parent.NPCService)

local Game = {}

local net = nil -- RemoteEvent
local P = {} -- [Player] = per-player data
local S = { phase = "Lobby", endsAt = 0 } -- round state
local DATA = {} -- [map] = generated data table
local PREBUILT = {} -- [map] = Model in ServerStorage
local rng = Random.new()
local dirty = true
local roundNo = 0

local function now()
	return workspace:GetServerTimeNow()
end

----------------------------------------------------------------------------------------------------
-- players
----------------------------------------------------------------------------------------------------
local function pdata(plr)
	local d = P[plr]
	if not d then
		d = {
			role = "Lobby",
			status = "lobby",
			sus = 0,
			susSent = -1,
			sprint = false,
			lastSprint = -100,
			still = 0,
			idleUntil = 0,
			holdUntil = 0,
			disguise = nil,
			carry = nil,
			key = false,
			hide = nil,
			vote = nil,
			lastHunt = -10,
			catchReady = 0,
			falseTags = {},
			lockUntil = 0,
			stunUntil = 0,
			senseReady = 0,
			bumpT = 0,
			look = nil,
			group = "Default",
		}
		P[plr] = d
	end
	return d
end

local function send(plr, kind, payload)
	net:FireClient(plr, kind, payload)
end

local function feed(text)
	net:FireAllClients("feed", text)
end

local function note(plr, text)
	net:FireClient(plr, "note", text)
end

local function charOf(plr)
	local c = plr.Character
	if c and c.Parent then
		return c
	end
	return nil
end

local function rootOf(plr)
	local c = charOf(plr)
	return c and c:FindFirstChild("HumanoidRootPart")
end

local function humOf(plr)
	local c = charOf(plr)
	return c and c:FindFirstChildOfClass("Humanoid")
end

local function setGroup(plr, group)
	local d = pdata(plr)
	d.group = group
	local c = charOf(plr)
	if c then
		Avatars.setGroup(c, group)
	end
end

local function updateSpeed(plr)
	local d = pdata(plr)
	local hum = humOf(plr)
	if not hum then
		return
	end
	if d.role == "Hunter" then
		if now() < d.stunUntil then
			hum.WalkSpeed = 0
		else
			hum.WalkSpeed = d.sprint and Config.HUNTER_SPRINT or Config.HUNTER_WALK
		end
	elseif d.carry then
		hum.WalkSpeed = Config.CARRY_WALK
	else
		hum.WalkSpeed = d.sprint and Config.SPRINT or Config.WALK
	end
end

local function aliveCount()
	local n = 0
	for _, d in pairs(P) do
		if d.role == "Survivor" and d.status == "alive" then
			n += 1
		end
	end
	return n
end

local function lobbyCF()
	return CFrame.new(Config.LOBBY_POS + Vector3.new(rng:NextNumber(-20, 20), 4, rng:NextNumber(-20, 20)))
end

local addSus -- forward
local onDied -- forward

local function spawnChar(plr, cf, look)
	local d = pdata(plr)
	d.look = look
	local ok, err = pcall(function()
		plr:LoadCharacterWithHumanoidDescription(Avatars.description(look))
	end)
	if not ok then
		warn("LoadCharacterWithHumanoidDescription failed: " .. tostring(err))
		plr:LoadCharacter()
	end
	local char = plr.Character
	if not char then
		return
	end
	char:WaitForChild("HumanoidRootPart", 5)
	local hum = char:WaitForChild("Humanoid", 5)
	Avatars.paintAll(char, look)
	if d.disguise then
		local r = Config.ROLES[d.disguise]
		Avatars.paint(char, r.shirt, r.pants)
	end
	Avatars.setGroup(char, d.group)
	char.DescendantAdded:Connect(function(x)
		if x:IsA("BasePart") then
			x.CollisionGroup = d.group
		end
	end)
	char:PivotTo(cf)
	if hum then
		hum.StateChanged:Connect(function(_, new)
			if new == Enum.HumanoidStateType.Jumping then
				addSus(plr, Config.SUS_JUMP)
			end
		end)
		hum.Died:Connect(function()
			task.delay(3, function()
				if plr.Parent and plr.Character == char then
					onDied(plr)
				end
			end)
		end)
	end
	updateSpeed(plr)
end

----------------------------------------------------------------------------------------------------
-- map queries
----------------------------------------------------------------------------------------------------
local function roomAt(pos)
	local data = S.data
	if not data then
		return nil
	end
	local feet = pos.Y - 3
	local best, by = nil, -math.huge
	for fl, v in pairs(data.floors) do
		if fl ~= "EXT" and v[1] <= feet + 1.5 and v[1] > by then
			best, by = fl, v[1]
		end
	end
	for _, fl in ipairs({ best or "", "EXT" }) do
		local list = S.roomsByFloor[fl]
		if list then
			for _, r in ipairs(list) do
				for _, a in ipairs(r.rects) do
					if pos.X > a[1] and pos.X < a[2] and pos.Z > a[3] and pos.Z < a[4] then
						return r.id
					end
				end
			end
		end
	end
	return nil
end

local function roomName(rid)
	local r = rid and S.data.rooms[rid]
	return r and r.name or "?"
end

local function inRange(plr, part)
	local r = rootOf(plr)
	if not r then
		return false
	end
	local s = part.Size
	return (r.Position - part.Position).Magnitude <= Config.SERVER_RANGE + math.max(s.X, s.Y, s.Z) / 2
end

local function partsOf(base)
	return S.objByBase[base] or {}
end

local function objRoom(def, si)
	local p = partsOf(def.steps[si or 1].objs[1])[1]
	return p and p:GetAttribute("Room")
end

local function stepPlace(def, si)
	local names, seen = {}, {}
	for _, id in ipairs(def.steps[si].objs) do
		for _, p in ipairs(partsOf(id)) do
			local n = roomName(p:GetAttribute("Room"))
			if not seen[n] then
				seen[n] = true
				table.insert(names, n)
			end
		end
	end
	return table.concat(names, " / ")
end

----------------------------------------------------------------------------------------------------
-- hiding (DOC01 5.5)
----------------------------------------------------------------------------------------------------
local function setVisible(char, visible, store)
	for _, p in ipairs(char:GetDescendants()) do
		if p:IsA("BasePart") or p:IsA("Decal") then
			if visible then
				if store[p] ~= nil then
					p.Transparency = store[p]
				end
			else
				store[p] = p.Transparency
				p.Transparency = 1
			end
		end
	end
end

local function leaveHide(plr)
	local d = pdata(plr)
	local h = d.hide
	if not h then
		return
	end
	d.hide = nil
	local info = S.hides and S.hides[h.part]
	if info then
		info.occ[plr] = nil
	end
	local char, root = charOf(plr), rootOf(plr)
	if char and root then
		setVisible(char, true, h.store)
		local part = h.part
		local out = (part.CFrame * CFrame.new(0, 0, -(part.Size.Z / 2 + 2.5))).Position
		local floorY = part.Position.Y - part.Size.Y / 2
		char:PivotTo(CFrame.new(out.X, floorY + 3.2, out.Z))
		root.Anchored = false
	end
	dirty = true
end

local function enterHide(plr, part)
	local d = pdata(plr)
	local info = S.hides[part]
	local char, root = charOf(plr), rootOf(plr)
	if not (info and char and root) then
		return
	end
	local n = 0
	for _ in pairs(info.occ) do
		n += 1
	end
	if n >= info.cap then
		note(plr, "This hiding spot is full")
		return
	end
	if d.carry then
		note(plr, "You can't hide while carrying something")
		return
	end
	info.occ[plr] = true
	d.hide = { part = part, t = now(), store = {} }
	root.Anchored = true
	char:PivotTo(part.CFrame)
	setVisible(char, false, d.hide.store)
	note(plr, "Hidden (max " .. Config.HIDE_MAX .. " s). Use the prompt again to leave.")
	dirty = true
end

----------------------------------------------------------------------------------------------------
-- objectives (DOC07)
----------------------------------------------------------------------------------------------------
local refreshPrompts -- forward

local function attachCarry(plr)
	local c = charOf(plr)
	local torso = c and (c:FindFirstChild("UpperTorso") or c:FindFirstChild("HumanoidRootPart"))
	if not torso then
		return
	end
	local p = Instance.new("Part")
	p.Name = "CarryItem"
	p.Size = Vector3.new(1.4, 1.4, 1.4)
	p.Color = Color3.fromHex("C9A227")
	p.CanCollide = false
	p.Massless = true
	p.CFrame = torso.CFrame * CFrame.new(0, 0, -1.3)
	local w = Instance.new("WeldConstraint")
	w.Part0 = torso
	w.Part1 = p
	w.Parent = p
	p.Parent = c
end

local function removeCarry(plr)
	local c = charOf(plr)
	local p = c and c:FindFirstChild("CarryItem")
	if p then
		p:Destroy()
	end
end

local function dropCarry(plr)
	local d = pdata(plr)
	if d.carry then
		local id = d.carry
		d.carry = nil
		S.carrier[id] = nil
		S.carryBack[id] = now() + 20
		removeCarry(plr)
		feed("A carried item was dropped. It returns to its place in 20 s.")
		task.delay(20.1, function()
			if refreshPrompts then
				refreshPrompts()
			end
		end)
		refreshPrompts()
	end
	updateSpeed(plr)
end

local function giveKey(plr)
	local d = pdata(plr)
	d.key = true
	S.keyHolder = plr
	setGroup(plr, "KeyHolder")
	note(plr, "You have the key: red Restricted doors let you through now.")
	refreshPrompts()
	dirty = true
end

local function dropKey(plr)
	local d = pdata(plr)
	if d.key then
		d.key = false
		S.keyHolder = nil
		S.keyBack = now() + Config.KEY_RESPAWN
		setGroup(plr, "Default")
		task.delay(Config.KEY_RESPAWN + 0.1, function()
			refreshPrompts()
		end)
		refreshPrompts()
	end
end

local function complete(def)
	S.done[def.id] = true
	S.step[def.id] = #def.steps + 1
	S.progress = math.min(100, S.progress + 100 / S.R)
	S.objCount += 1
	feed("Objective done: " .. def.name)
	if def.loud and S.hunter then
		local p = partsOf(def.steps[#def.steps].objs[1])[1]
		if p then
			send(S.hunter, "ping", p.Position)
		end
	end
	refreshPrompts()
	dirty = true
	if S.progress >= 99.999 and S.phase == "Main" then
		feed("Escape progress 100 %!")
		S.endsAt = now()
	end
end

function refreshPrompts()
	if not S.oprompts then
		return
	end
	local t = now()
	local play = (S.phase == "Main" or S.phase == "Final")
	for _, rec in ipairs(S.oprompts) do
		local def = rec.def
		local on
		if S.done[def.id] then
			on = def.kind == "key" and rec.live and S.keyHolder == nil and t >= S.keyBack
			rec.pr.ActionText = "Take key"
		elseif def.kind == "carry" then
			if rec.si == 1 then
				on = S.carrier[def.id] == nil and t >= (S.carryBack[def.id] or 0)
			else
				on = S.carrier[def.id] ~= nil
			end
		elseif def.kind == "key" then
			on = not rec.empty
		else
			on = rec.si == (S.step[def.id] or 1)
		end
		rec.pr.Enabled = play and on and true or false
	end
end

local function onObjective(plr, rec)
	local d = pdata(plr)
	local def = rec.def
	if d.role ~= "Survivor" or d.status ~= "alive" or d.hide then
		return
	end
	if S.phase ~= "Main" and S.phase ~= "Final" then
		note(plr, "Objectives start when the Hunter is released")
		return
	end
	if not inRange(plr, rec.part) then
		return
	end
	if def.req and not S.done[def.req] then
		note(plr, "First: " .. S.defById[def.req].name)
		return
	end
	if S.done[def.id] then
		if def.kind == "key" and rec.live and not S.keyHolder and now() >= S.keyBack then
			giveKey(plr)
		end
		return
	end
	if def.kind == "key" then
		if rec.live then
			giveKey(plr)
			complete(def)
		else
			rec.empty = true
			note(plr, "Nothing here")
			refreshPrompts()
		end
	elseif def.kind == "carry" then
		if rec.si == 1 then
			if S.carrier[def.id] or d.carry then
				note(plr, "You can only carry one item")
				return
			end
			if d.hide then
				return
			end
			d.carry = def.id
			S.carrier[def.id] = plr
			attachCarry(plr)
			updateSpeed(plr)
			note(plr, "Carry it to: " .. stepPlace(def, 2))
			refreshPrompts()
			dirty = true
		else
			if d.carry ~= def.id then
				note(plr, "Bring the item first")
				return
			end
			d.carry = nil
			S.carrier[def.id] = nil
			removeCarry(plr)
			updateSpeed(plr)
			complete(def)
		end
	else
		local st = S.step[def.id] or 1
		if rec.si ~= st then
			return
		end
		if st < #def.steps then
			S.step[def.id] = st + 1
			note(plr, def.steps[st].label .. " done. Next: " .. def.steps[st + 1].label .. " in " .. stepPlace(def, st + 1))
			refreshPrompts()
			dirty = true
		else
			complete(def)
		end
	end
end

local function selectObjectives(defs, R)
	local byId = {}
	for _, d in ipairs(defs) do
		byId[d.id] = d
	end
	local N = math.min(R + 2, #defs)
	local function area(def)
		local r = objRoom(def)
		return r and S.data.rooms[r].area or "?"
	end
	local function floorOf(def)
		local r = objRoom(def)
		return r and S.data.rooms[r].floors[1] or "?"
	end
	local floorsWith = {}
	for _, d in ipairs(defs) do
		floorsWith[floorOf(d)] = true
	end
	local best = {}
	for _ = 1, 80 do
		local order = table.clone(defs)
		for i = #order, 2, -1 do
			local j = rng:NextInteger(1, i)
			order[i], order[j] = order[j], order[i]
		end
		local active, areaN, count = {}, {}, 0
		for _, d in ipairs(order) do
			if count >= N then
				break
			end
			if not active[d.id] then
				local set = {}
				local x = d
				while x and not active[x.id] and not table.find(set, x) do
					table.insert(set, x)
					x = x.req and byId[x.req] or nil
				end
				if count + #set <= N then
					local add, ok = {}, true
					for _, y in ipairs(set) do
						local a = area(y)
						add[a] = (add[a] or 0) + 1
						if (areaN[a] or 0) + add[a] > 2 then
							ok = false
						end
					end
					if ok then
						for _, y in ipairs(set) do
							active[y.id] = true
							count += 1
							areaN[area(y)] = (areaN[area(y)] or 0) + 1
						end
					end
				end
			end
		end
		local fl = {}
		for id in pairs(active) do
			fl[floorOf(byId[id])] = true
		end
		local covered = true
		for f in pairs(floorsWith) do
			if not fl[f] then
				covered = false
			end
		end
		best = active
		if covered and count == N then
			break
		end
	end
	return best
end

----------------------------------------------------------------------------------------------------
-- suspicion (DOC01 5.4)
----------------------------------------------------------------------------------------------------
function addSus(plr, v)
	local d = pdata(plr)
	if d.role ~= "Survivor" or d.status ~= "alive" or d.hide then
		return
	end
	if S.phase ~= "Hiding" and S.phase ~= "Main" and S.phase ~= "Final" then
		return
	end
	d.sus = math.min(100, d.sus + v)
	if d.sus >= 100 then
		d.sus = 50
		local c = charOf(plr)
		if c then
			c:SetAttribute("Exposed", true)
			note(plr, "EXPOSED! The Hunter can see you for " .. Config.EXPOSED_TIME .. " s")
			task.delay(Config.EXPOSED_TIME, function()
				if c.Parent then
					c:SetAttribute("Exposed", nil)
				end
			end)
		end
	end
end

local function susTick(dt)
	local t = now()
	local inRound = S.phase == "Hiding" or S.phase == "Main" or S.phase == "Final"
	for plr, d in pairs(P) do
		if inRound and d.role == "Survivor" and d.status == "alive" and not d.hide then
			local root = rootOf(plr)
			local hum = humOf(plr)
			if root and hum then
				local gain = 0
				local pos = root.Position
				local moved = d.lastPos and (pos - d.lastPos).Magnitude or 0
				d.lastPos = pos
				if d.sprint and moved > 0.5 then
					gain += Config.SUS_SPRINT * dt
					d.lastSprint = t
				end
				local room = S.data.rooms[roomAt(pos) or ""]
				if room then
					if room.access == "Restricted" then
						gain += Config.SUS_RESTRICTED * dt
					elseif room.access == "Staff" and not (d.disguise and Config.ROLES[d.disguise].staff) then
						gain += Config.SUS_STAFF * dt
					end
				end
				if hum.Sit then
					d.idleUntil = t + 1
				end
				if moved < 0.3 then
					d.still += dt
				else
					d.still = 0
				end
				if d.still > Config.SUS_STILL_AFTER and t > d.idleUntil then
					gain += Config.SUS_STILL * dt
				end
				if t < d.holdUntil then
					gain += Config.SUS_OBJECTIVE * dt
				end
				if S.hunter and t > d.bumpT then
					local hr = rootOf(S.hunter)
					if hr and (hr.Position - pos).Magnitude < 3.5 then
						gain += Config.SUS_BUMP_HUNTER
						d.bumpT = t + 3
					end
				end
				if gain > 0 then
					addSus(plr, gain)
				else
					d.sus = math.max(0, d.sus - Config.SUS_DECAY * dt)
				end
			end
		end
		local v = math.floor(d.sus + 0.5)
		if v ~= d.susSent then
			d.susSent = v
			send(plr, "sus", v)
		end
	end
end

----------------------------------------------------------------------------------------------------
-- hunter (DOC01 5.6)
----------------------------------------------------------------------------------------------------
local checkEnd -- forward

local function catchSurvivor(plr)
	local d = pdata(plr)
	if d.status ~= "alive" then
		return
	end
	local root = rootOf(plr)
	local where = root and roomName(roomAt(root.Position)) or "?"
	leaveHide(plr)
	dropCarry(plr)
	dropKey(plr)
	d.status = "caught"
	S.caught += 1
	note(plr, "You were caught by the Hunter in " .. where)
	feed("A survivor was caught (" .. aliveCount() .. " left)")
	local c = charOf(plr)
	if c then
		c:SetAttribute("Exposed", nil)
		c:PivotTo(lobbyCF())
	end
	dirty = true
end

local function onCatch(plr, target)
	local d = pdata(plr)
	if plr ~= S.hunter or not (S.phase == "Main" or S.phase == "Final") then
		return
	end
	local t = now()
	if t < d.catchReady or t < d.stunUntil then
		return
	end
	if t < d.lockUntil then
		note(plr, "Catch is locked")
		return
	end
	if typeof(target) ~= "Instance" or not target:IsA("Model") then
		return
	end
	local troot = target:FindFirstChild("HumanoidRootPart")
	local hroot = rootOf(plr)
	if not (troot and hroot) then
		return
	end
	if (troot.Position - hroot.Position).Magnitude > Config.CATCH_RANGE + 1.5 then
		return
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { charOf(plr), target }
	params.RespectCanCollide = true
	if workspace:Raycast(hroot.Position, troot.Position - hroot.Position, params) then
		return -- no line of sight
	end
	d.catchReady = t + Config.CATCH_COOLDOWN
	local victim = Players:GetPlayerFromCharacter(target)
	if victim then
		local vd = pdata(victim)
		if vd.role == "Survivor" and vd.status == "alive" and not vd.hide then
			catchSurvivor(victim)
		end
	elseif target:GetAttribute("NPC") then
		S.falseTags += 1
		d.stunUntil = t + Config.FALSE_TAG_STUN
		updateSpeed(plr)
		task.delay(Config.FALSE_TAG_STUN + 0.05, function()
			updateSpeed(plr)
		end)
		NPCService.panic(troot.Position, Config.FALSE_TAG_PANIC_RADIUS, Config.FALSE_TAG_PANIC_TIME)
		table.insert(d.falseTags, t)
		local n = 0
		for _, x in ipairs(d.falseTags) do
			if t - x <= Config.FALSE_TAG_LOCK_WINDOW then
				n += 1
			end
		end
		note(plr, "That was an innocent visitor! Stunned " .. Config.FALSE_TAG_STUN .. " s")
		feed("The Hunter tagged an innocent visitor!")
		if n >= Config.FALSE_TAG_LOCK_COUNT then
			d.lockUntil = t + Config.FALSE_TAG_LOCK_TIME
			d.falseTags = {}
			note(plr, "Too many false tags: catch locked for " .. Config.FALSE_TAG_LOCK_TIME .. " s")
		end
	end
	dirty = true
end

local function onSense(plr)
	local d = pdata(plr)
	if plr ~= S.hunter or not (S.phase == "Main" or S.phase == "Final") then
		return
	end
	local t = now()
	if t < d.senseReady then
		note(plr, string.format("Sprint Sense ready in %d s", math.ceil(d.senseReady - t)))
		return
	end
	d.senseReady = t + Config.SENSE_COOLDOWN
	local hr = rootOf(plr)
	if not hr then
		return
	end
	local list = {}
	for p2, d2 in pairs(P) do
		if d2.role == "Survivor" and d2.status == "alive" and not d2.hide and t - d2.lastSprint <= Config.SENSE_WINDOW then
			local r = rootOf(p2)
			if r and (r.Position - hr.Position).Magnitude <= Config.SENSE_RADIUS then
				table.insert(list, charOf(p2))
			end
		end
	end
	send(plr, "sense", list)
	note(plr, "Sprint Sense: " .. #list .. " sprinter(s) nearby")
end

----------------------------------------------------------------------------------------------------
-- state replication
----------------------------------------------------------------------------------------------------
local function stateFor(plr)
	local d = pdata(plr)
	local st = {
		phase = S.phase,
		endsAt = S.endsAt,
		map = S.map,
		mapName = S.map and Config.MAP_NAMES[S.map] or nil,
		role = d.role,
		status = d.status,
		progress = S.progress or 0,
		S = S.S or 0,
		alive = aliveCount(),
		escaped = S.escaped or 0,
		disguise = d.disguise,
		key = d.key,
		carry = d.carry and S.defById[d.carry].name or nil,
		hidden = d.hide ~= nil,
		players = #Players:GetPlayers(),
		minPlayers = Config.MIN_PLAYERS,
		exits = S.exitNames,
		result = S.result,
		objectives = {},
	}
	if S.active and S.defs then
		for _, def in ipairs(S.defs) do
			if S.active[def.id] then
				local o = { name = def.name, done = S.done[def.id] == true }
				if d.role ~= "Hunter" then
					local si = math.min(S.step[def.id] or 1, #def.steps)
					if def.kind == "carry" and S.carrier[def.id] then
						si = 2
					end
					o.where = stepPlace(def, si)
					if def.kind == "key" then
						o.where = "search: " .. o.where
					end
					if def.req and not S.done[def.req] then
						o.req = S.defById[def.req].name
					end
				end
				table.insert(st.objectives, o)
			end
		end
	end
	if S.phase == "Vote" then
		local v = {}
		for _, m in ipairs(Config.MAPS) do
			v[m] = 0
		end
		for _, x in pairs(P) do
			if x.vote then
				v[x.vote] += 1
			end
		end
		st.votes = v
	end
	return st
end

local function broadcast()
	dirty = false
	for _, plr in ipairs(Players:GetPlayers()) do
		send(plr, "state", stateFor(plr))
	end
end

local function setPhase(name, dur)
	S.phase = name
	S.endsAt = now() + dur
	refreshPrompts()
	dirty = true
end

----------------------------------------------------------------------------------------------------
-- round setup helpers
----------------------------------------------------------------------------------------------------
local function makePrompt(part, action, objectText, hold, role)
	local pr = Instance.new("ProximityPrompt")
	pr.ActionText = action
	pr.ObjectText = objectText
	pr.HoldDuration = hold
	pr.MaxActivationDistance = Config.PROMPT_RANGE
	pr.RequiresLineOfSight = false
	pr:SetAttribute("ForRole", role)
	pr:SetAttribute("Range", Config.PROMPT_RANGE)
	pr.Parent = part
	return pr
end

local SIT_ACTIONS = { Sit = true, LieDown = true, Relax = true }

local function setupInteractions()
	local model = S.model
	local objectiveParts = {}
	-- objectives
	S.oprompts = {}
	for _, def in ipairs(S.defs) do
		for si, step in ipairs(def.steps) do
			for _, id in ipairs(step.objs) do
				for _, part in ipairs(partsOf(id)) do
					objectiveParts[part] = true
					if S.active[def.id] then
						local pr = makePrompt(part, step.label, def.name, step.hold, "Survivor")
						local rec = { pr = pr, def = def, si = si, part = part, live = (S.keyLive[def.id] == part) }
						table.insert(S.oprompts, rec)
						pr.Triggered:Connect(function(plr)
							onObjective(plr, rec)
						end)
						pr.PromptButtonHoldBegan:Connect(function(plr)
							pdata(plr).holdUntil = now() + step.hold + 0.5
						end)
						pr.PromptButtonHoldEnded:Connect(function(plr)
							pdata(plr).holdUntil = 0
						end)
					end
				end
			end
		end
	end
	-- hides, disguises, blend actions
	S.hides = {}
	for _, part in ipairs(model.Objects:GetChildren()) do
		local cat, script, inter = part:GetAttribute("Cat"), part:GetAttribute("Script") or "", part:GetAttribute("Interact") or ""
		local base = part:GetAttribute("Base")
		if cat == "Hide" or string.sub(script, 1, 5) == "Hide_" then
			if not S.occupied[part:GetAttribute("Room")] then
				local info = { cap = Defs.HIDE_CAPACITY[script] or 1, occ = {} }
				S.hides[part] = info
				local label = part:GetAttribute("Label")
				local hp = makePrompt(part, "Hide / Leave", label, Config.HIDE_ENTER, "Survivor")
				hp.KeyboardKeyCode = Enum.KeyCode.R
				hp.Triggered:Connect(function(plr)
					local d = pdata(plr)
					if d.role ~= "Survivor" or d.status ~= "alive" then
						return
					end
					if d.hide and d.hide.part == part then
						leaveHide(plr)
					elseif not d.hide and inRange(plr, part) and (S.phase == "Hiding" or S.phase == "Main" or S.phase == "Final") then
						enterHide(plr, part)
					end
				end)
				local sp = makePrompt(part, "Search", label, Config.SEARCH_TIME, "Hunter")
				sp.Triggered:Connect(function(plr)
					if plr ~= S.hunter or not (S.phase == "Main" or S.phase == "Final") or not inRange(plr, part) then
						return
					end
					local found = 0
					for victim in pairs(info.occ) do
						found += 1
						catchSurvivor(victim)
					end
					if found == 0 then
						note(plr, "Empty")
					end
				end)
			end
		elseif Defs.DISGUISES[base] then
			local role = Defs.DISGUISES[base]
			local pr = makePrompt(part, "Disguise: " .. role, part:GetAttribute("Label"), 2, "Survivor")
			pr.Triggered:Connect(function(plr)
				local d = pdata(plr)
				local c = charOf(plr)
				if d.role ~= "Survivor" or d.status ~= "alive" or not c or not inRange(plr, part) then
					return
				end
				d.disguise = role
				local r = Config.ROLES[role]
				Avatars.paint(c, r.shirt, r.pants)
				note(plr, "Disguised as " .. role .. (r.staff and " (staff areas are safe)" or ""))
				dirty = true
			end)
		elseif
			inter ~= ""
			and not objectiveParts[part]
			and cat ~= "Objective"
			and string.sub(script, 1, 4) ~= "Obj_"
			and script ~= "ExitDoorController"
		then
			local action = string.split(inter, "|")[1]
			local pr = makePrompt(part, action, part:GetAttribute("Label"), 0.5, "Any")
			pr.Triggered:Connect(function(plr)
				local d = pdata(plr)
				local hum = humOf(plr)
				if not hum or d.hide or not inRange(plr, part) then
					return
				end
				d.idleUntil = now() + Config.IDLE_ACTION_TIME
				d.still = 0
				if SIT_ACTIONS[action] then
					hum.Sit = true
				end
			end)
		end
	end
	-- stair / elevator teleports
	for _, pr in ipairs(model.Teleports:GetDescendants()) do
		if pr:IsA("ProximityPrompt") then
			pr:SetAttribute("ForRole", "Any")
			pr:SetAttribute("Range", 8)
			pr.Triggered:Connect(function(plr)
				local d = pdata(plr)
				local c = charOf(plr)
				if not c or d.hide or d.status ~= "alive" or not inRange(plr, pr.Parent) then
					return
				end
				if d.role == "Hunter" and S.phase == "Hiding" then
					return
				end
				local pos = MapBuilder.standPoint(S.data, pr:GetAttribute("TeleportRoom"), pr:GetAttribute("TeleportTo"))
				c:PivotTo(CFrame.new(pos + Vector3.new(0, 0.5, 0)))
			end)
		end
	end
	refreshPrompts()
end

local function setupMap(map)
	S.map = map
	S.data = DATA[map]
	S.defs = Defs[map]
	S.defById = {}
	for _, d in ipairs(S.defs) do
		S.defById[d.id] = d
	end
	S.model = PREBUILT[map]:Clone()
	S.model.Parent = workspace
	S.objByBase, S.survivorSpawns, S.zones = {}, {}, {}
	for _, p in ipairs(S.model.Objects:GetChildren()) do
		local b = p:GetAttribute("Base")
		S.objByBase[b] = S.objByBase[b] or {}
		table.insert(S.objByBase[b], p)
		local cat = p:GetAttribute("Cat")
		if cat == "Spawn" then
			if string.find(p.Name, "HUNTER") then
				S.hunterSpawn = p
			else
				table.insert(S.survivorSpawns, p)
			end
		elseif cat == "EscapeZone" then
			table.insert(S.zones, p)
		end
	end
	S.roomsByFloor = {}
	for rid, r in pairs(S.data.rooms) do
		for _, fl in ipairs(r.floors) do
			S.roomsByFloor[fl] = S.roomsByFloor[fl] or {}
			table.insert(S.roomsByFloor[fl], { id = rid, rects = r.rects })
		end
	end
	-- escape zone per exit: the zone in the exterior room the exit door opens to
	S.zoneByExit, S.exitIds = {}, {}
	for _, d in ipairs(S.data.doors) do
		if d.exit ~= "" and not S.zoneByExit[d.exit] then
			for _, z in ipairs(S.zones) do
				local zr = z:GetAttribute("Room")
				if zr == d.a or zr == d.b then
					S.zoneByExit[d.exit] = z
					table.insert(S.exitIds, d.exit)
				end
			end
		end
	end
	-- hotel occupied-room rule (DOC07 1.1)
	S.occupied = {}
	if map == "HOTEL" then
		local pool = {}
		for rid in pairs(S.data.rooms) do
			if string.match(rid, "^HOT_H_%d%d%d$") and not Defs.HOTEL_NEVER_OCCUPIED[rid] then
				table.insert(pool, rid)
			end
		end
		table.sort(pool)
		for i = #pool, 2, -1 do
			local j = rng:NextInteger(1, i)
			pool[i], pool[j] = pool[j], pool[i]
		end
		for i = 1, math.min(Defs.HOTEL_OCCUPIED_COUNT, #pool) do
			S.occupied[pool[i]] = true
		end
		for _, d in ipairs(S.data.doors) do
			if S.occupied[d.a] or S.occupied[d.b] then
				MapBuilder.doorPart(S.model.Doors, d, Color3.fromHex("5D1F1F"), "LockedDoor", 0.1)
			end
		end
	end
end

local function openExits()
	local all = S.progress >= 99.999
	local open = {}
	if all then
		open = S.exitIds
	elseif #S.exitIds > 0 then
		open = { S.exitIds[rng:NextInteger(1, #S.exitIds)] }
	end
	S.exitNames, S.openZones = {}, {}
	for _, ex in ipairs(open) do
		for _, p in ipairs(S.model.Doors:GetChildren()) do
			if p:GetAttribute("ExitID") == ex then
				p:Destroy()
			end
		end
		local z = S.zoneByExit[ex]
		z.Transparency = 0.5
		table.insert(S.openZones, z)
		table.insert(S.exitNames, roomName(z:GetAttribute("Room")))
	end
	feed(all and "ALL EXITS OPEN!" or ("ONE EXIT IS OPEN: " .. (S.exitNames[1] or "?")))
	dirty = true
end

local function escapeTick()
	if S.phase ~= "Final" or not S.openZones then
		return
	end
	for plr, d in pairs(P) do
		if d.role == "Survivor" and d.status == "alive" and not d.hide then
			local r = rootOf(plr)
			if r then
				for _, z in ipairs(S.openZones) do
					local lp = z.CFrame:PointToObjectSpace(r.Position)
					if math.abs(lp.X) <= z.Size.X / 2 and math.abs(lp.Z) <= z.Size.Z / 2 and math.abs(lp.Y) <= z.Size.Y / 2 + 3 then
						dropCarry(plr)
						dropKey(plr)
						d.status = "escaped"
						S.escaped += 1
						feed("A survivor escaped! (" .. S.escaped .. ")")
						note(plr, "You escaped!")
						local c = charOf(plr)
						if c then
							c:PivotTo(lobbyCF())
						end
						dirty = true
						break
					end
				end
			end
		end
	end
end

function checkEnd()
	return (S.S or 0) > 0 and aliveCount() == 0
end

function onDied(plr)
	local d = pdata(plr)
	leaveHide(plr)
	dropCarry(plr)
	local look = d.look or Avatars.civilian(rng)
	if d.role == "Survivor" and d.status == "alive" and S.survivorSpawns then
		local sp = S.survivorSpawns[rng:NextInteger(1, #S.survivorSpawns)]
		spawnChar(plr, CFrame.new(sp.Position + Vector3.new(0, 3, 0)), look)
	elseif d.role == "Hunter" and S.hunterSpawn then
		spawnChar(plr, CFrame.new(S.hunterSpawn.Position + Vector3.new(0, 3, 0)), look)
	else
		spawnChar(plr, lobbyCF(), look)
	end
end

local function waitPhase(stop)
	while now() < S.endsAt and not S.abort do
		if stop and stop() then
			break
		end
		task.wait(0.2)
	end
end

----------------------------------------------------------------------------------------------------
-- round
----------------------------------------------------------------------------------------------------
local function resetPlayer(plr)
	local d = pdata(plr)
	leaveHide(plr)
	d.role, d.status, d.sus, d.disguise, d.carry, d.key, d.vote = "Lobby", "lobby", 0, nil, nil, false, nil
	d.stunUntil, d.lockUntil, d.falseTags, d.sprint, d.holdUntil = 0, 0, {}, false, 0
	d.group = "Default"
end

local function runRound()
	roundNo += 1
	S = { phase = "Lobby", endsAt = 0 }
	dirty = true
	-- 1. LOBBY: wait for players, then 20 s
	while true do
		local n = #Players:GetPlayers()
		if n >= Config.MIN_PLAYERS or (Config.SOLO_TEST and n >= 1) then
			break
		end
		task.wait(1)
	end
	setPhase("Lobby", Config.LOBBY)
	while now() < S.endsAt do
		local n = #Players:GetPlayers()
		if n == 0 then
			return
		end
		if n >= Config.FAST_LOBBY_AT and S.endsAt - now() > 5 then
			S.endsAt = now() + 5
			dirty = true
		end
		task.wait(0.2)
	end
	-- 2. VOTE
	for _, d in pairs(P) do
		d.vote = nil
	end
	setPhase("Vote", Config.VOTE)
	waitPhase()
	local counts, best = {}, 0
	for _, m in ipairs(Config.MAPS) do
		counts[m] = 0
	end
	for _, d in pairs(P) do
		if d.vote then
			counts[d.vote] += 1
		end
	end
	local top = {}
	for _, m in ipairs(Config.MAPS) do
		if counts[m] > best then
			best, top = counts[m], { m }
		elseif counts[m] == best then
			table.insert(top, m)
		end
	end
	local map = top[rng:NextInteger(1, #top)]
	feed((#top > 1 and "Random pick: " or "Map: ") .. Config.MAP_NAMES[map])

	-- 3. SETUP
	local seed = rng:NextInteger(1, 2 ^ 30)
	rng = Random.new(seed)
	setupMap(map)
	local plrs = Players:GetPlayers()
	S.hunter = nil
	if #plrs >= 2 then
		local eligible = {}
		for _, p in ipairs(plrs) do
			if roundNo - pdata(p).lastHunt > 2 then
				table.insert(eligible, p)
			end
		end
		if #eligible == 0 then
			eligible = plrs
		end
		S.hunter = eligible[rng:NextInteger(1, #eligible)]
		pdata(S.hunter).lastHunt = roundNo
	end
	S.S = #plrs - (S.hunter and 1 or 0)
	S.R = (S.S <= 8) and 5 or 6
	S.progress, S.objCount, S.escaped, S.caught, S.falseTags = 0, 0, 0, 0, 0
	S.done, S.step, S.carrier, S.carryBack, S.keyBack = {}, {}, {}, {}, 0
	S.active = selectObjectives(S.defs, S.R)
	S.keyLive = {}
	for _, def in ipairs(S.defs) do
		if def.kind == "key" and S.active[def.id] then
			local cands = {}
			for _, id in ipairs(def.steps[1].objs) do
				for _, p in ipairs(partsOf(id)) do
					table.insert(cands, p)
				end
			end
			S.keyLive[def.id] = cands[rng:NextInteger(1, #cands)]
		end
	end
	setupInteractions()
	NPCService.start(map, S.data, rng)

	-- spawn players
	local spawns = table.clone(S.survivorSpawns)
	for i = #spawns, 2, -1 do
		local j = rng:NextInteger(1, i)
		spawns[i], spawns[j] = spawns[j], spawns[i]
	end
	local si = 0
	local pending = 0
	for _, plr in ipairs(plrs) do
		local d = pdata(plr)
		resetPlayer(plr)
		pending += 1
		if plr == S.hunter then
			d.role, d.status, d.group = "Hunter", "alive", "Hunter"
			task.spawn(function()
				spawnChar(plr, CFrame.new(S.hunterSpawn.Position + Vector3.new(0, 3, 0)), Avatars.role("HUNTER", rng))
				local r = rootOf(plr)
				if r then
					r.Anchored = true -- held in the security room during the hiding phase
				end
				pending -= 1
			end)
		else
			si = si % #spawns + 1
			local sp = spawns[si]
			d.role, d.status = "Survivor", "alive"
			task.spawn(function()
				spawnChar(plr, CFrame.new(sp.Position + Vector3.new(0, 3, 0)), Avatars.civilian(rng))
				pending -= 1
			end)
		end
	end
	local t0 = os.clock()
	while pending > 0 and os.clock() - t0 < 10 do
		task.wait(0.1)
	end
	for _, plr in ipairs(plrs) do
		send(plr, "reveal", pdata(plr).role)
	end

	-- 4. HIDING 30 s
	setPhase("Hiding", Config.HIDING)
	feed("Survivors: blend in and hide. The Hunter is released in " .. Config.HIDING .. " s.")
	waitPhase()
	-- 5. MAIN 180 s
	if S.hunter then
		local r = rootOf(S.hunter)
		if r then
			r.Anchored = false
		end
		feed("The Hunter is released!")
	end
	setPhase("Main", Config.MAIN)
	waitPhase(checkEnd)
	-- 6. FINAL 45 s
	if not S.abort and not checkEnd() then
		setPhase("Final", Config.FINAL)
		openExits()
		waitPhase(checkEnd)
	end
	-- 7. RESULTS
	local E, Sn = S.escaped, S.S
	local winner
	if S.abort then
		winner = "ROUND VOID (" .. S.abort .. ")"
	elseif E * 2 > Sn then
		winner = "SURVIVORS WIN"
	elseif E * 2 < Sn then
		winner = "HUNTER WINS"
	else
		winner = "DRAW"
	end
	local activeN = 0
	for _ in pairs(S.active) do
		activeN += 1
	end
	S.result = {
		winner = winner,
		escaped = E,
		S = Sn,
		caught = S.caught,
		trapped = aliveCount(),
		objectives = S.objCount,
		active = activeN,
		falseTags = S.falseTags,
	}
	feed(winner)
	setPhase("Results", Config.RESULTS)
	task.wait(Config.RESULTS)

	-- 8. CLEANUP
	NPCService.stop()
	for _, plr in ipairs(Players:GetPlayers()) do
		resetPlayer(plr)
	end
	S.model:Destroy()
	S.oprompts = nil
	S.phase = "Lobby"
	for _, plr in ipairs(Players:GetPlayers()) do
		task.spawn(spawnChar, plr, lobbyCF(), Avatars.civilian(rng))
	end
end

----------------------------------------------------------------------------------------------------
-- init
----------------------------------------------------------------------------------------------------
function Game.start()
	net = Instance.new("RemoteEvent")
	net.Name = "Net"
	net.Parent = ReplicatedStorage

	for _, g in ipairs({ "NPC", "Hunter", "KeyHolder", "RestrictedDoor", "ExitDoor", "LockedDoor" }) do
		pcall(function()
			PhysicsService:RegisterCollisionGroup(g)
		end)
	end
	for _, g in ipairs({ "NPC", "Hunter", "KeyHolder" }) do
		PhysicsService:CollisionGroupSetCollidable(g, "RestrictedDoor", false)
	end

	Lighting.Ambient = Color3.fromRGB(110, 110, 110)
	Lighting.OutdoorAmbient = Color3.fromRGB(140, 140, 140)

	-- lobby platform at (0, 1000, 0)
	local lobby = Instance.new("Part")
	lobby.Name = "Lobby"
	lobby.Anchored = true
	lobby.Size = Vector3.new(80, 2, 80)
	lobby.Position = Config.LOBBY_POS - Vector3.new(0, 1, 0)
	lobby.Color = Color3.fromHex("1B1E24")
	lobby.Parent = workspace
	for i, off in ipairs({ Vector3.new(40, 4, 0), Vector3.new(-40, 4, 0), Vector3.new(0, 4, 40), Vector3.new(0, 4, -40) }) do
		local w = Instance.new("Part")
		w.Name = "LobbyWall" .. i
		w.Anchored = true
		w.Size = (off.X ~= 0) and Vector3.new(1, 8, 80) or Vector3.new(80, 8, 1)
		w.Position = Config.LOBBY_POS + off
		w.Transparency = 0.7
		w.Parent = workspace
	end

	-- prebuild maps into ServerStorage.Maps
	local store = Instance.new("Folder")
	store.Name = "Maps"
	store.Parent = ServerStorage
	for _, m in ipairs(Config.MAPS) do
		DATA[m] = require(ServerStorage.MapData[m])
		local model = MapBuilder.build(m, DATA[m])
		model.Parent = store
		PREBUILT[m] = model
		task.wait()
	end

	net.OnServerEvent:Connect(function(plr, kind, arg)
		local d = pdata(plr)
		if kind == "sprint" then
			d.sprint = arg == true
			updateSpeed(plr)
		elseif kind == "catch" then
			onCatch(plr, arg)
		elseif kind == "sense" then
			onSense(plr)
		elseif kind == "vote" then
			if S.phase == "Vote" and DATA[arg] then
				d.vote = arg
				dirty = true
			end
		elseif kind == "ready" then
			dirty = true
		end
	end)

	local function onJoin(plr)
		pdata(plr)
		task.spawn(spawnChar, plr, lobbyCF(), Avatars.civilian(rng))
		dirty = true
	end
	Players.PlayerAdded:Connect(onJoin)
	for _, plr in ipairs(Players:GetPlayers()) do
		onJoin(plr)
	end
	Players.PlayerRemoving:Connect(function(plr)
		local d = P[plr]
		if d then
			leaveHide(plr)
			if d.carry then
				S.carrier[d.carry] = nil
			end
			if d.key then
				S.keyHolder = nil
			end
			if plr == S.hunter and (S.phase == "Hiding" or S.phase == "Main" or S.phase == "Final") then
				S.abort = "Hunter left"
			elseif d.role == "Survivor" and S.phase == "Hiding" then
				S.S -= 1 -- left before the main phase: not counted
			end
			-- after the hiding phase a leaving Survivor stays in S and counts as caught (DOC01 5.8)
		end
		P[plr] = nil
		dirty = true
	end)

	-- tick loop
	task.spawn(function()
		local acc, last = 0, 0
		while true do
			local dt = task.wait(0.25)
			escapeTick()
			acc += dt
			if acc >= 0.5 then
				susTick(acc)
				acc = 0
				for plr, d in pairs(P) do
					if d.hide and now() - d.hide.t > Config.HIDE_MAX then
						leaveHide(plr)
						note(plr, "You had to leave the hiding spot (max " .. Config.HIDE_MAX .. " s)")
					end
				end
			end
			if dirty or os.clock() - last > 1 then
				last = os.clock()
				broadcast()
			end
		end
	end)

	-- round loop
	while true do
		local ok, err = pcall(runRound)
		if not ok then
			warn("Round error: " .. tostring(err))
			NPCService.stop()
			if S.model then
				S.model:Destroy()
			end
			for _, plr in ipairs(Players:GetPlayers()) do
				resetPlayer(plr)
				task.spawn(spawnChar, plr, lobbyCF(), Avatars.civilian(rng))
			end
			task.wait(3)
		end
	end
end

return Game
