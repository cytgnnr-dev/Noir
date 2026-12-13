# 04 — World: GRAVEL BEND

## Premise

Gravel Bend (pop. 3,112, "and holding") is a dying suburban town in an unnamed flat state. It sits exactly on **the Fold** — a crease in reality, like a sheet of paper folded so two points touch. Stuff leaks through: doors to nowhere, objects from other timelines, weather made of numbers. Every few days the Fold "irons out", silently resetting small details of the town (street names, who's married to whom, whether the lake exists).

Everybody adapts like it's weather. Only **Otis** (and, wrongly, **Vern**) remember the previous versions.

**Series engine:** something leaks through → the characters try to profit / survive / ignore it → it escalates → the ending either resets (and only Otis remembers) or leaves a permanent scar that becomes a running gag.

## Visual rule for "weird stuff" — the Fold language

Our signature effect is **folding**, not swirling:
- Reality creases along straight lines like paper. Crease edges glow `fold.green` with a thin bright edge and darker `fold.green.deep` underside.
- Objects that came through the Fold have **one wrong property**: wrong scale, wrong colour, a door with no wall, a shadow pointing at the light.
- Rifts (to other dimensions) are **rectangular**, framed like doors/windows, filled with `rift.violet` clouds.
- The **Watcher** hangs in the sky at all times, at night and day.

---

## Main locations (reusable sets)

Each location is a fixed set: same layout, same props, same colours in every episode. Each gets 3 vertical master backgrounds (wide / medium / reverse) + overlay layers (lights on/off, weird-event variant). Canon in `canon/locations/*.json`.

### L01 — Maple Fork Lane (the street)
Short dead-end street. Left: **Otis's house** (pale blue-grey two-storey, porch light flickers). Right: **Vern's house** (dark green bungalow, lawn too green, 9 sprinklers, garden gnome "Doris"). End of the street: a single power line pole leaning 8°, a "DEAD END" sign that has been corrected by hand to "DEAD END?". The Watcher is visible above the roofline.

### L02 — Otis's bedroom
Attic room, slanted ceiling. Corkboard covered in red-string evidence (one string disappears into the wall). Unmade bed, lava lamp (green), stacked library books, a window facing Vern's lawn. A closet door that is **always slightly open**, violet light under it.

### L03 — Gas-N-Go-Away (Del's gas station)
Lonely 24h station at the town edge. Flickering sign (the second "G" is always off → "Gas-N-o-Away"). Inside: fluorescent cyan-white light `#CFE8E4`, three aisles, slushie machine with a flavour that changes colour on its own, glass counter with "CURIOSITIES — ASK" handwritten. Back room: the "Under-the-Counter" shelves with labeled interdimensional objects.

### L04 — Strand Legal (Margo's office)
Former nail salon. Pink tiles and leftover pedicure chairs used as client seating, neon "NAILS" sign with "N" and "S" taped over → "AIL". Filing cabinets labelled "SKY", "CLOSET", "COW".

### L05 — The Bean Machine (van, interior & exterior)
Dented beige 1990s van, hand-painted logo changes each episode (Beans' current venture). Interior: shag carpet, beaded curtain, mini-fridge of energy drinks "VOLT LUNG".

### L06 — Gravel Bend Main Street
Six blocks. Fixed storefronts (left → right): Pike's Hardware, **The Last Diner** (open 24/7, waitress always mid-pour), closed movie theatre "The Lux" (marquee shows next week's plot as a gag), Pastor Glenn's church (sign with a new denomination each episode), a laundromat where one machine is a rift.

### L07 — Gravel Bend Public Library
Otis's workplace. Tall, too many shelves, a section labelled "BOOKS THAT AREN'T WRITTEN YET". Ancient computer. Main hall has a skylight through which the Watcher looks in.

### L08 — The Fold Field (sci-fi location)
Field past the water tower where the crease is visible: the horizon bends upward like a folded page, the corn grows sideways, debris floats. The floating door + staircase hangs here. Main set for sci-fi climaxes.

### L09 — The Water Tower
Town water tower, "GRAVEL BEND — YOU ARE HERE" painted on it (the dot is in the wrong place). Characters hang out on the catwalk; best vertical composition: tower below, sky weirdness above.

### L10 — The Other Side (rotating sci-fi set)
Not one place: the dimension behind each rift. Rule: it's always **a distorted version of a Gravel Bend location** (e.g. the diner but everything is wet; Main Street but upside down), so assets can be reused with a colour/transform pass.

---

## Shared prop library (recurring)

Otis's headphones · Del's pricing gun · Margo's red folder · Vern's hose + gnome Doris · The Bean Machine van · VOLT LUNG cans · library card stamps · "DEAD END?" sign · Lorraine the cow · the floating door.

## Time & continuity

- Always autumn (dry leaves, bare branches). Night is the default.
- The Fold reset is the continuity safety valve: episodes may contradict each other *on purpose* — but **character designs never change**. Only the world changes.
