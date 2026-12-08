#!/usr/bin/env python3
"""BLEND IN - converts the validated CSV master data into Luau data modules for the Roblox game.

Output: game/src/mapdata/<MAP>.luau (ServerStorage.MapData.<MAP>)
Each module returns a table with:
  floors   {name = {y, h}}
  rooms    {id = {name, kind, access, area, floors = {..}, fy, cy, rects = {{x0,x1,z0,z1}, ..}}}
  slabs    {{x0,x1,z0,z1,top,room}}          floor slabs (1 stud thick, top = floor Y)
  walls    {{x0,x1,z0,z1,y0,y1}}             wall boxes incl. lintels above door openings
  ramps    {{x0,x1,z0,z1,y0,y1,dir}}         wedge ramps (room kind Ramp)
  doors    {{id, floor, wall, coord, c, w, h, a, b, type, access, exit}}
  links    {{id, type, a, fa, b, fb}}
  objects  {{id, room, name, cat, sx,sy,sz, x,y,z, rot, mat, col, coll, inter, script, notes}}  (expanded)
  wps      {id = {fl, x, z, room, tags = {..}, links = {..}}}   links include reverse edges
  routes   {{id, name, seq = {..}}}
Walls are generated from room rectangles: a wall cell exists on a room edge when the rooms on the
two sides differ, except (a) openings of doors, (b) open voids above double-height rooms (railings
are objects), (c) edges between two exterior/empty cells.
Run after validate.py reports 0 errors.
"""
import csv, os, math
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'game', 'src', 'mapdata')
MAPS = ['MALL', 'HOTEL', 'MUSEUM']
RES = 0.5  # wall cell resolution in studs


def rd(n):
    with open(os.path.join(D, n), newline='') as f:
        return [r for r in csv.DictReader(f) if r.get('Map')]


def num(v):
    f = float(v)
    return int(f) if f == int(f) else round(f, 3)


def lua(v, ind=0):
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return repr(num(v)) if isinstance(v, float) else str(v)
    if isinstance(v, str):
        return '"' + v.replace('\\', '\\\\').replace('"', '\\"') + '"'
    if isinstance(v, list):
        return '{' + ','.join(lua(x) for x in v) + '}'
    if isinstance(v, dict):
        parts = []
        for k, x in v.items():
            key = k if k.isidentifier() else '[' + lua(k) + ']'
            parts.append(f'{key}={lua(x)}')
        return '{' + ','.join(parts) + '}'
    raise TypeError(type(v))


floors = defaultdict(dict)
for r in rd('floors.csv'):
    floors[r['Map']][r['Floor']] = (float(r['Y']), float(r['Height']))
rooms = defaultdict(dict)
for r in rd('rooms.csv'):
    R = rooms[r['Map']].setdefault(r['RoomID'], dict(name=r['Name'], kind=r['Kind'], access=r['Access'], area=r['Area'],
                                                     floors=r['Floors'].split('|'), fy=float(r['FloorY']), cy=float(r['CeilY']), rects=[]))
    R['rects'].append([float(r[c]) for c in ('XMin', 'XMax', 'ZMin', 'ZMax')])
doors = rd('doors.csv')
links = rd('links.csv')
MAPB = {r['Map']: [float(r[c]) for c in ('XMin', 'XMax', 'ZMin', 'ZMax')] for r in rd('maps.csv')}
STAIR_BLOCKS = {'HOT_B_STAIR_L'}  # landing block stays a normal object
STAIR_OVERRIDE = {'HOT_B_STAIR_W': (18, 36, 12, 24), 'HOT_B_STAIR_E': (18, 36, 12, 24)}  # flights start on the Y12 landing


def objects(m):
    out = []
    with open(os.path.join(D, f'objects_{m.lower()}.csv'), newline='') as f:
        for r in csv.DictReader(f):
            n = int(r['Count'] or 1)
            for i in range(n):
                out.append(dict(id=r['ObjID'] if n == 1 else f"{r['ObjID']}#{i+1}", room=r['Room'], name=r['Name'], cat=r['Category'],
                                sx=float(r['SizeX']), sy=float(r['SizeY']), sz=float(r['SizeZ']),
                                x=float(r['X']) + i * float(r['StepX'] or 0), y=float(r['Y']), z=float(r['Z']) + i * float(r['StepZ'] or 0),
                                rot=float(r['RotY'] or 0), mat=r['Material'], col=r['Color'], coll=r['Collide'],
                                inter=r['Interact'], script=r['Script'], notes=r['Notes']))
    return out


