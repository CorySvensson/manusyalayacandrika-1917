#!/usr/bin/env python3
"""establish.py: build established/text.json from passA/text.json and the decisions in compare/decisions.tsv.
For every difference in compare/differences.tsv the decided form replaces Pass A's words inside Pass A's record (Pass A's line
breaks, footnotes and metadata are kept; footnote figures re-inserted where Pass A had them). Decision codes: A = keep A;
B = take B's words; 'neither'/'split' = the form in OVERRIDE. Run from the repository root."""
import json, csv, re
OVERRIDE = {'d033': 'कौञ्चाभिधे', 'd065': 'त्रिभक्ते शरागिरिनवभिः'}
A = json.load(open('passA/text.json', encoding='utf-8'))
dec = {r['id']: r for r in csv.DictReader(open('compare/decisions.tsv', encoding='utf-8'), delimiter='\t')}
rows = list(csv.DictReader(open('compare/differences.tsv', encoding='utf-8'), delimiter='\t'))
byn = {r['n']: r for r in A}; log = []
def strip_fig(s): return re.sub(r'\[\d+(?:, ?\d+)*\]', '', s)
for d in rows:
    c = dec[d['id']]['decision']; old = d['passA']; new = OVERRIDE.get(d['id'], d['passB'] if c == 'B' else old)
    if new == old: continue
    r = byn[int(d['unitA'])]; text = r['deva']
    if not old:
        log.append((d['id'], 'insert skipped')); continue
    # match A words in the record allowing footnote figures and line breaks between/inside words
    words = old.split(); pat = r'\s*'.join(r'(?:\[\d+(?:, ?\d+)*\])?'.join(map(re.escape, w)) for w in words)
    m = list(re.finditer(pat, text))
    if len(m) > 1 and old in ('॥', '।'): m = m[-1:]   # closing mark: the last one in the record
    if len(m) != 1: raise SystemExit(f"{d['id']}: {len(m)} matches of {old!r} in unit {r['n']}")
    seg = m[0].group(0); figs = re.findall(r'\[\d+(?:, ?\d+)*\]', seg)
    rep = new if not new == '' else ''
    if figs and new:  # keep footnote figure before the same character offset if possible
        rep = new if strip_fig(seg) != seg else new
        k = seg.index(figs[0]); rep = new[:k] + figs[0] + new[k:] if k <= len(new) else new + figs[0]
    if '\n' in seg and ' ' in new: rep = rep.replace(' ', '\n', 1)
    r['deva'] = text[:m[0].start()] + rep + text[m[0].end():]
    log.append((d['id'], old, '->', new))
for r in A:
    r['deva'] = re.sub(r' +\n', '\n', r['deva']).strip()
    # editorial restorations are bracketed as whole akṣaras ([या]वत्, not [य]ावत्)
    r['deva'] = r['deva'].replace('[य]ावत्', '[या]वत्')
# doubts raised by pass B are kept, marked
B = {r['n']: r for r in json.load(open('passB/text.json', encoding='utf-8'))}
for r in A:
    r['uncertain'] = list(r['uncertain']) + ['pass B: ' + x for x in B.get(r['n'], {}).get('uncertain', [])]
    r['decisions'] = [f"{d['id']} ({dec[d['id']]['decision']}): {dec[d['id']]['page_shows']}" for d in rows if int(d['unitA']) == r['n']]
import os; os.makedirs('established', exist_ok=True)
json.dump(A, open('established/text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(log), 'changes applied to Pass A'); [print(*x) for x in log if 'skipped' in x[1]]

# ---- footnotes: text settled from the page images (compare/footnotes.tsv); placement as decided there ----
FN = {r['unit']: r for r in csv.DictReader(open('compare/footnotes.tsv', encoding='utf-8'), delimiter='\t')}
E = {r['n']: r for r in A}
for u, r in FN.items():
    E[int(u)]['footnotes'] = [x for x in r['footnotes'].split(' || ') if x] if r['footnotes'] != '-' else []
    if r['note']: E[int(u)]['notes'] = E[int(u)]['notes'] + [r['note']]
json.dump(A, open('established/text.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(FN), 'footnote records set')
