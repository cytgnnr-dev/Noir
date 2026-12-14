"""Erzeugt assets/cut/hood3d.png: schattierte Kapuzenfigur (Graustufe + Alpha), Gegenlicht-Look."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
S = 2; w, h = 1000 * S, 1300 * S; cx = w // 2
m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
d.ellipse((cx - 490 * S, 640 * S, cx + 490 * S, 1900 * S), fill=255)            # Schultern
d.ellipse((cx - 250 * S, 150 * S, cx + 250 * S, 760 * S), fill=255)             # Kapuze
d.polygon([(cx - 150 * S, 270 * S), (cx + 15 * S, 95 * S), (cx + 150 * S, 270 * S)], fill=255)
d.polygon([(cx - 250 * S, 600 * S), (cx + 250 * S, 600 * S), (cx + 360 * S, 820 * S), (cx - 360 * S, 820 * S)], fill=255)
M = np.asarray(m.filter(ImageFilter.GaussianBlur(40 * S))).astype(np.float32) / 255
M = np.clip((M - 0.5) * 10 + 0.5, 0, 1)
# Höhenfeld: gerundet nach Abstand zum Rand + Stofffalten
dist = nd.distance_transform_edt(M > 0.5).astype(np.float32)
hgt = np.sqrt(nd.gaussian_filter(dist, 25 * S) / dist.max())
rng = np.random.default_rng(7)
y, x = np.mgrid[0:h, 0:w].astype(np.float32)
folds = nd.gaussian_filter(rng.normal(0, 1, (h // 8, w // 8)), (6, 2)).astype(np.float32)
folds = np.asarray(Image.fromarray(folds).resize((w, h), Image.BICUBIC))
below = np.clip((y - 620 * S) / (120 * S), 0, 1)
hgt += folds * 0.06 * below + 0.025 * np.sin(x / (40 * S) + folds * 3) * below
# Kapuzen-Saum (Wulst um die Gesichtsöffnung) und tiefe Gesichtshöhle
fx, fy, rx, ry = cx, 470 * S, 112 * S, 150 * S
ryy = np.where(y < fy, ry * 0.85, ry)
r = np.sqrt(((x - fx) / rx) ** 2 + ((y - fy) / ryy) ** 2)
hgt += 0.10 * np.exp(-((r - 1.05) / 0.12) ** 2)
cav = np.clip(1.15 - r, 0, 1)
hgt -= cav * 0.9
hgt = nd.gaussian_filter(hgt, 3 * S)
gy, gx = np.gradient(hgt * 900)
n = np.dstack([-gx, -gy, np.ones_like(hgt) * 3]); n /= np.linalg.norm(n, axis=2, keepdims=True)
key = np.array([-0.55, -0.55, 0.62]); key /= np.linalg.norm(key)
rimL = np.array([-0.9, -0.2, -0.1]); rimR = np.array([0.9, -0.25, -0.1])
lam = np.clip(n @ key, 0, 1)
edge = np.clip(1 - n[..., 2], 0, 1) ** 1.5
rim = edge * (np.clip(n @ rimL, 0, 1) * 1.0 + np.clip(n @ rimR, 0, 1) * 0.7)
rim *= np.clip((r - 1.0) * 4, 0, 1)                      # kein Lichtring in der Öffnung
inner = nd.gaussian_filter(M, 10 * S)
band = np.clip((M - inner) * 3, 0, 1)                    # Außenkante
side = np.clip(0.9 - x / w, 0.15, 1) ** 1.2              # Licht von links hinten
lum = 0.015 + 0.08 * lam + 0.9 * rim + 1.6 * band * side * (0.6 + 0.4 * (1 - y / h))
lum *= 1 - np.clip((1.0 - r) * 3, 0, 1) * 0.97                                   # Gesicht schwarz
lum *= 0.55 + 0.45 * np.clip(1 - (y / h - 0.35) * 1.2, 0, 1)                    # unten dunkler
lum = np.clip(lum, 0, 1)
img = Image.fromarray(np.dstack([(lum * 255).astype(np.uint8)] * 3 + [(M * 255).astype(np.uint8)]), "RGBA")
img = img.resize((w // S, h // S), Image.LANCZOS); img = img.crop(img.getbbox())
img.save("assets/cut/hood3d.png")
# Vorschau rot getönt
L = np.asarray(img).astype(np.float32) / 255; a = L[..., 3:4]; l = L[..., :1]
ramp = lambda v: np.clip(np.concatenate([v * 2.2, v ** 2 * 0.55, v ** 2 * 0.5], -1), 0, 1)
bg = np.zeros_like(L[..., :3]) + np.array([0.75, 0.02, 0.07])
out = bg * (1 - a) + ramp(l) * a
Image.fromarray((out * 255).astype(np.uint8)).resize((img.width // 2, img.height // 2)).save("/tmp/claude-0/s/936106261454/scratchpad/hood3d.jpg")
