-- BLEND IN - client: HUD (DOC08, functional placeholder style), input, role-filtered prompts, Hunter visuals.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")

local Config = require(ReplicatedStorage.Shared.Config)
local net = ReplicatedStorage:WaitForChild("Net")
local player = Players.LocalPlayer
local mouse = player:GetMouse()

local state = { phase = "Lobby", endsAt = 0, role = "Lobby", objectives = {} }
local sus = 0

pcall(function()
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.EmotesMenu, false)
end)

----------------------------------------------------------------------------------------------------
-- UI helpers
----------------------------------------------------------------------------------------------------
local COL = {
	panel = Color3.fromHex("1B1E24"),
	surv = Color3.fromHex("2F80ED"),
	hunt = Color3.fromHex("E74C3C"),
	prog = Color3.fromHex("F2994A"),
	ok = Color3.fromHex("27AE60"),
	sub = Color3.fromHex("B8BDC4"),
}

local gui = Instance.new("ScreenGui")
gui.Name = "BlendHUD"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = player:WaitForChild("PlayerGui")

local function frame(parent, pos, size, color, transp)
	local f = Instance.new("Frame")
	f.Position = pos
	f.Size = size
	f.BackgroundColor3 = color or COL.panel
	f.BackgroundTransparency = transp or 0.15
	f.BorderSizePixel = 0
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 6)
	c.Parent = f
	f.Parent = parent
	return f
end

local function label(parent, pos, size, text, tsize, align)
	local l = Instance.new("TextLabel")
	l.Position = pos
	l.Size = size
	l.BackgroundTransparency = 1
	l.Text = text or ""
	l.TextColor3 = Color3.new(1, 1, 1)
	l.Font = Enum.Font.GothamMedium
	l.TextSize = tsize or 16
	l.TextWrapped = true
	l.TextXAlignment = align or Enum.TextXAlignment.Center
	l.Parent = parent
	return l
end

local function button(parent, pos, size, text, color)
	local b = Instance.new("TextButton")
	b.Position = pos
	b.Size = size
	b.BackgroundColor3 = color or COL.panel
	b.BackgroundTransparency = 0.1
	b.Text = text
	b.TextColor3 = Color3.new(1, 1, 1)
	b.Font = Enum.Font.GothamBold
	b.TextSize = 16
	b.TextWrapped = true
	b.AutoButtonColor = true
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = b
	b.Parent = parent
	return b
end

-- top: phase + timer, progress bar
local top = frame(gui, UDim2.new(0.4, 0, 0, 8), UDim2.new(0.2, 0, 0, 44))
local timerL = label(top, UDim2.new(0, 0, 0, 0), UDim2.new(1, 0, 1, 0), "", 20)
local progBg = frame(gui, UDim2.new(0.33, 0, 0, 58), UDim2.new(0.34, 0, 0, 16), COL.panel, 0.3)
local progFill = frame(progBg, UDim2.new(0, 0, 0, 0), UDim2.new(0, 0, 1, 0), COL.prog, 0)
local progL = label(progBg, UDim2.new(0, 0, 0, 0), UDim2.new(1, 0, 1, 0), "", 12)
progL.ZIndex = 3

-- right: objectives / survivors
local objPanel = frame(gui, UDim2.new(0.74, 0, 0.16, 0), UDim2.new(0.25, 0, 0.42, 0))
local objL = label(objPanel, UDim2.new(0, 8, 0, 6), UDim2.new(1, -16, 1, -12), "", 14, Enum.TextXAlignment.Left)
objL.TextYAlignment = Enum.TextYAlignment.Top
objL.RichText = true

-- left: event feed
local feedF = frame(gui, UDim2.new(0, 8, 0, 8), UDim2.new(0.26, 0, 0.24, 0), COL.panel, 0.5)
local feedLayout = Instance.new("UIListLayout")
feedLayout.SortOrder = Enum.SortOrder.LayoutOrder
feedLayout.VerticalAlignment = Enum.VerticalAlignment.Bottom
feedLayout.Parent = feedF
local feedN = 0

