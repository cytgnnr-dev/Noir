-- BLEND IN - identical-looking characters for players and NPCs (colour-only outfits, no catalog assets)
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)

local Avatars = {}

local SHIRT_PARTS = { "UpperTorso", "LowerTorso", "LeftUpperArm", "LeftLowerArm", "RightUpperArm", "RightLowerArm" }
local PANTS_PARTS = { "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg", "RightLowerLeg", "RightFoot" }
local SKIN_PARTS = { "Head", "LeftHand", "RightHand" }

local ANIM = {
	walk = "rbxassetid://913402848", -- Roblox default R15 walk
	idle = "rbxassetid://507766388", -- Roblox default R15 idle
}

function Avatars.civilian(rng)
	local c = Config.CIVILIAN[rng:NextInteger(1, #Config.CIVILIAN)]
	local skin = Config.SKIN[rng:NextInteger(1, #Config.SKIN)]
	return { shirt = Color3.fromHex(c[1]), pants = Color3.fromHex(c[2]), skin = Color3.fromHex(skin) }
end

function Avatars.role(roleName, rng)
	local r = Config.ROLES[roleName]
	local skin = Config.SKIN[rng:NextInteger(1, #Config.SKIN)]
	return { shirt = r.shirt, pants = r.pants, skin = Color3.fromHex(skin) }
end

function Avatars.description(look)
	local d = Instance.new("HumanoidDescription")
	d.HeadColor = look.skin
	d.LeftArmColor = look.shirt
	d.RightArmColor = look.shirt
	d.TorsoColor = look.shirt
	d.LeftLegColor = look.pants
	d.RightLegColor = look.pants
	return d
end

-- recolour an existing R15 character (used for disguises); keeps the skin colour
function Avatars.paint(char, shirt, pants)
	for _, n in ipairs(SHIRT_PARTS) do
		local p = char:FindFirstChild(n)
		if p and p:IsA("BasePart") then
			p.Color = shirt
		end
	end
	for _, n in ipairs(PANTS_PARTS) do
		local p = char:FindFirstChild(n)
		if p and p:IsA("BasePart") then
			p.Color = pants
		end
	end
end

function Avatars.paintAll(char, look)
	Avatars.paint(char, look.shirt, look.pants)
	for _, n in ipairs(SKIN_PARTS) do
		local p = char:FindFirstChild(n)
		if p and p:IsA("BasePart") then
			p.Color = look.skin
		end
	end
	-- remove anything that could tell players apart (accessories, clothing, name display)
	for _, c in ipairs(char:GetChildren()) do
		if c:IsA("Accessory") or c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then
			c:Destroy()
		end
	end
	local hum = char:FindFirstChildOfClass("Humanoid")
	if hum then
		hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	end
end

function Avatars.setGroup(char, group)
	for _, p in ipairs(char:GetDescendants()) do
		if p:IsA("BasePart") then
			p.CollisionGroup = group
		end
	end
end

-- server-side NPC rig (same body as players)
function Avatars.makeNPC(look)
	local model = Players:CreateHumanoidModelFromDescription(Avatars.description(look), Enum.HumanoidRigType.R15)
	local old = model:FindFirstChild("Animate")
	if old then
		old:Destroy()
	end
	Avatars.paintAll(model, look)
	return model
end

-- call after the model is parented to Workspace (LoadAnimation needs the DataModel)
function Avatars.animate(model)
	local hum = model:FindFirstChildOfClass("Humanoid")
	local animator = hum:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = hum
	end
	local tracks = {}
	for k, id in pairs(ANIM) do
		local a = Instance.new("Animation")
		a.AnimationId = id
		local ok, t = pcall(function()
			return animator:LoadAnimation(a)
		end)
		if ok then
			t.Looped = true
			tracks[k] = t
		end
	end
	local current = nil
	local function play(k)
		if current == k then
			return
		end
		if current and tracks[current] then
			tracks[current]:Stop(0.2)
		end
		current = k
		if tracks[k] then
			tracks[k]:Play(0.2)
		end
	end
	hum.Running:Connect(function(speed)
		play(speed > 0.5 and "walk" or "idle")
	end)
	play("idle")
end

return Avatars