def build(m):
    fl = floors[m]
    RM = rooms[m]

    def room_at(f, x, z):
        for rid, R in RM.items():
            if R['kind'] == 'Exterior' or f not in R['floors']:
                continue
            for a in R['rects']:
                if a[0] < x < a[1] and a[2] < z < a[3]:
                    return rid
        return None

    def void_below(f, x, z):
        fy = fl[f][0]
        for rid, R in RM.items():
            if R['kind'] == 'Exterior':
                continue
            for g in R['floors']:
                if g in fl and fl[g][0] < fy and R['cy'] > fy + 1:
                    for a in R['rects']:
                        if a[0] < x < a[1] and a[2] < z < a[3]:
                            return True
        return False

    def ceil_of(rid, f):
        R = RM[rid]
        if len(R['floors']) > 1:  # multi-floor core: one storey per floor
            ys = sorted(fl[g][0] for g in fl if g != 'EXT')
            fy = fl[f][0]
            above = [y for y in ys if y > fy]
            return min(above) if above else fy + 16
        if R['kind'] == 'Ramp':  # trench walls stand 4 above the top of the ramp (railing height)
            return R['cy'] + 4
        return R['cy']

    def door_base(d):
        # door sill: floor Y, except doors on a ramp end (sill = ramp surface at that coordinate)
        fy = fl[d['Floor']][0]
        for rid in (d['RoomA'], d['RoomB']):
            R = RM.get(rid)
            if R and R['kind'] == 'Ramp' and d['Wall'] == 'X':
                a = R['rects'][0]
                t = (a[1] - float(d['Coord'])) / (a[1] - a[0])  # '-X' ramp: rises toward XMin
                return R['fy'] + (R['cy'] - R['fy']) * t
        return fy

    walls, slabs, ramps = [], [], []
    for f in fl:
        if f == 'EXT':
            continue
        fy = fl[f][0]
        lines = {'X': defaultdict(list), 'Z': defaultdict(list)}
        for rid, R in RM.items():
            if R['kind'] == 'Exterior' or f not in R['floors']:
                continue
            for a in R['rects']:
                lines['X'][a[0]].append((a[2], a[3])); lines['X'][a[1]].append((a[2], a[3]))
                lines['Z'][a[2]].append((a[0], a[1])); lines['Z'][a[3]].append((a[0], a[1]))
        fdoors = [d for d in doors if d['Map'] == m and d['Floor'] == f]
        for axis in ('X', 'Z'):
            for c, spans in lines[axis].items():
                lo, hi = min(s[0] for s in spans), max(s[1] for s in spans)
                cells = []
                t = lo
                while t < hi - 1e-9:
                    mid = t + RES / 2
                    if axis == 'X':
                        A, B = room_at(f, c - 0.25, mid), room_at(f, c + 0.25, mid)
                    else:
                        A, B = room_at(f, mid, c - 0.25), room_at(f, mid, c + 0.25)
                    seg = None
                    if A != B:
                        none_side = None if (A and B) else (-1 if A is None else 1)
                        is_void = False
                        if none_side is not None:
                            px, pz = ((c + 0.25 * none_side, mid) if axis == 'X' else (mid, c + 0.25 * none_side))
                            is_void = void_below(f, px, pz)
                        if not is_void:
                            top = max(ceil_of(r, f) for r in (A, B) if r)
                            thick = 1 if (A and B) else 2
                            y0 = fy
                            for d in fdoors:
                                if d['Wall'] == axis and abs(float(d['Coord']) - c) < 0.01:
                                    dc, dw = float(d['Center']), float(d['Width'])
                                    if dc - dw / 2 - 1e-9 <= mid <= dc + dw / 2 + 1e-9:
                                        y0 = door_base(d) + float(d['Height'])
                            if y0 < top:
                                seg = (y0, top, thick)
                    cells.append((t, seg))
                    t += RES
                # merge
                cur = None
                for t, seg in cells + [(hi, None)]:
                    if cur and (seg != cur[2] or t != cur[1]):
                        s0, s1, (y0, y1, th) = cur
                        if axis == 'X':
                            walls.append([c - th / 2, c + th / 2, s0 - 0.5, s1 + 0.5, y0, y1])
                        else:
                            walls.append([s0 - 0.5, s1 + 0.5, c - th / 2, c + th / 2, y0, y1])
                        cur = None
                    if seg:
                        cur = (t, t + RES, seg) if cur is None else (cur[0], t + RES, seg)
        for rid, R in RM.items():
            if R['kind'] == 'Exterior' or f not in R['floors']:
                continue
            for a in R['rects']:
                if R['kind'] == 'Ramp':
                    ramps.append([a[0], a[1], a[2], a[3], R['fy'], R['cy'], '-X'])
                else:
                    slabs.append([a[0], a[1], a[2], a[3], fy, rid])
    # stairs / escalators (objects) become wedges rising toward -Z (all have RotY 0, checked here)
    for o in objects(m):
        if o['cat'] in ('Stair', 'Escalator') and o['id'] not in STAIR_BLOCKS:
            assert o['rot'] == 0, o['id']
            x0, x1, z0, z1 = o['x'] - o['sx'] / 2, o['x'] + o['sx'] / 2, o['z'] - o['sz'] / 2, o['z'] + o['sz'] / 2
            y0, y1 = o['y'] - o['sy'] / 2, o['y'] + o['sy'] / 2
            if o['id'] in STAIR_OVERRIDE:
                z0, z1, y0, y1 = STAIR_OVERRIDE[o['id']]
            for g, (fy2, _) in fl.items():  # snap the top onto a floor level within 1.5 studs
                if g != 'EXT' and abs(y1 - fy2) <= 1.5:
                    y1 = fy2
            ramps.append([x0, x1, z0, z1, y0, y1, '-Z'])
    # ground plane (top Y=-0.05, under all GF slabs) over the map bounds, minus ramp trenches
    b = MAPB[m]
    ground = [[b[0], b[1], b[2], b[3]]]
    for rid, R in RM.items():
        if R['kind'] == 'Ramp':
            for a in R['rects']:
                nxt = []
                for g in ground:
                    if a[0] >= g[1] or a[1] <= g[0] or a[2] >= g[3] or a[3] <= g[2]:
                        nxt.append(g); continue
                    if g[2] < a[2]: nxt.append([g[0], g[1], g[2], a[2]])
                    if a[3] < g[3]: nxt.append([g[0], g[1], a[3], g[3]])
                    if g[0] < a[0]: nxt.append([g[0], a[0], max(g[2], a[2]), min(g[3], a[3])])
                    if a[1] < g[1]: nxt.append([a[1], g[1], max(g[2], a[2]), min(g[3], a[3])])
                ground = nxt
    for rid, R in RM.items():
        if R['kind'] == 'Exterior':
            for a in R['rects']:
                slabs.append([a[0], a[1], a[2], a[3], 0, rid])
    bases = {d['DoorID']: round(door_base(d), 3) for d in doors if d['Map'] == m}
    return walls, slabs, ramps, ground, bases