-- bottom: suspicion, role/disguise
local susBg = frame(gui, UDim2.new(0.4, 0, 1, -70), UDim2.new(0.2, 0, 0, 22), COL.panel, 0.2)
local susFill = frame(susBg, UDim2.new(0, 0, 0, 0), UDim2.new(0, 0, 1, 0), COL.ok, 0)
local susL = label(susBg, UDim2.new(0, 0, 0, 0), UDim2.new(1, 0, 1, 0), "SUSPICION 0", 13)
susL.ZIndex = 3
local roleF = frame(gui, UDim2.new(0, 8, 1, -96), UDim2.new(0, 200, 0, 84))
local roleL = label(roleF, UDim2.new(0, 8, 0, 4), UDim2.new(1, -16, 1, -8), "", 14, Enum.TextXAlignment.Left)

-- centre toast
local toast = label(gui, UDim2.new(0.25, 0, 0.3, 0), UDim2.new(0.5, 0, 0, 40), "", 20)
toast.TextStrokeTransparency = 0.3
local toastId = 0

-- overlays
local black = frame(gui, UDim2.new(0, 0, 0, -60), UDim2.new(1, 0, 1, 60), Color3.new(0, 0, 0), 0)
black.ZIndex = 10
local blackL = label(black, UDim2.new(0.2, 0, 0.4, 0), UDim2.new(0.6, 0, 0.2, 0), "", 28)
blackL.ZIndex = 11
black.Visible = false

local reveal = frame(gui, UDim2.new(0.1, 0, 0.25, 0), UDim2.new(0.8, 0, 0.5, 0), COL.surv, 0.05)
reveal.ZIndex = 20
local revealL = label(reveal, UDim2.new(0, 10, 0, 10), UDim2.new(1, -20, 1, -20), "", 30)
revealL.ZIndex = 21
reveal.Visible = false

local results = frame(gui, UDim2.new(0.2, 0, 0.15, 0), UDim2.new(0.6, 0, 0.6, 0))
results.ZIndex = 15
local resultsL = label(results, UDim2.new(0, 10, 0, 10), UDim2.new(1, -20, 1, -20), "", 22)
resultsL.ZIndex = 16
results.Visible = false

-- vote panel
local vote = frame(gui, UDim2.new(0.1, 0, 0.2, 0), UDim2.new(0.8, 0, 0.5, 0), COL.panel, 0.3)
vote.Visible = false
local voteBtns = {}
for i, m in ipairs(Config.MAPS) do
	local b = button(vote, UDim2.new(0.03 + (i - 1) * 0.325, 0, 0.1, 0), UDim2.new(0.29, 0, 0.8, 0), Config.MAP_NAMES[m], COL.surv)
	b.TextSize = 22
	b.MouseButton1Click:Connect(function()
		net:FireServer("vote", m)
	end)
	voteBtns[m] = b
end

-- action buttons (touch + click). Hidden on PC except the hint line.
local touch = UserInputService.TouchEnabled
local sprintBtn = button(gui, UDim2.new(1, -110, 1, -240), UDim2.new(0, 96, 0, 72), "SPRINT", COL.surv)
local catchBtn = button(gui, UDim2.new(1, -130, 1, -150), UDim2.new(0, 116, 0, 110), "CATCH", COL.hunt)
local senseBtn = button(gui, UDim2.new(1, -250, 1, -130), UDim2.new(0, 104, 0, 80), "SPRINT SENSE", COL.panel)
local nextBtn = button(gui, UDim2.new(0.42, 0, 1, -140), UDim2.new(0.16, 0, 0, 56), "Spectate next", COL.panel)
local hint = label(gui, UDim2.new(0.55, 0, 1, -30), UDim2.new(0.44, 0, 0, 24), "", 13, Enum.TextXAlignment.Right)
hint.TextColor3 = COL.sub

----------------------------------------------------------------------------------------------------
-- messages
----------------------------------------------------------------------------------------------------
local function showToast(text, dur)
	toastId += 1
	local id = toastId
	toast.Text = text
	task.delay(dur or 4, function()
		if toastId == id then
			toast.Text = ""
		end
	end)
end

