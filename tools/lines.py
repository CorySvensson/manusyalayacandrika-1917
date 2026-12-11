#!/usr/bin/env python3
"""Find text lines on a 300-dpi page by horizontal ink projection (smoothed); optionally cut each line to compare/lines/.
Usage: python3 tools/lines.py PAGE [--cut]"""
import sys, os
from PIL import Image
import numpy as np
p = int(sys.argv[1]); img = Image.open(f'passA/pages/p-{p:02d}.png').convert('L'); im = np.array(img)
h, w = im.shape
ink = (im[:, int(w*.15):int(w*.85)] < 110).mean(1)
sm = np.convolve(ink, np.ones(15)/15, 'same')
on = sm > 0.02
L = []; i = 0
while i < h:
    if on[i]:
        j = i
        while j < h and on[j]: j += 1
        if L and i - L[-1][1] < 18: L[-1] = (L[-1][0], j)
        else: L.append((i, j))
        i = j
    i += 1
L = [(a, b) for a, b in L if b - a > 60]
os.makedirs('compare/lines', exist_ok=True)
for k, (a, b) in enumerate(L):
    print(k, a, b, b - a)
    if '--cut' in sys.argv:
        c = img.crop((int(w*.03), max(0, a-25), int(w*.97), min(h, b+25)))
        c.save(f'compare/lines/p{p:02d}_l{k:02d}.png')