def main():
    os.makedirs(OUT, exist_ok=True)
    for m in MAPS:
        walls, slabs, ramps, ground, DB = build(m)
        wps = {}
        for w in rd('waypoints.csv'):
            if w['Map'] == m:
                wps[w['WPID']] = dict(fl=w['Floor'], x=float(w['X']), z=float(w['Z']), room=w['Room'],
                                      tags=[t for t in w['Tags'].split('|') if t], links=[])
        for w in rd('waypoints.csv'):
            if w['Map'] != m:
                continue
            for t in w['Links'].split():
                ow = t.startswith('>'); t = t.lstrip('>')
                if t not in wps[w['WPID']]['links']:
                    wps[w['WPID']]['links'].append(t)
                if not ow and w['WPID'] not in wps[t]['links']:
                    wps[t]['links'].append(w['WPID'])
        data = dict(
            floors={k: [v[0], v[1]] for k, v in floors[m].items()},
            rooms=rooms[m],
            slabs=slabs, walls=walls, ramps=ramps, ground=ground,
            doors=[dict(id=d['DoorID'], base=DB[d['DoorID']], floor=d['Floor'], wall=d['Wall'], coord=float(d['Coord']), c=float(d['Center']),
                        w=float(d['Width']), h=float(d['Height']), a=d['RoomA'], b=d['RoomB'], type=d['Type'],
                        access=d['Access'], exit=d['ExitID']) for d in doors if d['Map'] == m],
            links=[dict(id=l['LinkID'], type=l['Type'], a=l['RoomA'], fa=l['FloorA'].split('|'), b=l['RoomB'],
                        fb=l['FloorB'].split('|')) for l in links if l['Map'] == m],
            objects=objects(m), wps=wps,
            routes=[dict(id=r['RouteID'], name=r['Name'], seq=r['Sequence'].split()) for r in rd('routes.csv') if r['Map'] == m],
        )
        body = '-- GENERATED by tools/gen_luau_data.py from blend-in/data/*.csv. Do not edit.\n--!nocheck\nreturn ' + lua(data) + '\n'
        p = os.path.join(OUT, f'{m}.luau')
        open(p, 'w').write(body)
        print(f'{m}: walls {len(walls)} slabs {len(slabs)} ramps {len(ramps)} objects {len(data["objects"])} wps {len(wps)} -> {os.path.getsize(p)//1024} KB')


if __name__ == '__main__':
    main()
