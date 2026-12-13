"""4x upscale of RGBA cutouts: RGB via Real-ESRGAN anime model (spandrel), alpha via Lanczos."""
import sys, glob, os, numpy as np, torch
from PIL import Image
from spandrel import ModelLoader
model = ModelLoader().load_from_file(sys.argv[1]).eval()
torch.set_num_threads(4)
os.makedirs(sys.argv[3], exist_ok=True)
for f in sorted(glob.glob(sys.argv[2])):
    im = Image.open(f).convert('RGBA'); a = im.split()[3]
    rgb = np.array(im.convert('RGB')).astype(np.float32) / 255
    t = torch.from_numpy(rgb).permute(2, 0, 1)[None]
    with torch.no_grad(): out = model(t)[0].clamp(0, 1).permute(1, 2, 0).numpy()
    up = Image.fromarray((out * 255).round().astype(np.uint8))
    up.putalpha(a.resize(up.size, Image.LANCZOS))
    up.save(os.path.join(sys.argv[3], os.path.basename(f)))
    print(f, up.size, flush=True)
