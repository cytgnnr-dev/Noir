-- BLEND IN - NPCs walk the named routes of the map's waypoint graph (DOC06).
-- Same-room cross-floor steps (stair towers, elevators) are teleports; everything else is Humanoid:MoveTo.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)
local Avatars = require(script.Parent.Avatars)

local NPCService = {}
NPCService.list = {} -- {model, hum, root, speed}
local folder = nil
local running = false

local IDLE_TAGS = { Idle = true, Look = true, Sit = true, Browse = true, Eat = true, Read = true, Work = true }

local function wpPos(data, w)
	local fy = data.floors[w.fl] and data.floors[w.fl][1] or 0
	return Vector3.new(w.x, fy + 3, w.z)
end

local function walkRoute(npc, data, route, startIndex, rng)
	local seq = route.seq
	local i = startIndex
	local prev = data.wps[seq[i]]
	while running and npc.model.Parent do
		i = i % #seq + 1
		local w = data.wps[seq[i]]
		if not w then
			task.wait(0.5)
			continue
		end
		local target = wpPos(data, w)
		if prev and prev.room == w.room and prev.fl ~= w.fl then
			task.wait(1.5) -- "using" the stairs / elevator
			npc.root.CFrame = CFrame.new(target)
		else
			npc.hum.WalkSpeed = (os.clock() < npc.panicUntil) and 20 or Config.NPC_WALK
			npc.hum:MoveTo(target)
			local t0 = os.clock()
			while running and npc.model.Parent do
				local d = (npc.root.Position - target) * Vector3.new(1, 0, 1)
				if d.Magnitude < 2.5 then
					break
				end
				if os.clock() - t0 > 12 then
					npc.root.CFrame = CFrame.new(target) -- unstick
					break
				end
				if os.clock() - t0 > 6 then
					npc.hum:MoveTo(target) -- MoveTo times out after 8 s; re-issue
				end
				task.wait(0.25)
			end
		end
		prev = w
		local idle = false
		for _, t in ipairs(w.tags) do
			if IDLE_TAGS[t] then
				idle = true
			end
		end
		if idle and os.clock() > npc.panicUntil and rng:NextNumber() < 0.6 then
			task.wait(rng:NextNumber(1.5, 6))
		end
	end
end

function NPCService.start(mapName, data, rng)
	NPCService.stop()
	running = true
	folder = Instance.new("Folder")
	folder.Name = "NPCs"
	folder.Parent = workspace
	if #data.routes == 0 then
		return
	end
	local roles = Config.MAP_ROLES[mapName]
	for n = 1, Config.NPC_COUNT do
		local look
		local role = nil
		if n % 4 == 0 then
			role = roles[(n // 4 - 1) % #roles + 1]
			look = Avatars.role(role, rng)
		else
			look = Avatars.civilian(rng)
		end
		local model = Avatars.makeNPC(look)
		model.Name = "Person"
		model:SetAttribute("NPC", true)
		model:SetAttribute("Role", role or "CIVILIAN")
		local route = data.routes[rng:NextInteger(1, #data.routes)]
		local si = rng:NextInteger(1, #route.seq)
		local w = data.wps[route.seq[si]]
		model:PivotTo(CFrame.new(wpPos(data, w)))
		Avatars.setGroup(model, "NPC")
		model.Parent = folder
		local hum = model:FindFirstChildOfClass("Humanoid")
		local root = model:FindFirstChild("HumanoidRootPart")
		hum.WalkSpeed = Config.NPC_WALK
		hum.JumpPower = 0
		pcall(function()
			root:SetNetworkOwner(nil)
		end)
		Avatars.animate(model)
		local npc = { model = model, hum = hum, root = root, panicUntil = 0 }
		table.insert(NPCService.list, npc)
		task.spawn(walkRoute, npc, data, route, si, Random.new(rng:NextInteger(1, 1e6)))
		if n % 8 == 0 then
			task.wait() -- spread the spawn cost
		end
	end
end

-- false tag: NPCs near pos scatter (run) for t seconds
function NPCService.panic(pos, radius, t)
	for _, npc in ipairs(NPCService.list) do
		if npc.root.Parent and (npc.root.Position - pos).Magnitude <= radius then
			npc.panicUntil = os.clock() + t
			npc.hum.WalkSpeed = 20
			task.delay(t, function()
				if npc.hum.Parent then
					npc.hum.WalkSpeed = Config.NPC_WALK
				end
			end)
		end
	end
end

function NPCService.stop()
	running = false
	NPCService.list = {}
	if folder then
		folder:Destroy()
		folder = nil
	end
end

return NPCService
