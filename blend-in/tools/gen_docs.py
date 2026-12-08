#!/usr/bin/env python3
"""BLEND IN - document + plan generator.

Reads the validated master data in blend-in/data/*.csv and the hand-written area notes in
blend-in/docs_src/notes_<MAP>.txt and writes:
  docs/DOC0{3,4,5}_<MAP>_PART2_AREA_SHEETS*.md   per-area data sheets (floor plan, doors, objects,
                                                   hiding spots, objectives, waypoints, routes, notes)
  docs/DOC06_PART2_WAYPOINTS_<MAP>.md             full waypoint graph + routes
  docs/DOC09_PART{1,2,3}_OBJECTS_<MAP>.md         object inventory & placement database
  plans/<MAP>_<FLOOR>.svg                         top-down floor plans (north up)
Fails (exit 1) if any room has no notes entry, so no area can be skipped silently.
Run: python3 blend-in/tools/gen_docs.py   (after validate.py reports 0 errors)
"""
import csv, os, sys, fnmatch, html
from collections import defaultdict, OrderedDict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'docs')
PL = os.path.join(ROOT, 'plans')
SRC = os.path.join(ROOT, 'docs_src')
MAPS = OrderedDict([('MALL', ('DOC03', 'MEGA MALL')), ('HOTEL', ('DOC04', 'GRAND HOTEL')), ('MUSEUM', ('DOC05', 'THE MUSEUM'))])


def rd(n):
    with open(os.path.join(D, n), newline='') as f:
        return [r for r in csv.DictReader(f) if r.get('Map')]


def num(v):
    f = float(v)
    return int(f) if f == int(f) else f


floors = defaultdict(OrderedDict)
for r in rd('floors.csv'):
    floors[r['Map']][r['Floor']] = r
rooms = defaultdict(OrderedDict)
for r in rd('rooms.csv'):
    R = rooms[r['Map']].setdefault(r['RoomID'], dict(r, rects=[]))
    R['rects'].append(tuple(num(r[c]) for c in ('XMin', 'XMax', 'ZMin', 'ZMax')))
doors = rd('doors.csv')
links = rd('links.csv')
wps = rd('waypoints.csv')
routes = rd('routes.csv')
objs = []
for m in MAPS:
    p = os.path.join(D, f'objects_{m.lower()}.csv')
    if os.path.exists(p):
        with open(p, newline='') as f:
            objs += [r for r in csv.DictReader(f) if r.get('Map')]


def expand(o):
    n = int(o['Count'] or 1)
    out = []
    for i in range(n):
        x = float(o['X']) + i * float(o['StepX'] or 0)
        z = float(o['Z']) + i * float(o['StepZ'] or 0)
        sx, sz = float(o['SizeX']), float(o['SizeZ'])
        if int(float(o['RotY'] or 0)) % 180 == 90:
            sx, sz = sz, sx
        out.append((x, z, sx, sz))
    return out


