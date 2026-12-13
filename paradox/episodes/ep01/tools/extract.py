"""Cut characters out of a model sheet (flat grey background) into RGBA parts."""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage

def cutout(path, out_prefix, tol=26):
    im = np.array(Image.open(path).convert('RGB')).astype(int)
    h, w, _ = im.shape
    # background colour estimate: border median
    border = np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]])
    bg = np.median(border, axis=0)
    # local-tolerant background: close to bg AND low saturation
    diff = np.abs(im - bg).max(axis=2)
    sat = im.max(axis=2) - im.min(axis=2)
    cand = (diff < tol) & (sat < 18)
    # keep only candidate regions connected to the image border
    lab, n = ndimage.label(cand)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bgmask = np.isin(lab, list(edge))
    fg = ~bgmask
    fg = ndimage.binary_opening(fg, iterations=1)
    fg = ndimage.binary_fill_holes(fg)
    lab2, n2 = ndimage.label(ndimage.binary_dilation(fg, iterations=6))
    objs = ndimage.find_objects(lab2)
    parts = []
    for i, sl in enumerate(objs):
        ys, xs = sl
        area = (lab2[sl] == i + 1).sum()
        if area < 3000: continue
        parts.append((xs.start, ys.start, xs.stop, ys.stop))
    parts.sort(key=lambda b: (b[1] > h * 0.5, b[0]))  # top row first, then left->right
    alpha = (fg * 255).astype(np.uint8)
    alpha = np.array(Image.fromarray(alpha).filter(__import__('PIL.ImageFilter').ImageFilter.GaussianBlur(0.7)))
    rgba = np.dstack([im.astype(np.uint8), alpha])
    info = []
    for k, (x0, y0, x1, y1) in enumerate(parts):
        sub = rgba[y0:y1, x0:x1].copy()
        m = (lab2[y0:y1, x0:x1] == lab2[(y0 + y1) // 2, (x0 + x1) // 2]) if False else None
        Image.fromarray(sub).save(f"{out_prefix}_{k:02d}.png")
        info.append(dict(i=k, box=[int(x0), int(y0), int(x1), int(y1)]))
    print(path, len(info), json.dumps(info))

if __name__ == '__main__':
    cutout(sys.argv[1], sys.argv[2])
