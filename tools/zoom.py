#!/usr/bin/env python3
"""Cut a region of a page by fractions: python3 tools/zoom.py PAGE Y0 Y1 [X0 X1] NAME -> compare/crops/NAME.png (scaled to <=1800 px wide)"""
import sys
from PIL import Image
p, y0, y1 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
x0, x1 = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 6 else (.03, .97)
name = sys.argv[-1]
im = Image.open(f'passA/pages/p-{p:02d}.png').convert('L'); w, h = im.size
c = im.crop((int(w*x0), int(h*y0), int(w*x1), int(h*y1)))
if c.width > 1800: c = c.resize((1800, int(c.height*1800/c.width)))
c.save(f'compare/crops/{name}.png'); print(name, c.size)
