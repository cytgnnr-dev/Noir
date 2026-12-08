#!/usr/bin/env python3
"""BLEND IN - UI wireframe generator (DOC08). Writes ui/<SCREEN>_<DEVICE>.svg.
Layouts are in scale units (0..1 of the screen) like Roblox UDim2 scale, so the same table
drives PC (1280x720) and phone landscape (844x390). Safe-area inset 16 px.
Wireframes only: grey boxes + labels, no final art."""
import os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'ui')
DEV = {'PC': (1280, 720), 'PHONE': (844, 390)}
C = {'panel': '#1B1E24', 'surv': '#2F80ED', 'hunt': '#E74C3C', 'prog': '#F2994A', 'txt': '#FFFFFF', 'sub': '#B8BDC4', 'ok': '#27AE60'}

# element: (x, y, w, h, label, colour, devices)   devices: 'both' | 'PC' | 'PHONE'
SCREENS = {
    'LOBBY': [
        (0.35, 0.03, 0.30, 0.09, 'Next round in 00:20  |  9 / 12 players (min 8)', 'panel', 'both'),
        (0.02, 0.03, 0.20, 0.07, 'Coins 1,240  |  Lv 7 [xp bar]', 'panel', 'both'),
        (0.76, 0.03, 0.22, 0.09, 'Hunter chance 11 %  [opt-out toggle]', 'panel', 'both'),
        (0.02, 0.82, 0.16, 0.13, 'LOCKER (lobby cosmetics)', 'surv', 'both'),
        (0.62, 0.62, 0.36, 0.33, 'HOW TO PLAY  < 1/4 >  Blend - Objectives - Hide - Escape', 'panel', 'both'),
    ],
    'VOTE': [
        (0.40, 0.03, 0.20, 0.08, 'VOTE  00:10 (timer ring)', 'panel', 'both'),
        (0.05, 0.18, 0.28, 0.62, 'MEGA MALL\n2 floors\nvotes ||||  4', 'surv', 'both'),
        (0.36, 0.18, 0.28, 0.62, 'GRAND HOTEL\n5 levels\nvotes ||  2', 'panel', 'both'),
        (0.67, 0.18, 0.28, 0.62, 'THE MUSEUM\n3 levels\nvotes |||  3', 'panel', 'both'),
        (0.30, 0.85, 0.40, 0.08, 'Tie -> "Random pick: ..." banner', 'panel', 'both'),
    ],
    'ROLE_REVEAL': [
        (0.10, 0.25, 0.80, 0.50, 'YOU ARE A SURVIVOR\nBlend in. Complete objectives. Escape.\n(Hunter variant: red, "Find them. Don\'t tag the innocent.")', 'surv', 'both'),
    ],
    'HUD_SURVIVOR': [
        (0.40, 0.02, 0.20, 0.07, 'MAIN  2:59', 'panel', 'both'),
        (0.33, 0.10, 0.34, 0.04, 'PROGRESS [######----] 60 %', 'prog', 'both'),
        (0.02, 0.02, 0.26, 0.20, 'EVENT FEED\nObjective done: Reset the router\nA survivor was caught (7 left)', 'panel', 'both'),
        (0.74, 0.18, 0.24, 0.36, 'OBJECTIVES (tap = arrow)\n[ ] Generator - Mech room\n[x] Router - Elec. stock\n[ ] Gas valve - Kitchen 3\n...', 'panel', 'both'),
        (0.45, 0.78, 0.10, 0.17, 'SUSPICION\n(eye ring 0-100)', 'panel', 'both'),
        (0.02, 0.80, 0.12, 0.15, 'DISGUISE\nSTAFF', 'panel', 'both'),
        (0.40, 0.45, 0.20, 0.10, 'Prompt: [E] Hold - Restart (ring)', 'ok', 'both'),
        (0.86, 0.58, 0.12, 0.19, 'SPRINT', 'surv', 'PHONE'),
        (0.86, 0.80, 0.12, 0.19, 'EMOTES', 'panel', 'PHONE'),
        (0.72, 0.80, 0.12, 0.19, 'INTERACT', 'ok', 'PHONE'),
        (0.03, 0.45, 0.18, 0.30, 'THUMBSTICK', 'panel', 'PHONE'),
        (0.80, 0.88, 0.18, 0.07, '[G] Emotes  [Shift] Sprint', 'panel', 'PC'),
    ],
    'HUD_HUNTER': [
        (0.40, 0.02, 0.20, 0.07, 'MAIN  2:59', 'panel', 'both'),
        (0.33, 0.10, 0.34, 0.04, 'ESCAPE PROGRESS 60 %', 'prog', 'both'),
        (0.76, 0.02, 0.22, 0.08, 'Survivors 8 / 10  |  Escaped 1', 'hunt', 'both'),
        (0.78, 0.14, 0.20, 0.30, 'OBJECTIVES (names only)\nRestart generator\nReset router\n...', 'panel', 'both'),
        (0.02, 0.02, 0.26, 0.20, 'EVENT FEED', 'panel', 'both'),
        (0.45, 0.40, 0.10, 0.10, 'LOUD PING\nicon 3 s', 'prog', 'both'),
        (0.84, 0.62, 0.14, 0.24, 'CATCH\n(cooldown ring;\nlocked after 3 false tags)', 'hunt', 'PHONE'),
        (0.69, 0.67, 0.13, 0.19, 'SPRINT SENSE\n45 s', 'panel', 'PHONE'),
        (0.03, 0.45, 0.18, 0.30, 'THUMBSTICK', 'panel', 'PHONE'),
        (0.70, 0.86, 0.28, 0.08, '[LMB] Catch  [Q] Sprint Sense  [E] Search', 'panel', 'PC'),
    ],
    'HUNTER_CAMERAS': [
        (0.02, 0.05, 0.70, 0.75, 'CAMERA VIEW (large)\n"LOOPED" static if CCTV objective active', 'panel', 'both'),
        (0.74, 0.05, 0.24, 0.12, 'CAM 1', 'panel', 'both'), (0.74, 0.19, 0.24, 0.12, 'CAM 2', 'panel', 'both'),
        (0.74, 0.33, 0.24, 0.12, 'CAM 3', 'panel', 'both'), (0.74, 0.47, 0.24, 0.12, 'CAM 4', 'panel', 'both'),
        (0.74, 0.61, 0.24, 0.12, 'CAM 5', 'panel', 'both'), (0.74, 0.75, 0.24, 0.12, 'CAM 6', 'panel', 'both'),
        (0.02, 0.84, 0.20, 0.10, 'EXIT CAMERAS', 'hunt', 'both'),
    ],
    'HUNTER_HIDING_PHASE': [
        (0.20, 0.35, 0.60, 0.30, 'Survivors are hiding...  0:30\n(full black overlay, ambience audio only)', 'panel', 'both'),
    ],
    'ESCAPE_BANNER': [
        (0.00, 0.15, 1.00, 0.14, 'EXITS OPEN  -  Main entrance | Loading dock | ...  (alarm)', 'prog', 'both'),
        (0.40, 0.02, 0.20, 0.07, 'ESCAPE  0:45', 'hunt', 'both'),
        (0.47, 0.40, 0.06, 0.10, '-> arrow\n(survivors)', 'ok', 'both'),
    ],
    'SPECTATOR': [
        (0.25, 0.03, 0.50, 0.08, 'You were caught by the Hunter in Food Court Seating Hall', 'hunt', 'both'),
        (0.02, 0.60, 0.26, 0.35, 'SPECTATOR CHAT\n(spectators only)', 'panel', 'both'),
        (0.40, 0.85, 0.20, 0.09, '< Follow: Player 3 >  | Free cam', 'panel', 'both'),
    ],
    'RESULTS': [
        (0.20, 0.05, 0.60, 0.15, 'SURVIVORS WIN  (or HUNTER WINS / DRAW)', 'surv', 'both'),
        (0.10, 0.25, 0.50, 0.60, 'STATS\nEscaped 6 / 10  Caught 4\nObjectives 6 / 7  False tags 3\nPer-player rows...', 'panel', 'both'),
        (0.63, 0.25, 0.27, 0.30, 'REWARDS\n+30 win  +25 escape\n+10 x objectives\nXP bar', 'prog', 'both'),
        (0.63, 0.60, 0.27, 0.11, 'Back to lobby in 0:10', 'panel', 'both'),
        (0.63, 0.74, 0.27, 0.11, 'REPORT', 'hunt', 'both'),
    ],
    'SETTINGS': [
        (0.25, 0.08, 0.50, 0.84, 'SETTINGS\nGraphics: Auto / Low / High\nMaster / Music / SFX volume\nCamera sensitivity\nHunter opt-out\nReduce flashing lights\nColour-blind mode', 'panel', 'both'),
    ],
}


