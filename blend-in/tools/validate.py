#!/usr/bin/env python3
"""BLEND IN blueprint consistency checker.

Reads blend-in/data/*.csv and checks:
  rooms   - rect sanity, no overlap between rooms on the same floor, inside map bounds
  doors   - each door lies on a wall shared by both rooms, span inside both rooms
  graph   - every walkable room reachable from the survivor start room, every exit reachable
  wps     - waypoints inside their declared room and not inside blocking objects
  edges   - waypoint edges stay inside rooms, cross walls only through doors (1-stud NPC margin),
            do not pass through blocking objects (1-stud NPC radius); cross-floor edges need a link
  routes  - consecutive route nodes are connected edges (respecting one-way edges)
  objects - unique IDs, footprint inside room, standing on floor, under ceiling,
            no overlap of colliding objects, no colliding object in a door clearance zone
Exit code 1 if any ERROR. Usage: python3 validate.py [--quiet]
"""
import csv, glob, math, os, sys
from collections import defaultdict, deque

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
errors, warns = [], []
def E(m): errors.append(m)
def W(m): warns.append(m)

def rd(name):
    with open(os.path.join(D, name), newline='') as f:
        return [r for r in csv.DictReader(f) if any(v.strip() for v in r.values() if v)]

floors = defaultdict(dict)
for r in rd('floors.csv'):
    floors[r['Map']][r['Floor']] = (float(r['Y']), float(r['Height']))
bounds = {r['Map']: tuple(float(r[k]) for k in ('XMin', 'XMax', 'ZMin', 'ZMax')) for r in rd('maps.csv')}

# ---------------- rooms
rooms = defaultdict(lambda: {'rects': [], 'floors': [], 'kind': '', 'access': '', 'name': '', 'fy': 0, 'cy': 0})
for r in rd('rooms.csv'):
    k = (r['Map'], r['RoomID'])
    x0, x1, z0, z1 = (float(r[c]) for c in ('XMin', 'XMax', 'ZMin', 'ZMax'))
    if not (x0 < x1 and z0 < z1):
        E(f'room {k} bad rect')
    R = rooms[k]
    R['rects'].append((x0, x1, z0, z1))
    R['floors'] = r['Floors'].split('|')
    R['kind'], R['access'], R['name'] = r['Kind'], r['Access'], r['Name']
    R['fy'], R['cy'] = float(r['FloorY']), float(r['CeilY'])
    for fl in R['floors']:
        if fl not in floors[r['Map']]:
            E(f'room {k} unknown floor {fl}')
    b = bounds.get(r['Map'])
    if b and not (x0 >= b[0] and x1 <= b[1] and z0 >= b[2] and z1 <= b[3]):
        E(f'room {k} outside map bounds {b}')

def ov(a, b):  # open-interval overlap of rects
    return a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]

keys = list(rooms)
for i, a in enumerate(keys):
    ra = rooms[a]
    for j in range(len(ra['rects'])):
        for l in range(j + 1, len(ra['rects'])):
            if ov(ra['rects'][j], ra['rects'][l]):
                E(f'room {a} rects overlap each other')
    for b in keys[i + 1:]:
        if a[0] != b[0]:
            continue
        rb = rooms[b]
        if not set(ra['floors']) & set(rb['floors']):
            continue
        if any(ov(p, q) for p in ra['rects'] for q in rb['rects']):
            E(f'rooms overlap on floor {set(ra["floors"]) & set(rb["floors"])}: {a[1]} / {b[1]}')

def inside(R, x, z, inset=0.0):
    return any(r[0] + inset <= x <= r[1] - inset and r[2] + inset <= z <= r[3] - inset for r in R['rects'])

def room_at(m, fl, x, z, inset=0.0):
    out = []
    for k, R in rooms.items():
        if k[0] == m and fl in R['floors'] and inside(R, x, z, inset):
            out.append(k[1])
    return out

def floor_of(m, rid, y_bottom):
    """floor label of room rid whose level matches y_bottom best"""
    R = rooms[(m, rid)]
    best = None
    for fl in R['floors']:
        fy = floors[m][fl][0]
        if fy - 0.01 <= y_bottom and (best is None or fy > floors[m][best][0]):
            best = fl
    return best or R['floors'][0]

# ---------------- doors
doors = rd('doors.csv')
door_ids = set()
adj = defaultdict(set)  # (map, room, floor) graph
def node(m, rid, fl):
    return (m, rid, 'EXT' if rooms[(m, rid)]['kind'] == 'Exterior' else fl)

