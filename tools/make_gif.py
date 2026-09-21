#!/usr/bin/env python3
"""Assemble captured PNG frames into a looping GIF with one stable palette."""
import glob, os, sys
from PIL import Image

src = sys.argv[1] if len(sys.argv) > 1 else ".frames"
out = sys.argv[2] if len(sys.argv) > 2 else "slime-mold.gif"
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
dur = int(sys.argv[4]) if len(sys.argv) > 4 else 40
dith = (sys.argv[5] if len(sys.argv) > 5 else "fs")
ncol = int(sys.argv[6]) if len(sys.argv) > 6 else 255

paths = sorted(glob.glob(os.path.join(src, "f*.png")))
if not paths:
    sys.exit("no frames in " + src)

frames = []
for p in paths:
    im = Image.open(p).convert("RGB")
    if scale != 1.0:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    frames.append(im)

# one palette for the whole clip: sample every 6th frame so it covers the arc
w, h = frames[0].size
sample = frames[::6] or frames[:1]
sheet = Image.new("RGB", (w, h * len(sample)))
for i, f in enumerate(sample):
    sheet.paste(f, (0, i * h))
pal = sheet.quantize(colors=ncol, method=Image.MEDIANCUT)

D = Image.Dither.FLOYDSTEINBERG if dith == "fs" else Image.Dither.NONE
q = [f.quantize(palette=pal, dither=D) for f in frames]
q[0].save(out, save_all=True, append_images=q[1:], duration=dur, loop=0,
          optimize=True, disposal=1)
print("%s  %d frames  %dx%d  %.1f MB" % (out, len(q), w, h, os.path.getsize(out) / 1e6))