def load_notes(m):
    p = os.path.join(SRC, f'notes_{m}.txt')
    notes, cur = OrderedDict(), None
    if not os.path.exists(p):
        return notes
    for line in open(p, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('@'):
            cur = line[1:].strip(); notes[cur] = OrderedDict()
        elif cur and len(line) > 2 and line[1] == ':' and line[0] in 'LMSHVTOX':
            notes[cur][line[0]] = line[2:].strip()
        elif cur and line.strip() and notes[cur]:
            k = list(notes[cur])[-1]; notes[cur][k] += ' ' + line.strip()
    return notes


LBL = OrderedDict([('O', 'Overview / layout'), ('L', 'Lighting'), ('M', 'Materials & colours'), ('S', 'Sound'),
                   ('H', 'Hunter opportunities'), ('V', 'Survivor opportunities'), ('T', 'Technical notes'),
                   ('X', 'Consistency notes')])
missing = []


def notes_for(notes, rid):
    for k, v in notes.items():
        if k == rid or ('*' in k and fnmatch.fnmatch(rid, k)):
            return k, v
    return None, None


def fmt_rect(t):
    return f'X {t[0]}..{t[1]}, Z {t[2]}..{t[3]}'


def area_sheets(m):
    doc, title = MAPS[m]
    notes = load_notes(m)
    by_room = defaultdict(list)
    for o in objs:
        if o['Map'] == m:
            by_room[o['Room']].append(o)
    wp_room = defaultdict(list)
    for w in wps:
        if w['Map'] == m:
            wp_room[w['Room']].append(w)
    wp_of = {w['WPID']: w['Room'] for w in wps if w['Map'] == m}
    route_room = defaultdict(list)
    for r in routes:
        if r['Map'] == m:
            for rid in OrderedDict.fromkeys(wp_of.get(s) for s in r['Sequence'].split()):
                route_room[rid].append(r['RouteID'])
    order = sorted(rooms[m].values(), key=lambda R: (R['Area'], list(floors[m]).index(R['Floors'].split('|')[0]) if R['Floors'].split('|')[0] in floors[m] else 0, R['RoomID']))
    parts, cur, cur_len, n_part = [], [], 0, 1
    seen_glob = set()
    for R in order:
        rid = R['RoomID']
        key, nt = notes_for(notes, rid)
        if nt is None:
            missing.append(f'{m}:{rid}')
            nt = {}
        s = []
        s.append(f'### {rid} - {R["Name"]}\n')
        rects = R['rects']
        area = sum((a[1] - a[0]) * (a[3] - a[2]) for a in rects)
        s.append(f'- **Area code:** {R["Area"]} | **Kind:** {R["Kind"]} | **Access:** {R["Access"]} | **Floors:** {R["Floors"].replace("|", ", ")}'
                 f' | **Floor Y:** {num(R["FloorY"])} | **Ceiling Y:** {num(R["CeilY"])} | **Clear height:** {num(float(R["CeilY"]) - float(R["FloorY"]))} studs')
        s.append(f'- **Floor plan (wall centrelines):** ' + ' + '.join(f'[{fmt_rect(t)}] ({num(t[1]-t[0])} x {num(t[3]-t[2])})' for t in rects)
                 + f' | **Floor area:** {num(area)} sq studs')
        ds = [d for d in doors if d['Map'] == m and rid in (d['RoomA'], d['RoomB'])]
        if ds:
            s.append('\n| Door | Floor | Wall | Position | W x H | Connects to | Type | Access | Exit |\n|---|---|---|---|---|---|---|---|---|')
            for d in ds:
                other = d['RoomB'] if d['RoomA'] == rid else d['RoomA']
                pos = f'X={d["Coord"]}, Z {num(float(d["Center"])-float(d["Width"])/2)}..{num(float(d["Center"])+float(d["Width"])/2)}' if d['Wall'] == 'X' else f'Z={d["Coord"]}, X {num(float(d["Center"])-float(d["Width"])/2)}..{num(float(d["Center"])+float(d["Width"])/2)}'
                s.append(f'| {d["DoorID"]} | {d["Floor"]} | {d["Wall"]} | {pos} | {d["Width"]} x {d["Height"]} | {other} | {d["Type"]} | {d["Access"]} | {d["ExitID"] or "-"} |')
        else:
            s.append('- **Doors:** none (open-air pad / reached only by links)')
        ls = [l for l in links if l['Map'] == m and rid in (l['RoomA'], l['RoomB'])]
        if ls:
            s.append('- **Vertical links:** ' + '; '.join(f'{l["LinkID"]} ({l["Type"]}, {l["RoomA"]} {l["FloorA"]} <-> {l["RoomB"]} {l["FloorB"]}, {l["Direction"]}{", " + l["Notes"] if l["Notes"] else ""})' for l in ls))
        ob = by_room.get(rid, [])
        if ob:
            s.append('\n| Object ID | Name | Category | Size (X x Y x Z) | Centre (X, Y, Z) | Rot | Material / Colour | Coll. | Interaction | Count / step |\n|---|---|---|---|---|---|---|---|---|---|')
            for o in ob:
                cnt = f'{o["Count"]} / ({o["StepX"]}, {o["StepZ"]})' if int(o['Count'] or 1) > 1 else '1'
                s.append(f'| {o["ObjID"]} | {o["Name"]} | {o["Category"]} | {o["SizeX"]} x {o["SizeY"]} x {o["SizeZ"]} | ({o["X"]}, {o["Y"]}, {o["Z"]}) | {o["RotY"]} | {o["Material"]} {o["Color"]} | {o["Collide"]} | {o["Interact"] or "-"} | {cnt} |')
            hides = [o for o in ob if o['Category'] == 'Hide']
            objv = [o for o in ob if o['Category'] == 'Objective']
            dis = [o for o in ob if o['Script'] == 'DisguiseUniform' or o['Interact'] in ('TakeTowel', 'TakeRobe')]
            s.append('- **Hiding spots:** ' + ('; '.join(f'{o["ObjID"]} ({o["Interact"]}, x{o["Count"]})' for o in hides) if hides else 'none (blend in with NPCs only)'))
            if objv:
                s.append('- **Objectives / interactables:** ' + '; '.join(f'{o["ObjID"]} - {o["Notes"] or o["Interact"]}' for o in objv))
            if dis:
                s.append('- **Disguise pickups:** ' + '; '.join(f'{o["ObjID"]} ({o["Notes"] or o["Interact"]})' for o in dis))
        else:
            s.append('- **Objects:** none placed in data (circulation space; dressing only via notes)')
        w = wp_room.get(rid, [])
        if w:
            s.append('- **NPC waypoints:** ' + '; '.join(f'{x["WPID"]} ({x["Floor"]} {x["X"]},{x["Z"]}) [{x["Tags"]}]' for x in w))
        else:
            s.append('- **NPC waypoints:** none (NPCs do not enter; player-only space)')
        if route_room.get(rid):
            s.append('- **NPC routes through this area:** ' + ', '.join(route_room[rid]))
        if key and '*' in key:
            s.append(f'- **Notes:** shared template notes "{key}" (see first room of the group)' if key in seen_glob else '')
        if not (key and '*' in key and key in seen_glob):
            for k, lab in LBL.items():
                if nt.get(k):
                    s.append(f'- **{lab}:** {nt[k]}')
        if key and '*' in key:
            seen_glob.add(key)
        block = '\n'.join(x for x in s if x) + '\n'
        if cur_len + len(block) > 90000 and cur:
            parts.append(cur); cur, cur_len = [], 0
        cur.append(block); cur_len += len(block)
    parts.append(cur)
    total = len(parts)
    for i, p in enumerate(parts, 1):
        name = f'{doc}_{m}_PART2_AREA_SHEETS_{chr(64 + i)}.md'
        hdr = (f'# {doc} {title} - Part 2{chr(64 + i)} of {total}: Area Data Sheets\n\n'
               f'Status: **Specified** (generated from validated master data; validator 0 errors). Not implemented, not tested.\n'
               f'Generated by `tools/gen_docs.py` from `data/*.csv` + `docs_src/notes_{m}.txt`. Do not edit by hand; edit the sources and regenerate.\n'
               f'Coordinates in studs; Y up; -Z = north. Object positions are part centres. Rot = RotY in degrees (0 = front faces -Z).\n\n')
        open(os.path.join(OUT, name), 'w').write(hdr + '\n'.join(p))
        print('wrote', name)


def waypoint_doc(m):
    doc, title = MAPS[m]
    s = [f'# DOC06 NPC & Pathfinding - Part 2: Waypoint Graph & Routes - {title}\n',
         'Status: **Specified** (generated; every edge checked by validate.py: stays inside rooms, crosses walls only through doors with 0.9-stud margin, keeps 1-stud NPC radius from colliding objects; cross-floor edges only via links). Not implemented, not tested.\n',
         'Links are bidirectional unless prefixed with `>`. Floor Y: ' + ', '.join(f'{f}={floors[m][f]["Y"]}' for f in floors[m]) + '.\n',
         '\n| WPID | Floor | X | Z | Room | Tags | Links |\n|---|---|---|---|---|---|---|']
    n = 0
    for w in wps:
        if w['Map'] == m:
            s.append(f'| {w["WPID"]} | {w["Floor"]} | {w["X"]} | {w["Z"]} | {w["Room"]} | {w["Tags"]} | {w["Links"]} |'); n += 1
    s.append(f'\nTotal waypoints: {n}\n\n## Routes\n\n| RouteID | Name | Length (wps) | Sequence |\n|---|---|---|---|')
    for r in routes:
        if r['Map'] == m:
            s.append(f'| {r["RouteID"]} | {r["Name"]} | {len(r["Sequence"].split())} | {r["Sequence"]} |')
    name = f'DOC06_PART2_WAYPOINTS_{m}.md'
    open(os.path.join(OUT, name), 'w').write('\n'.join(s) + '\n')
    print('wrote', name)


def objects_doc(m, part):
    doc, title = MAPS[m]
    mo = [o for o in objs if o['Map'] == m]
    cats = defaultdict(int)
    for o in mo:
        cats[o['Category']] += int(o['Count'] or 1)
    s = [f'# DOC09 Object Inventory & Placement Database - Part {part}: {title}\n',
         'Status: **Specified**. Source of truth: `data/objects_' + m.lower() + '.csv` (this file is generated). Not implemented, not tested.\n',
         f'Rows: {len(mo)} | Instances after Count expansion: {sum(cats.values())}\n',
         '\n## Instances per category\n\n| Category | Instances |\n|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(cats.items())]
    s.append('\n## Placement table\n\nColumns as in the CSV. Y = centre height. Collide: Y = solid, N = non-colliding, P = players pass, NPC avoid / water.\n\n'
             '| ObjID | Room | Name | Cat | Size X,Y,Z | Pos X,Y,Z | Rot | Material | Colour | Coll | Interact | Script | Count | Step X,Z | Notes |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for o in mo:
        s.append('| ' + ' | '.join([o['ObjID'], o['Room'], o['Name'], o['Category'], f'{o["SizeX"]},{o["SizeY"]},{o["SizeZ"]}', f'{o["X"]},{o["Y"]},{o["Z"]}', o['RotY'], o['Material'], o['Color'], o['Collide'], o['Interact'] or '-', o['Script'] or '-', o['Count'], f'{o["StepX"]},{o["StepZ"]}', (o['Notes'] or '').replace('|', '/')]) + ' |')
    name = f'DOC09_PART{part}_OBJECTS_{m}.md'
    open(os.path.join(OUT, name), 'w').write('\n'.join(s) + '\n')
    print('wrote', name)


ACC = {'Public': '#e9f2fb', 'Staff': '#fdf1dc', 'Restricted': '#f9dede', 'Escape': '#e2f6e6', 'Locked': '#eeeeee'}


def svg(m):
    mb = [r for r in rd('maps.csv') if r['Map'] == m][0]
    X0, X1, Z0, Z1 = (float(mb[k]) for k in ('XMin', 'XMax', 'ZMin', 'ZMax'))
    S, pad = 3, 30
    W, H = (X1 - X0) * S + 2 * pad, (Z1 - Z0) * S + 2 * pad + 30
    tx = lambda x: pad + (x - X0) * S
    tz = lambda z: pad + 30 + (z - Z0) * S
    for fl in floors[m]:
        if fl == 'EXT':
            continue
        fy = float(floors[m][fl]['Y'])
        g = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" font-family="Arial" font-size="9">',
             f'<rect width="100%" height="100%" fill="#ffffff"/>',
             f'<text x="{pad}" y="20" font-size="16" font-weight="bold">BLEND IN - {MAPS[m][1]} - floor {fl} (Y={num(fy)}) - north up, 1 stud = {S} px, grid 10 studs</text>']
        for gx in range(int(X0), int(X1) + 1, 10):
            g.append(f'<line x1="{tx(gx)}" y1="{tz(Z0)}" x2="{tx(gx)}" y2="{tz(Z1)}" stroke="{"#cfd6de" if gx % 50 == 0 else "#f0f2f5"}" stroke-width="0.5"/>')
        for gz in range(int(Z0), int(Z1) + 1, 10):
            g.append(f'<line x1="{tx(X0)}" y1="{tz(gz)}" x2="{tx(X1)}" y2="{tz(gz)}" stroke="{"#cfd6de" if gz % 50 == 0 else "#f0f2f5"}" stroke-width="0.5"/>')
        g.append(f'<text x="{tx(0)+2}" y="{tz(0)-2}" fill="#999">0,0</text>')
        shown = []
        for R in rooms[m].values():
            fls = R['Floors'].split('|')
            if fl in fls or (R['Kind'] == 'Exterior' and fl == 'GF'):
                shown.append(R['RoomID'])
                for (a, b, c, d) in R['rects']:
                    g.append(f'<rect x="{tx(a)}" y="{tz(c)}" width="{(b-a)*S}" height="{(d-c)*S}" fill="{ACC.get(R["Access"], "#fff")}" stroke="#333" stroke-width="1.2"/>')
        for R in rooms[m].values():
            if R['RoomID'] in shown:
                a, b, c, d = max(R['rects'], key=lambda t: (t[1] - t[0]) * (t[3] - t[2]))
                g.append(f'<text x="{tx((a+b)/2)}" y="{tz((c+d)/2)}" text-anchor="middle" fill="#234" font-size="8">{html.escape(R["RoomID"].split("_", 1)[1])}</text>')
        for d in doors:
            if d['Map'] != m or not (d['Floor'] == fl):
                continue
            c, w, k = float(d['Center']), float(d['Width']), float(d['Coord'])
            col = {'Public': '#2a9d3c', 'Staff': '#e08a00', 'Restricted': '#c0392b', 'Locked': '#7d3cc0'}.get(d['Access'], '#2a9d3c')
            if d['Wall'] == 'X':
                g.append(f'<line x1="{tx(k)}" y1="{tz(c-w/2)}" x2="{tx(k)}" y2="{tz(c+w/2)}" stroke="{col}" stroke-width="4"/>')
                g.append(f'<text x="{tx(k)+3}" y="{tz(c)}" fill="{col}" font-size="7">{d["DoorID"]}</text>')
            else:
                g.append(f'<line x1="{tx(c-w/2)}" y1="{tz(k)}" x2="{tx(c+w/2)}" y2="{tz(k)}" stroke="{col}" stroke-width="4"/>')
                g.append(f'<text x="{tx(c)}" y="{tz(k)-3}" fill="{col}" font-size="7" text-anchor="middle">{d["DoorID"]}</text>')
        for o in objs:
            if o['Map'] != m:
                continue
            y0 = float(o['Y']) - float(o['SizeY']) / 2
            R = rooms[m].get(o['Room'])
            if not R:
                continue
            ofl = R['Floors'].split('|')
            if R['Kind'] == 'Exterior':
                if fl != 'GF':
                    continue
            elif fl not in ofl:
                continue
            elif len(ofl) > 1 and not (fy - 1 <= y0 < fy + float(floors[m][fl]['Height'])):
                continue
            if o['Category'] in ('Ceiling', 'Hanging'):
                for (x, z, sx, sz) in expand(o):
                    g.append(f'<rect x="{tx(x-sx/2)}" y="{tz(z-sz/2)}" width="{sx*S}" height="{sz*S}" fill="none" stroke="#888" stroke-width="0.6" stroke-dasharray="2,2"><title>{html.escape(o["ObjID"] + " (overhead) " + o["Name"])}</title></rect>')
                continue
            fill = {'Hide': '#8e44ad', 'Objective': '#e74c3c', 'Spawn': '#27ae60', 'EscapeZone': '#2ecc71', 'Water': '#5dade2', 'NPCSpawn': '#95a5a6'}.get(o['Category'], '#7f8c8d')
            op = '0.85' if o['Collide'] in ('Y', 'P') else '0.25'
            for (x, z, sx, sz) in expand(o):
                g.append(f'<rect x="{tx(x-sx/2)}" y="{tz(z-sz/2)}" width="{sx*S}" height="{sz*S}" fill="{fill}" fill-opacity="{op}" stroke="#222" stroke-width="0.3"><title>{html.escape(o["ObjID"] + " " + o["Name"])}</title></rect>')
        P = {w['WPID']: w for w in wps if w['Map'] == m}
        for w in P.values():
            if w['Floor'] != fl:
                continue
            for t in w['Links'].split():
                t = t.lstrip('>')
                q = P.get(t)
                if q and q['Floor'] == fl:
                    g.append(f'<line x1="{tx(float(w["X"]))}" y1="{tz(float(w["Z"]))}" x2="{tx(float(q["X"]))}" y2="{tz(float(q["Z"]))}" stroke="#1f6fd1" stroke-width="0.8" stroke-dasharray="3,2"/>')
            g.append(f'<circle cx="{tx(float(w["X"]))}" cy="{tz(float(w["Z"]))}" r="2.2" fill="#1f6fd1"><title>{w["WPID"]}</title></circle>')
        g.append(f'<g transform="translate({W-260},{H-120})" font-size="10"><rect width="250" height="110" fill="#fff" stroke="#999"/>'
                 '<rect x="8" y="8" width="12" height="8" fill="#e9f2fb" stroke="#333"/><text x="26" y="16">Public room</text>'
                 '<rect x="8" y="22" width="12" height="8" fill="#fdf1dc" stroke="#333"/><text x="26" y="30">Staff room</text>'
                 '<rect x="8" y="36" width="12" height="8" fill="#f9dede" stroke="#333"/><text x="26" y="44">Restricted room</text>'
                 '<rect x="8" y="50" width="12" height="8" fill="#e2f6e6" stroke="#333"/><text x="26" y="58">Exterior / escape</text>'
                 '<rect x="130" y="8" width="12" height="8" fill="#8e44ad"/><text x="148" y="16">Hiding spot</text>'
                 '<rect x="130" y="22" width="12" height="8" fill="#e74c3c"/><text x="148" y="30">Objective</text>'
                 '<rect x="130" y="36" width="12" height="8" fill="#27ae60"/><text x="148" y="44">Spawn</text>'
                 '<circle cx="136" cy="54" r="3" fill="#1f6fd1"/><text x="148" y="58">NPC waypoint</text>'
                 '<line x1="8" y1="76" x2="20" y2="76" stroke="#2a9d3c" stroke-width="4"/><text x="26" y="80">Door public</text>'
                 '<line x1="8" y1="92" x2="20" y2="92" stroke="#e08a00" stroke-width="4"/><text x="26" y="96">Door staff</text>'
                 '<line x1="130" y1="76" x2="142" y2="76" stroke="#c0392b" stroke-width="4"/><text x="148" y="80">Door restricted</text>'
                 '<line x1="130" y1="92" x2="142" y2="92" stroke="#7d3cc0" stroke-width="4"/><text x="148" y="96">Door locked/exit</text></g>')
        g.append('</svg>')
        name = f'{m}_{fl}.svg'
        open(os.path.join(PL, name), 'w').write('\n'.join(g))
        print('wrote plans/' + name)


os.makedirs(OUT, exist_ok=True)
os.makedirs(PL, exist_ok=True)
for f in os.listdir(OUT):
    if '_PART2_AREA_SHEETS_' in f or f.startswith('DOC06_PART2_') or (f.startswith('DOC09_PART') and '_OBJECTS_' in f):
        os.remove(os.path.join(OUT, f))
for i, m in enumerate(MAPS, 1):
    area_sheets(m)
    waypoint_doc(m)
    objects_doc(m, i)
    svg(m)
if missing:
    print('MISSING NOTES for', len(missing), 'rooms:', ' '.join(missing))
    sys.exit(1)
print('OK: every room has notes')