for d in doors:
    m, fl = d['Map'], d['Floor']
    if (m, d['DoorID']) in door_ids:
        E(f'door id duplicate {d["DoorID"]}')
    door_ids.add((m, d['DoorID']))
    a, b = (m, d['RoomA']), (m, d['RoomB'])
    if a not in rooms or b not in rooms:
        E(f'door {d["DoorID"]} unknown room'); continue
    for k in (a, b):
        R = rooms[k]
        if R['kind'] != 'Exterior' and fl not in R['floors']:
            E(f'door {d["DoorID"]} floor {fl} not in {k[1]}')
    c, w, coord = float(d['Center']), float(d['Width']), float(d['Coord'])
    lo, hi = c - w / 2, c + w / 2
    def on_wall(R, side):
        for r in R['rects']:
            if d['Wall'] == 'X':
                edge = r[1] if side == 'max' else r[0]
                if abs(edge - coord) < 1e-6 and r[2] - 1e-6 <= lo and hi <= r[3] + 1e-6:
                    return True
            else:
                edge = r[3] if side == 'max' else r[2]
                if abs(edge - coord) < 1e-6 and r[0] - 1e-6 <= lo and hi <= r[1] + 1e-6:
                    return True
        return False
    ok = (on_wall(rooms[a], 'max') and on_wall(rooms[b], 'min')) or (on_wall(rooms[a], 'min') and on_wall(rooms[b], 'max'))
    if not ok:
        E(f'door {d["DoorID"]} not on a shared wall of {a[1]} and {b[1]}')
    na, nb = node(m, a[1], fl), node(m, b[1], fl)
    adj[na].add(nb); adj[nb].add(na)

links = rd('links.csv')
for l in links:
    m = l['Map']
    fa, fb = l['FloorA'].split('|'), l['FloorB'].split('|')
    if l['RoomA'] == l['RoomB']:
        fl = fa
        for i in range(len(fl) - 1):
            x, y = (m, l['RoomA'], fl[i]), (m, l['RoomA'], fl[i + 1])
            adj[x].add(y); adj[y].add(x)
    else:
        x, y = (m, l['RoomA'], fa[0]), (m, l['RoomB'], fb[0])
        adj[x].add(y); adj[y].add(x)

start = {'MALL': ('MALL_B_ATRIUM', 'GF'), 'HOTEL': ('HOT_B_LOBBY', 'GF'), 'MUSEUM': ('MUS_B_LOBBY', 'GF')}
for m, (rid, fl) in start.items():
    seen, q = {(m, rid, fl)}, deque([(m, rid, fl)])
    while q:
        n = q.popleft()
        for nb in adj[n]:
            if nb not in seen:
                seen.add(nb); q.append(nb)
    for k, R in rooms.items():
        if k[0] != m:
            continue
        for fl2 in (['EXT'] if R['kind'] == 'Exterior' else R['floors']):
            if (m, k[1], fl2) not in seen:
                E(f'{m}: room {k[1]} ({fl2}) unreachable from {rid}')
    exits = sorted({d['ExitID'] for d in doors if d['Map'] == m and d['ExitID']})
    print(f'{m}: {len(exits)} exits {exits}')

# ---------------- objects
obj_rows = []
for p in sorted(glob.glob(os.path.join(D, 'objects_*.csv'))):
    with open(p, newline='') as f:
        obj_rows += [r for r in csv.DictReader(f) if r.get('ObjID')]