local function addFeed(text)
	feedN += 1
	local l = label(feedF, UDim2.new(), UDim2.new(1, -8, 0, 18), text, 13, Enum.TextXAlignment.Left)
	l.LayoutOrder = feedN
	l.Position = UDim2.new(0, 4, 0, 0)
	local kids = {}
	for _, c in ipairs(feedF:GetChildren()) do
		if c:IsA("TextLabel") then
			table.insert(kids, c)
		end
	end
	if #kids > 8 then
		table.sort(kids, function(a, b)
			return a.LayoutOrder < b.LayoutOrder
		end)
		kids[1]:Destroy()
	end
	task.delay(20, function()
		if l.Parent then
			l:Destroy()
		end
	end)
end

local function addPing(pos)
	local p = Instance.new("Part")
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.Size = Vector3.new(1, 1, 1)
	p.Transparency = 1
	p.Position = pos + Vector3.new(0, 4, 0)
	local bb = Instance.new("BillboardGui")
	bb.AlwaysOnTop = true
	bb.Size = UDim2.new(0, 120, 0, 40)
	local l = label(bb, UDim2.new(), UDim2.new(1, 0, 1, 0), "! LOUD NOISE", 18)
	l.TextColor3 = COL.prog
	l.TextStrokeTransparency = 0
	bb.Parent = p
	p.Parent = workspace
	task.delay(Config.LOUD_PING_TIME, function()
		p:Destroy()
	end)
end

local function flash(chars, color, dur)
	for _, c in ipairs(chars) do
		if typeof(c) == "Instance" and c.Parent then
			local h = Instance.new("Highlight")
			h.FillColor = color
			h.OutlineColor = color
			h.FillTransparency = 0.4
			h.Parent = c
			task.delay(dur, function()
				h:Destroy()
			end)
		end
	end
end

----------------------------------------------------------------------------------------------------
-- role-filtered prompts: prompts carry attribute ForRole (Survivor / Hunter / Any)
----------------------------------------------------------------------------------------------------
local function filterPrompt(pr)
	local want = pr:GetAttribute("ForRole")
	local ok = (want == nil or want == "Any" or want == state.role)
	pr.MaxActivationDistance = ok and (pr:GetAttribute("Range") or 8) or 0
end

local function filterAll()
	for _, pr in ipairs(workspace:GetDescendants()) do
		if pr:IsA("ProximityPrompt") then
			filterPrompt(pr)
		end
	end
end

workspace.DescendantAdded:Connect(function(x)
	if x:IsA("ProximityPrompt") then
		task.defer(filterPrompt, x)
	end
end)

----------------------------------------------------------------------------------------------------
-- HUD update
----------------------------------------------------------------------------------------------------
local PHASE_TEXT = { Lobby = "LOBBY", Vote = "VOTE", Hiding = "HIDING", Main = "MAIN", Final = "ESCAPE", Results = "RESULTS" }
local lastRole = nil
local spectateIndex = 0

local function inRound()
	return state.phase == "Hiding" or state.phase == "Main" or state.phase == "Final"
end

