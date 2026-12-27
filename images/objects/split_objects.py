"""Cut the 5x5 object sheet (flat magenta background) into transparent PNGs.

usage:  python split_objects.py [sheet-1.png]

Uses the magenta keying from ../characters/split_sheets.py. Each object is
named for its subject; see prompts.md for which lecture it belongs to.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "characters"))
from split_sheets import alpha_and_colour, dilate  # noqa: E402

NAMES = """dialysis-machine wallet-card lenses doctors-bag clipboard
pill-bottles blood-tubes violin-iv gavel-stethoscope helmet
bassinet-price-tag dna-kit dna-tweezers ventilator empty-chair
organ-cooler long-bill water-pump phone-vaccine xray-lightbox
black-box signpost wheelchair-steps mouse-cage ear-tag-wristband""".split()
PAD = 6

sheet = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sheet-1.png"
rgb = np.asarray(Image.open(sheet).convert("RGB")).astype(float)
h, w = rgb.shape[:2]
alpha, colour, _ = alpha_and_colour(rgb)
# A few pixels in from every edge still carry a pink tint from the background.
# There, pull red and blue down until green is no longer the weakest channel.
near = dilate(alpha < 0.98, 4)
spill = np.clip(np.minimum(colour[..., 0], colour[..., 2]) - colour[..., 1], 0, None)
for ch in (0, 2):
    colour[..., ch] = np.where(near, colour[..., ch] - spill, colour[..., ch])

for k, name in enumerate(NAMES):
    r, c = divmod(k, 5)
    ys, xs = slice(r * h // 5, (r + 1) * h // 5), slice(c * w // 5, (c + 1) * w // 5)
    a, col = alpha[ys, xs], colour[ys, xs]
    if name == "signpost":      # drop the wispy, pink-stained grass by the post
        base = np.arange(a.shape[0])[:, None] > 0.76 * a.shape[0]
        beside = np.abs(np.arange(a.shape[1]) - 0.495 * a.shape[1]) > 0.048 * a.shape[1]
        a = np.where(base & beside, 0, a)
    yy, xx = np.nonzero(a > 0.35)
    y0, y1 = max(yy.min() - PAD, 0), yy.max() + PAD + 1
    x0, x1 = max(xx.min() - PAD, 0), xx.max() + PAD + 1
    out = np.dstack([col, a * 255])[y0:y1, x0:x1].round().clip(0, 255).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(HERE / f"{name}.png", optimize=True)
    print(f"{name}: {out.shape[1]}x{out.shape[0]}  margins {yy.min()},{h//5-yy.max()},{xx.min()},{w//5-xx.max()}")

# Lecture 1B uses the three lenses one at a time, one per family of theories.
from split_sheets import label_blobs  # noqa: E402

im = np.asarray(Image.open(HERE / "lenses.png")).copy()
labels, n = label_blobs(im[..., 3] > 90, block=2)
blobs = sorted((np.nonzero(labels == i) for i in range(1, n + 1)), key=lambda b: -len(b[0]))[:3]
blobs.sort(key=lambda b: b[1].mean())      # left to right: teal, amber, gray
for name, (ys, xs) in zip(("lens-outcomes", "lens-duties", "lens-character"), blobs):
    keep = dilate(labels == labels[ys[0], xs[0]], 2)
    out = im.copy()
    out[..., 3] = np.where(keep, out[..., 3], 0)
    y0, y1, x0, x1 = max(ys.min() - 4, 0), ys.max() + 5, max(xs.min() - 4, 0), xs.max() + 5
    Image.fromarray(out[y0:y1, x0:x1], "RGBA").save(HERE / f"{name}.png", optimize=True)
    print(f"{name}: {x1 - x0}x{y1 - y0}")