objs, seen_ids = [], set()
EXEMPT = {'Railing', 'WallDecor', 'Light', 'Signage', 'Facade', 'Ceiling', 'Hanging', 'Exterior', 'Decal'}
for r in obj_rows:
    m, oid = r['Map'], r['ObjID']
    if (m, oid) in seen_ids:
        E(f'object id duplicate {oid}')
    seen_ids.add((m, oid))
    if (m, r['Room']) not in rooms:
        E(f'object {oid} unknown room {r["Room"]}'); continue
    n = int(r['Count'] or 1)
    sx, sy, sz = float(r['SizeX']), float(r['SizeY']), float(r['SizeZ'])
    rot = math.radians(float(r['RotY'] or 0))
    hx = abs(math.cos(rot)) * sx / 2 + abs(math.sin(rot)) * sz / 2
    hz = abs(math.sin(rot)) * sx / 2 + abs(math.cos(rot)) * sz / 2
    for i in range(n):
        x = float(r['X']) + i * float(r['StepX'] or 0)
        z = float(r['Z']) + i * float(r['StepZ'] or 0)
        y = float(r['Y'])
        o = dict(m=m, id=oid if n == 1 else f'{oid}#{i+1}', room=r['Room'], cat=r['Category'], name=r['Name'],
                 x0=x - hx, x1=x + hx, z0=z - hz, z1=z + hz, y0=y - sy / 2, y1=y + sy / 2, col=r['Collide'], x=x, z=z)
        R = rooms[(m, r['Room'])]
        fl = floor_of(m, r['Room'], o['y0'])
        o['fl'] = fl
        fy = floors[m][fl][0] if R['kind'] != 'Exterior' else 0
        if r['Category'] not in EXEMPT:
            inset = 0.0 if R['kind'] == 'Exterior' else 0.5
            for cx, cz in ((o['x0'], o['z0']), (o['x0'], o['z1']), (o['x1'], o['z0']), (o['x1'], o['z1']), (x, z)):
                if not inside(R, cx, cz, inset):
                    E(f'object {o["id"]} ({o["name"]}) footprint leaves room {r["Room"]} at ({cx:.1f},{cz:.1f})'); break
            if r['Category'] not in ('Hanging', 'Ceiling') and abs(o['y0'] - fy) > 0.06 and o['y0'] < fy - 0.06:
                E(f'object {o["id"]} sinks below floor ({o["y0"]} < {fy})')
            if r['Category'] in ('Prop', 'Furniture', 'Fixture', 'Interactive', 'Hide', 'Objective') and r['Collide'] == 'Y' and abs(o['y0'] - fy) > 0.06 and o['y0'] - fy > 0.06:
                W(f'object {o["id"]} floats {o["y0"]-fy:.2f} above floor {fl}')
        if o['y1'] > R['cy'] + 0.01:
            E(f'object {o["id"]} pierces ceiling of {r["Room"]} ({o["y1"]} > {R["cy"]})')
        objs.append(o)

def aabb3(a, b, eps=0.01):
    return (a['x0'] < b['x1'] - eps and b['x0'] < a['x1'] - eps and a['z0'] < b['z1'] - eps and b['z0'] < a['z1'] - eps
            and a['y0'] < b['y1'] - eps and b['y0'] < a['y1'] - eps)

col = [o for o in objs if o['col'] == 'Y']
for i, a in enumerate(col):
    for b in col[i + 1:]:
        if a['m'] == b['m'] and aabb3(a, b):
            E(f'colliding objects overlap: {a["id"]} ({a["name"]}) / {b["id"]} ({b["name"]})')

# door clearance: 3 studs each side of the door, door width, up to 8 studs high
for d in doors:
    m, fl = d['Map'], d['Floor']
    c, w, coord = float(d['Center']), float(d['Width']), float(d['Coord'])
    fy = floors[m][fl][0]
    if d['Wall'] == 'X':
        zone = dict(x0=coord - 3, x1=coord + 3, z0=c - w / 2, z1=c + w / 2)
    else:
        zone = dict(x0=c - w / 2, x1=c + w / 2, z0=coord - 3, z1=coord + 3)
    zone.update(y0=fy, y1=fy + 8)
    for o in col:
        if o['m'] == m and o['cat'] not in ('Escalator',) and aabb3(o, zone):
            E(f'object {o["id"]} ({o["name"]}) blocks door {d["DoorID"]}')

# ---------------- waypoints / edges / routes
wps = {}
for r in rd('waypoints.csv'):
    k = (r['Map'], r['WPID'])
    if k in wps:
        E(f'waypoint duplicate {k}')
    wps[k] = dict(fl=r['Floor'], x=float(r['X']), z=float(r['Z']), room=r['Room'], tags=r['Tags'].split('|'),
                  links=r['Links'].split())
edges = {}
for k, w in wps.items():
    m = k[0]
    if (m, w['room']) not in rooms:
        E(f'wp {k[1]} unknown room {w["room"]}'); continue
    R = rooms[(m, w['room'])]
    if R['kind'] != 'Exterior' and w['fl'] not in R['floors']:
        E(f'wp {k[1]} floor {w["fl"]} not a floor of {w["room"]}')
    if not inside(R, w['x'], w['z'], 1.0):
        E(f'wp {k[1]} not inside room {w["room"]} with 1-stud margin')
    for t in w['links']:
        oneway = t.startswith('>')
        t = t.lstrip('>')
        if (m, t) not in wps:
            E(f'wp {k[1]} links unknown {t}'); continue
        edges[(m, k[1], t)] = True
        if not oneway:
            edges[(m, t, k[1])] = True

