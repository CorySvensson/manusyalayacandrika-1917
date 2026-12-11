#!/usr/bin/env python3
"""Pass A helper: cut a 300-dpi page image into overlapping horizontal strips of the text block, halved in size, for reading.
Usage: python3 tools/strips_a.py PAGE [N_STRIPS] [X0 X1]  -> passA/pages/s_pNN_k.png"""
import sys
from PIL import Image
p = int(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
im = Image.open(f'passA/pages/p-{p:02d}.png'); w, h = im.size
x0, x1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (int(w * .12), int(w * .90))
step = h / n
for k in range(n):
    a = max(0, int(k * step - 120)); b = min(h, int((k + 1) * step + 120))
    c = im.crop((x0, a, x1, b)); c = c.resize((c.width // 2, c.height // 2))
    c.save(f'passA/pages/s_p{p:02d}_{k}.png')
print(n, 'strips')
