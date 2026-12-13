"""Character parts (cut from the approved v2 sheets) + generated blink frames."""
import os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage

PARTS = os.path.join(os.path.dirname(__file__), "..", "build", "parts")
MAP = {
    "otis": {"front": "otis_01", "34": "otis_02", "side": "otis_03", "back": "otis_04",
             "neutral": "otis_05", "annoyed": "otis_06", "laugh": "otis_07", "terrified": "otis_08", "smug": "otis_09"},
    "del": {"front": "del_00", "34": "del_01", "side": "del_02", "back": "del_03",
            "neutral": "del_04", "annoyed": "del_05", "laugh": "del_06", "terrified": "del_07", "smug": "del_08"},
}
OUT = (27, 21, 20)


def _load(name):
    im = Image.open(os.path.join(PARTS, name + ".png")).convert("RGBA")
    a = im.split()[3].filter(ImageFilter.MinFilter(5))  # remove light fringe from the grey sheet bg
    im.putalpha(a)
    return im


def blink_variant(im):
    """Close the eyes: find the white sclera blobs, paint them skin-coloured and draw a lid line."""
    arr = np.array(im).astype(int)
    rgb, a = arr[..., :3], arr[..., 3]
    h, w = a.shape
    white = (rgb.min(axis=2) > 215) & (a > 200)
    white[int(h * 0.75):] = False
    lab, n = ndimage.label(white)
    if n == 0:
        return None
    sizes = ndimage.sum(white, lab, range(1, n + 1))
    order = np.argsort(sizes)[::-1][:2]
    if len(order) < 2 or sizes[order[1]] < 0.002 * h * w:
        return None
    out = im.copy()
    d = ImageDraw.Draw(out)
    for idx in order:
        m = lab == idx + 1
        ys, xs = np.nonzero(m)
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        # skin colour: sample just below the eye
        sy = min(h - 1, y1 + int((y1 - y0) * 0.35)); sx = (x0 + x1) // 2
        skin = tuple(int(v) for v in np.median(rgb[sy - 3:sy + 3, sx - 10:sx + 10].reshape(-1, 3), axis=0))
        pad = max(6, int((y1 - y0) * 0.14))
        d.ellipse([x0 - pad, y0 - pad, x1 + pad, y1 + pad], fill=skin + (255,))
        cy = y0 + (y1 - y0) * 0.62
        d.arc([x0 - pad, cy - (y1 - y0) * 0.35, x1 + pad, cy + (y1 - y0) * 0.35], 10, 170, fill=OUT + (255,),
              width=max(6, int((x1 - x0) * 0.06)))
    return out


class Cast:
    def __init__(self):
        self.img, self.blink = {}, {}
        for c, m in MAP.items():
            for k, n in m.items():
                im = _load(n)
                self.img[(c, k)] = im
                if k in ("neutral", "annoyed", "smug"):
                    b = blink_variant(im)
                    if b is not None:
                        self.blink[(c, k)] = b

    def get(self, c, k, blink=False):
        if blink and (c, k) in self.blink:
            return self.blink[(c, k)]
        return self.img[(c, k)]