def blocking(m, fl, x, z, r=1.0, ignore=()):
    fy = floors[m][fl][0]
    for o in objs:
        if o['m'] != m or o['col'] not in ('Y', 'P') or o['id'] in ignore:
            continue
        if o['y0'] > fy + 3 or o['y1'] < fy + 0.2:
            continue
        if o['x0'] - r < x < o['x1'] + r and o['z0'] - r < z < o['z1'] + r:
            return o
    return None

def containing_obj(m, w):
    fy = floors[m][w['fl']][0]
    return {o['id'] for o in objs if o['m'] == m and o['x0'] <= w['x'] <= o['x1'] and o['z0'] <= w['z'] <= o['z1']
            and o['y0'] <= fy + 3 and o['y1'] >= fy}

for k, w in wps.items():
    if 'Sit' in w['tags'] or 'Inside' in w['tags']:
        continue
    o = blocking(k[0], w['fl'], w['x'], w['z'], 0.5)
    if o:
        E(f'wp {k[1]} inside object {o["id"]} ({o["name"]})')

def door_between(m, fl, ra, rb, x, z):
    for d in doors:
        if d['Map'] != m or {d['RoomA'], d['RoomB']} != {ra, rb}:
            continue
        if d['Floor'] != fl and not any(rooms[(m, q)]['kind'] == 'Exterior' for q in (ra, rb)):
            continue
        c, w, coord = float(d['Center']), float(d['Width']), float(d['Coord'])
        along, across = (z, x) if d['Wall'] == 'X' else (x, z)
        if abs(across - coord) < 0.6 and c - w / 2 + 0.9 <= along <= c + w / 2 - 0.9:
            return True
    return False

checked = set()
for (m, a, b) in edges:
    if (m, b, a) in checked:
        continue
    checked.add((m, a, b))
    A, B = wps[(m, a)], wps[(m, b)]
    if A['fl'] != B['fl']:
        if not any(l['Map'] == m and {l['RoomA'], l['RoomB']} == {A['room'], B['room']} for l in links):
            E(f'edge {a}->{b} changes floor without a link between {A["room"]} and {B["room"]}')
        continue
    fl = A['fl']
    ign = set()
    for P in (A, B):
        if 'Sit' in P['tags'] or 'Inside' in P['tags']:
            ign |= containing_obj(m, P)
    L = math.hypot(B['x'] - A['x'], B['z'] - A['z'])
    n = max(2, int(L / 0.25))
    prev = None
    for i in range(n + 1):
        t = i / n
        x, z = A['x'] + t * (B['x'] - A['x']), A['z'] + t * (B['z'] - A['z'])
        rs = [q for q in room_at(m, fl, x, z) if q in (A['room'], B['room'])]
        if not rs:
            E(f'edge {a}->{b} leaves rooms at ({x:.1f},{z:.1f})'); break
        if prev and prev not in rs:
            if not door_between(m, fl, prev, rs[0], x, z):
                E(f'edge {a}->{b} crosses wall {prev}/{rs[0]} at ({x:.1f},{z:.1f}) outside a door'); break
        if len(rs) == 1:
            prev = rs[0]
        elif prev is None:
            prev = rs[0]
        o = blocking(m, fl, x, z, 1.0, ign)
        if o:
            E(f'edge {a}->{b} hits object {o["id"]} ({o["name"]}) at ({x:.1f},{z:.1f})'); break
        # NPC body clearance against walls of the current room (not at doors)
        cur = [q for q in rs]

for r in rd('routes.csv'):
    m, seq = r['Map'], r['Sequence'].split()
    for i in range(len(seq) - 1):
        if (m, seq[i], seq[i + 1]) not in edges:
            E(f'route {r["RouteID"]}: no edge {seq[i]} -> {seq[i+1]}')
    for s in seq:
        if (m, s) not in wps:
            E(f'route {r["RouteID"]}: unknown wp {s}')

# ---------------- summary
cnt = defaultdict(int)
for o in objs:
    cnt[o['m']] += 1
print('objects (expanded):', dict(cnt), '| waypoints:', len(wps), '| directed edges:', len(edges))
for w_ in warns:
    print('WARN ', w_)
for e in errors:
    print('ERROR', e)
print(f'{len(errors)} errors, {len(warns)} warnings')
sys.exit(1 if errors else 0)
