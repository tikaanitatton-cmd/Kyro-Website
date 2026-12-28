"""Photographic grade for a still: highlight glow, mild fringing, vignette, grain.   python3 grade_still.py in.png out.jpg"""
import sys, numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(np.float32) / 255
h, w, _ = a.shape
# glow from highlights
hi = np.clip((a - 0.72) / 0.28, 0, 1)
glow = np.asarray(Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w / 70))).astype(np.float32) / 255
a = 1 - (1 - a) * (1 - glow * 0.45)
# slight chromatic fringing toward the edges
ys, xs = np.mgrid[0:h, 0:w]; d = ((xs - w / 2) / (w / 2))
shift = (d * 1.6).astype(np.int32)
r = a[..., 0].copy(); b = a[..., 2].copy()
for y0 in range(0, h, 1):
    pass
r = np.take_along_axis(a[..., 0], np.clip(xs - shift, 0, w - 1), 1); b = np.take_along_axis(a[..., 2], np.clip(xs + shift, 0, w - 1), 1)
a[..., 0], a[..., 2] = r, b
# mild contrast + slight desaturation
g = a.mean(2, keepdims=True); a = g + (a - g) * 0.94
a = np.clip((a - 0.5) * 1.05 + 0.5, 0, 1)
# vignette
rr = np.sqrt(((xs - w / 2) / (w / 2)) ** 2 + ((ys - h / 2) / (h / 2)) ** 2)
a *= (1 - 0.28 * np.clip(rr - 0.55, 0, 1) ** 1.5)[..., None]
# film grain
rng = np.random.default_rng(7); a += rng.normal(0, 0.012, a.shape).astype(np.float32)
Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(sys.argv[2], quality=95, subsampling=0)