local function render()
	local left = math.max(0, (state.endsAt or 0) - workspace:GetServerTimeNow())
	local mm, ss = math.floor(left / 60), math.floor(left % 60)
	if state.phase == "Lobby" and (state.endsAt or 0) == 0 then
		timerL.Text = string.format("Waiting for players %d / %d", state.players or 0, state.minPlayers or 0)
	else
		timerL.Text = string.format("%s  %d:%02d", PHASE_TEXT[state.phase] or state.phase, mm, ss)
	end
	timerL.TextColor3 = (inRound() and left <= 10) and COL.hunt or Color3.new(1, 1, 1)

	local showRound = inRound()
	progBg.Visible = showRound
	progFill.Size = UDim2.new(math.clamp((state.progress or 0) / 100, 0, 1), 0, 1, 0)
	progL.Text = string.format("ESCAPE PROGRESS %d %%", math.floor((state.progress or 0) + 0.5))

	-- objectives / info panel
	objPanel.Visible = showRound or state.phase == "Results"
	local lines = {}
	if state.role == "Hunter" then
		table.insert(lines, string.format("<b>Survivors %d / %d  |  Escaped %d</b>", state.alive or 0, state.S or 0, state.escaped or 0))
		table.insert(lines, "<b>OBJECTIVES (names only)</b>")
	else
		table.insert(lines, "<b>OBJECTIVES</b>")
	end
	for _, o in ipairs(state.objectives or {}) do
		local box = o.done and "[x] " or "[  ] "
		local s = box .. o.name
		if o.where and not o.done then
			s ..= '\n     <font color="#B8BDC4">' .. o.where .. "</font>"
		end
		if o.req then
			s ..= '\n     <font color="#F2994A">needs: ' .. o.req .. "</font>"
		end
		table.insert(lines, s)
	end
	if state.exits and #state.exits > 0 then
		table.insert(lines, '<font color="#27AE60"><b>EXITS OPEN: ' .. table.concat(state.exits, ", ") .. "</b></font>")
	end
	objL.Text = table.concat(lines, "\n")

	-- suspicion (Survivors only)
	susBg.Visible = showRound and state.role == "Survivor" and state.status == "alive"
	susFill.Size = UDim2.new(sus / 100, 0, 1, 0)
	susFill.BackgroundColor3 = sus > 70 and COL.hunt or (sus > 35 and COL.prog or COL.ok)
	susL.Text = "SUSPICION " .. sus

	-- role card
	local r = { "ROLE: " .. string.upper(state.role or "") }
	if state.status and state.status ~= "alive" and state.status ~= "lobby" then
		table.insert(r, "STATUS: " .. string.upper(state.status))
	end
	if state.disguise then
		table.insert(r, "DISGUISE: " .. state.disguise)
	end
	if state.key then
		table.insert(r, "HAS KEY")
	end
	if state.carry then
		table.insert(r, "CARRYING: " .. state.carry)
	end
	if state.hidden then
		table.insert(r, "HIDDEN")
	end
	if state.mapName then
		table.insert(r, state.mapName)
	end
	roleL.Text = table.concat(r, "\n")
	roleF.BackgroundColor3 = state.role == "Hunter" and COL.hunt or (state.role == "Survivor" and COL.surv or COL.panel)

	-- vote
	vote.Visible = state.phase == "Vote"
	if state.votes then
		for m, b in pairs(voteBtns) do
			b.Text = Config.MAP_NAMES[m] .. "\n\nvotes: " .. (state.votes[m] or 0)
		end
	end

	-- hunter blackout during hiding
	black.Visible = state.role == "Hunter" and state.phase == "Hiding"
	blackL.Text = string.format("Survivors are hiding...  %d:%02d", mm, ss)

	-- results
	results.Visible = state.phase == "Results" and state.result ~= nil
	if state.result then
		local x = state.result
		resultsL.Text = string.format(
			"%s\n\nEscaped %d / %d   Caught %d   Trapped %d\nObjectives %d / %d   False tags %d\n\nBack to lobby in %d s",
			x.winner,
			x.escaped,
			x.S,
			x.caught,
			x.trapped,
			x.objectives,
			x.active,
			x.falseTags,
			math.ceil(left)
		)
	end

	-- buttons
	local hunterActive = state.role == "Hunter" and (state.phase == "Main" or state.phase == "Final")
	sprintBtn.Visible = touch and inRound() and state.status == "alive"
	catchBtn.Visible = touch and hunterActive
	senseBtn.Visible = touch and hunterActive
	local spectating = inRound() and (state.status == "caught" or state.status == "escaped")
	nextBtn.Visible = spectating
	if not spectating and spectateIndex ~= 0 then
		spectateIndex = 0
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if hum then
			workspace.CurrentCamera.CameraSubject = hum
		end
	end
	if state.role == "Hunter" then
		hint.Text = "[Click] Catch   [Q] Sprint Sense   [Shift] Sprint   [E] Search hide"
	elseif state.role == "Survivor" then
		hint.Text = "[Shift] Sprint (suspicious!)   [E] Interact   [R] Hide / Leave"
	else
		hint.Text = ""
	end
end

