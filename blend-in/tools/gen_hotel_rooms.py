#!/usr/bin/env python3
"""Expands the GRAND HOTEL standard-room template (Doc 4, section 'Room Template HT-STD')
into absolute object rows. Output is appended by hand into data/objects_hotel.csv.
Local coords: x = metres... no: studs from room XMin (west wall centreline),
d = depth from the corridor wall centreline into the room. South rooms (Z -10..20) grow +Z,
north rooms (Z -48..-20) grow -Z. Rotation 0 = front faces corridor for south rooms."""
import csv, sys

# (code, name, category, sx, sy, sz, x, y_from_floor_center, d_far_offset_or_d, rot, mat, color, collide, interact, script)
# d < 0 means 'measured from the far (window) wall': d_abs = depth + d
TEMPLATE = [
    ('BATH', 'Bathroom pod (shower, WC, sink)', 'Hide', 9, 12, 10, 5, 6, 5.5, 0, 'SmoothPlastic', '#F4F1EA', 'Y', 'HideInShower', 'Hide_Shower'),
    ('WARD', 'Wardrobe (double door)', 'Hide', 2.5, 8, 6, 18.25, 4, 6.5, 0, 'Wood', '#8B5E3C', 'Y', 'HideInWardrobe', 'Hide_Wardrobe'),
    ('ARMCH', 'Armchair', 'Furniture', 3, 4, 3, 4, 2, 13, 0, 'Fabric', '{accent}', 'Y', 'Sit', 'SeatController'),
    ('DESK', 'Writing desk + lamp', 'Furniture', 2.5, 3, 6, 18.25, 1.5, 13, 0, 'Wood', '#8B5E3C', 'Y', 'Write', 'NPCIdle'),
    ('DCHAIR', 'Desk chair', 'Furniture', 2, 4, 2, 16, 2, 13, 0, 'Fabric', '#2E3138', 'Y', 'Sit', 'SeatController'),
    ('BED', 'King bed (hide under)', 'Hide', 10, 3, 12, 10, 1.5, -6.5, 0, 'Fabric', '#F4F1EA', 'Y', 'HideUnderBed', 'Hide_UnderBed'),
    ('NS_W', 'Nightstand + lamp', 'Furniture', 2, 2.5, 2, 3, 1.25, -1.5, 0, 'Wood', '#8B5E3C', 'Y', '', ''),
    ('NS_E', 'Nightstand + phone', 'Furniture', 2, 2.5, 2, 17, 1.25, -1.5, 0, 'Wood', '#8B5E3C', 'Y', 'UsePhone', 'NPCIdle'),
    ('TV', 'Wall TV (on bathroom pod back)', 'WallDecor', 6, 4, 0.3, 5, 6, 10.65, 0, 'SmoothPlastic', '#111111', 'N', '', 'TVScreens'),
]

ROOMS = []  # (room_id, floor_y, xmin, row, depth, accent)
ACC3, ACC4 = '#2E6E8E', '#B08D3C'
for i, x in enumerate((-120, -100, -80)):
    ROOMS.append((f'HOT_H_30{i+1}', 40, x, 'N', 28, ACC3))
for i, x in enumerate(range(-120, 120, 20)):
    ROOMS.append((f'HOT_H_{304+i}', 40, x, 'S', 30, ACC3))
for i, x in enumerate((60, 80, 100)):
    ROOMS.append((f'HOT_H_31{6+i}', 40, x, 'N', 28, ACC3))
ROOMS.append(('HOT_H_401', 56, -80, 'N', 28, ACC4))
for i, x in enumerate(range(-80, 80, 20)):
    ROOMS.append((f'HOT_H_{402+i}', 56, x, 'S', 30, ACC4))
ROOMS.append(('HOT_H_410', 56, 60, 'N', 28, ACC4))

w = csv.writer(sys.stdout, lineterminator='\n')
for rid, fy, xmin, row, depth, acc in ROOMS:
    num = rid[-3:]
    for code, name, cat, sx, sy, sz, lx, ly, d, rot, mat, col, coll, inter, scr in TEMPLATE:
        dd = depth + d if d < 0 else d
        X = xmin + lx
        Z = -10 + dd if row == 'S' else -20 - dd
        R = rot if row == 'S' else (rot + 180) % 360
        w.writerow(['HOTEL', f'HOT_R{num}_{code}', rid, name, cat, sx, sy, sz, X, fy + ly, Z, R, mat,
                    col.format(accent=acc), coll, inter, scr, 1, 0, 0, f'Template HT-STD; room {num}'])