def svg(name, dev):
    W, H = DEV[dev]
    inset = 16
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Arial">',
         f'<rect width="{W}" height="{H}" fill="#6b7a86"/>',
         f'<text x="{W/2}" y="{H/2}" text-anchor="middle" fill="#8996a1" font-size="{H/12:.0f}">(3D game view)</text>',
         f'<rect x="{inset}" y="{inset}" width="{W-2*inset}" height="{H-2*inset}" fill="none" stroke="#ffd54f" stroke-dasharray="6,4"/>']
    fs = 13 if dev == 'PC' else 10
    for x, y, w, h, label, col, devs in SCREENS[name]:
        if devs not in ('both', dev):
            continue
        X, Y = inset + x * (W - 2 * inset), inset + y * (H - 2 * inset)
        Wd, Hd = w * (W - 2 * inset), h * (H - 2 * inset)
        g.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{Wd:.1f}" height="{Hd:.1f}" rx="6" fill="{C[col]}" fill-opacity="0.88" stroke="#ffffff" stroke-opacity="0.4"/>')
        lines = label.split('\n')
        for i, ln in enumerate(lines):
            ty = Y + Hd / 2 + (i - (len(lines) - 1) / 2) * (fs + 3) + fs / 3
            g.append(f'<text x="{X + Wd/2:.1f}" y="{ty:.1f}" text-anchor="middle" fill="#fff" font-size="{fs}">{html.escape(ln)}</text>')
    g.append(f'<text x="{inset+4}" y="{H-inset-4}" fill="#ffd54f" font-size="11">BLEND IN wireframe {name} {dev} {W}x{H} - yellow = safe area - DOC08</text></svg>')
    return '\n'.join(g)


os.makedirs(OUT, exist_ok=True)
n = 0
for s in SCREENS:
    for d in DEV:
        open(os.path.join(OUT, f'{s}_{d}.svg'), 'w').write(svg(s, d)); n += 1
print('wrote', n, 'wireframes to ui/')
# self-check: phone touch targets >= 64 px (DOC08 9 / DOC01 9)
W, H = DEV['PHONE']
for name, els in SCREENS.items():
    for x, y, w, h, label, col, devs in els:
        if devs == 'PHONE' and min(w * (W - 32), h * (H - 32)) < 64:
            raise SystemExit(f'touch target too small: {name} {label!r}')
print('phone touch targets >= 64 px: OK')