----------------------------------------------------------------------------------------------------
-- network
----------------------------------------------------------------------------------------------------
net.OnClientEvent:Connect(function(kind, payload)
	if kind == "state" then
		state = payload
		if state.role ~= lastRole then
			lastRole = state.role
			filterAll()
		end
	elseif kind == "sus" then
		sus = payload
	elseif kind == "feed" then
		addFeed(payload)
	elseif kind == "note" then
		showToast(payload, 4)
	elseif kind == "ping" then
		addPing(payload)
	elseif kind == "sense" then
		flash(payload, COL.hunt, 1.5)
	elseif kind == "reveal" then
		if payload == "Hunter" then
			reveal.BackgroundColor3 = COL.hunt
			revealL.Text = "YOU ARE THE HUNTER\nFind them. Don't tag the innocent."
		else
			reveal.BackgroundColor3 = COL.surv
			revealL.Text = "YOU ARE A SURVIVOR\nBlend in. Complete objectives. Escape."
		end
		reveal.Visible = true
		task.delay(3, function()
			reveal.Visible = false
		end)
	end
end)
net:FireServer("ready")

----------------------------------------------------------------------------------------------------
-- input
----------------------------------------------------------------------------------------------------
local function setSprint(on)
	net:FireServer("sprint", on)
end

local function modelOf(inst)
	while inst and inst ~= workspace do
		if inst:IsA("Model") and inst:FindFirstChildOfClass("Humanoid") then
			return inst
		end
		inst = inst.Parent
	end
	return nil
end

local function tryCatch(target)
	if state.role ~= "Hunter" then
		return
	end
	if not target then
		-- touch: nearest person in front within range
		local char = player.Character
		local root = char and char:FindFirstChild("HumanoidRootPart")
		if not root then
			return
		end
		local best, bd = nil, Config.CATCH_RANGE + 1
		local function consider(m)
			local r = m:FindFirstChild("HumanoidRootPart")
			if r and m ~= char then
				local v = r.Position - root.Position
				local d = v.Magnitude
				if d < bd and (d < 2 or v.Unit:Dot(root.CFrame.LookVector) > 0.3) then
					best, bd = m, d
				end
			end
		end
		local npcs = workspace:FindFirstChild("NPCs")
		if npcs then
			for _, m in ipairs(npcs:GetChildren()) do
				consider(m)
			end
		end
		for _, p in ipairs(Players:GetPlayers()) do
			if p.Character then
				consider(p.Character)
			end
		end
		target = best
	end
	if target then
		net:FireServer("catch", target)
	end
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.LeftShift then
		setSprint(true)
	elseif input.KeyCode == Enum.KeyCode.Q then
		net:FireServer("sense")
	elseif input.UserInputType == Enum.UserInputType.MouseButton1 then
		tryCatch(modelOf(mouse.Target))
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.KeyCode == Enum.KeyCode.LeftShift then
		setSprint(false)
	end
end)
sprintBtn.MouseButton1Down:Connect(function()
	setSprint(true)
end)
sprintBtn.MouseButton1Up:Connect(function()
	setSprint(false)
end)
catchBtn.MouseButton1Click:Connect(function()
	tryCatch(nil)
end)
senseBtn.MouseButton1Click:Connect(function()
	net:FireServer("sense")
end)
nextBtn.MouseButton1Click:Connect(function()
	local alive = {}
	for _, p in ipairs(Players:GetPlayers()) do
		local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
		if p ~= player and h then
			table.insert(alive, h)
		end
	end
	if #alive > 0 then
		spectateIndex = spectateIndex % #alive + 1
		workspace.CurrentCamera.CameraSubject = alive[spectateIndex]
	end
end)

----------------------------------------------------------------------------------------------------
-- per-frame: HUD timer, Exposed highlight for the Hunter
----------------------------------------------------------------------------------------------------
local exposedHL = {}
local acc = 0
RunService.RenderStepped:Connect(function(dt)
	acc += dt
	if acc < 0.1 then
		return
	end
	acc = 0
	render()
	for _, p in ipairs(Players:GetPlayers()) do
		local c = p.Character
		if c then
			local want = state.role == "Hunter" and c:GetAttribute("Exposed") == true
			local h = exposedHL[c]
			if want and not h then
				h = Instance.new("Highlight")
				h.FillColor = COL.hunt
				h.FillTransparency = 0.6
				h.OutlineColor = COL.hunt
				h.Parent = c
				exposedHL[c] = h
			elseif not want and h then
				h:Destroy()
				exposedHL[c] = nil
			end
		end
	end
	for c, h in pairs(exposedHL) do
		if not c.Parent then
			h:Destroy()
			exposedHL[c] = nil
		end
	end
end)
