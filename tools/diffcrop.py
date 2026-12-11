#!/usr/bin/env python3
"""For a difference id in compare/differences.tsv, cut the page area around the printed line that holds the word:
the line is located by its rank among the pass-A lines of the records on that page, mapped onto the detected text lines
(tools/lines.py logic); a band of 3 lines is cut at full 300-dpi resolution and split into left and right halves.
Output compare/crops/<id>_L.png and _R.png. Usage: python3 tools/diffcrop.py d012 [page_override] [shift]"""
import sys, json, csv, os
from PIL import Image
import numpy as np
did = sys.argv[1]; shift = int(sys.argv[3]) if len(sys.argv) > 3 else 0
row = next(r for r in csv.DictReader(open('compare/differences.tsv', encoding='utf-8'), delimiter='\t') if r['id'] == did)
A = {r['n']: r for r in json.load(open('passA/text.json', encoding='utf-8'))}
unit = int(row['unitA']); rec = A[unit]; word = (row['passA'] or row['passB']).split()[0].strip('[]')
pages = rec['scan_page']; p = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else pages[-1] if len(pages) > 1 and word in rec['deva'].split('\n')[-1] else pages[0]
# lines of all records touching page p
seq = []
for n in sorted(A):
    r = A[n]
    if p in r['scan_page']:
        for li, t in enumerate(r['deva'].split('\n')): seq.append((n, li, t))
k = next((i for i, (n, li, t) in enumerate(seq) if n == unit and word.replace('-', '')[:6] in t.replace('-', '')), 0)
img = Image.open(f'passA/pages/p-{p:02d}.png').convert('L'); im = np.array(img); h, w = im.shape
ink = (im[:, int(w*.15):int(w*.85)] < 110).mean(1); sm = np.convolve(ink, np.ones(15)/15, 'same'); on = sm > 0.02
L = []; i = 0
while i < h:
    if on[i]:
        j = i
        while j < h and on[j]: j += 1
        if L and i - L[-1][1] < 18: L[-1] = (L[-1][0], j)
        else: L.append((i, j))
        i = j
    i += 1
L = [(a, b) for a, b in L if 60 < b - a < 260][1:]   # drop running head; drop merged footnote blocks
idx = round(k * len(L) / max(1, len(seq))) + shift
idx = max(0, min(len(L) - 1, idx))
a = L[max(0, idx - 2)][0] - 20; b = L[min(len(L) - 1, idx + 2)][1] + 20
os.makedirs('compare/crops', exist_ok=True)
zx = [float(x) for x in os.environ.get('ZX', '').split(',')] if os.environ.get('ZX') else None
if zx: a = L[idx][0] - 25; b = L[idx][1] + 25
c = img.crop((int(w*zx[0]), a, int(w*zx[1]), b)) if zx else img.crop((int(w*.03), a, int(w*.97), b))
if not zx: c = c.resize((int(c.width*.55), int(c.height*.55)))
c.save(f'compare/crops/{did}.png')
print(did, 'page', p, 'unit', unit, 'line rank', k, 'of', len(seq), '-> detected', idx, 'of', len(L), '| A:', row['passA'], '| B:', row['passB'])
