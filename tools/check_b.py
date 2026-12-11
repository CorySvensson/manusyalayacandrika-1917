#!/usr/bin/env python3
"""Pass B self-check helper: print the records on scan page P and cut the page into 2 half-size halves.
Usage: python3 tools/check_b.py P  -> passB/pages/c_pNN_{0,1}.png"""
import sys, json
from PIL import Image
p = int(sys.argv[1])
d = json.load(open('passB/text.json', encoding='utf-8'))
for r in d:
    if p in r['scan_page']:
        print(r['n'], r['kind'], r['chapter'], r['printed_number']); print(r['deva']); print(r['footnotes'])
im = Image.open(f'passB/pages/p-{p:02d}.png'); w, h = im.size
for k, (a, b) in enumerate([(0, h // 2 + 150), (h // 2 - 150, h)]):
    c = im.crop((int(w * .03), a, int(w * .97), b)); c = c.resize((c.width * 2 // 5, c.height * 2 // 5))
    c.save(f'passB/pages/c_p{p:02d}_{k}.png')
