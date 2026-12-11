#!/usr/bin/env python3
"""Pass B helper: cut a 300-dpi page image into overlapping horizontal strips, halved in size, for reading.
Usage: python3 tools/strips_b.py PAGE [N_STRIPS] [X0 X1 Y0 Y1]  -> passB/pages/s_pNN_k.png"""
import sys
from PIL import Image
p = int(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
im = Image.open(f'passB/pages/p-{p:02d}.png'); w, h = im.size
if len(sys.argv) > 6:
    x0, x1, y0, y1 = map(int, sys.argv[3:7])
else:
    x0, x1, y0, y1 = int(w * .03), int(w * .97), 0, h
step = (y1 - y0) / n
for k in range(n):
    a = max(0, int(y0 + k * step - 100)); b = min(h, int(y0 + (k + 1) * step + 100))
    c = im.crop((x0, a, x1, b)); c = c.resize((c.width // 2, c.height // 2))
    c.save(f'passB/pages/s_p{p:02d}_{k}.png')
print(n, 'strips')
