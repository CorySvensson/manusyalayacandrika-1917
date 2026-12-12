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
# footnote figures placed from the page images (review 2026-12-11): (unit, old, new); each must match once
FIGFIX = [
    (112, 'ध्रुवध[1]ान्य', 'ध्रुव[1]धान्य'),          # figure seen over व; [n] follows that akṣara
    (185, 'बह[2]लतुला', 'बहलतु[2]ला'),              # figure seen over तु
    (109, 'स्व[1]त्र्यंशेन', 'स्वत्र्यंशेन'),          # footnote belongs to 108 (compare/footnotes.tsv)
    (108, 'परिकल्प्यमा', 'परिक[1]ल्प्यमा'),          # no figure seen; placed by sense: variant 'ल्य' for ल्प्य (अभिकल्प्य in unit 107 fits too)
    (258, 'र्य[1]थेष्टम्', 'र्यथेष्टम्'),            # footnote belongs to 257
    (257, 'चाधमम्।', 'चाधम[1]म्।'),               # figure seen over the first म of -धमम् (recheck 2026-12-12)
    (243, 'लुपादयः', 'लुपादयः[1]'),               # figure seen over य; [n] follows the whole akṣara यः
    (31, 'तथा चेद्', 'तथा [1]चेद्'),               # no figure seen (the mark is the e-mātrā of चे); placed by sense: variant 'वे' for चे
    (52, 'वृतितया', 'वृतित[1]या'),                 # figure seen over the त of तया
]
for u, a, b in FIGFIX:
    r = byn[u]
    if r['deva'].count(a) != 1: raise SystemExit(f'FIGFIX {u}: {r["deva"].count(a)} matches of {a!r}')
    r['deva'] = r['deva'].replace(a, b)
for r in A:
    r['deva'] = re.sub(r' +\n', '\n', r['deva']).strip()
    # editorial restorations are bracketed as whole akṣaras ([या]वत्, not [य]ावत्)
    r['deva'] = r['deva'].replace('[य]ावत्', '[या]वत्')
# doubts raised by pass B are kept, marked
B = {r['n']: r for r in json.load(open('passB/text.json', encoding='utf-8'))}
for r in A:
    r['uncertain'] = list(r['uncertain']) + ['pass B: ' + x for x in B.get(r['n'], {}).get('uncertain', [])]
    r['decisions'] = [f"{d['id']} ({dec[d['id']]['decision']}): {dec[d['id']]['page_shows']}" for d in rows if int(d['unitA']) == r['n']]
# doubts settled by the comparison (review 2026-12-11): (unit, start of the doubt, replacement or None to drop)
SETTLED = [
    (31, 'footnote figure 1 on this page not yet located', 'no footnote figure is visible (the mark above चे is its e-mātrā); figure 1 placed by sense at चेद्, the variant \'वे\' being for चे'),
    (52, 'footnote figure on p. 17 not located', 'footnote figure 1 seen over the त of तया in वृतितया (recheck 2026-12-12)'),
    (109, 'footnote figure 1 placed by sense', None),
    (258, 'footnote figure 1 placed by sense', 'the footnote of scan p. 50 belongs to unit 257, where the figure is seen; a stain over the end of line 2'),
    (108, 'pass B: Figure 1 not clearly visible', 'no footnote figure is visible on scan p. 26; figure 1 placed by sense at परिकल्प्य (the variant \'ल्य\' would fit अभिकल्प्य in unit 107 equally)'),
    (55, 'first akṣara of lines 1 and 3 lost in the gutter', 'first akṣara of lines 1 and 3 lost in the gutter of this scan: [या] and [म] supplied by sense (the other DLI scan, 281060, is a different work)'),
    (247, 'footnote figure 1 not located', None),
    (118, 'the print is faint at the top of this page: [त्त] and [उत्त]', 'the print is faint at the top of this page: तत्तद् is read from traces (decision d028) and [उत्त] is restored by sense (crops p028_v03.png, p028_v03_enh.png); आदेर्घनं read with doubt'),
]
SETTLED += [
    (61, 'positions of footnote figures 1-3', 'footnote figures: the page prints २ (not १) over गा of -नागान्; taken as figure 1 by sense, since footnote 1 reads \'गौ\' (a misnumbered figure in the print); figure 3 seen over वृ of बाह्यावृतौ; figure 2 not seen, placed by sense at मुख्यं'),
    (61, 'रोगेरनागौन् as printed', 'रोगेरनागान्: the mark over गा is the footnote figure, not an au-mātrā (decision d017)'),
    (112, 'footnote figure 1 above ध्रुवे', 'footnote figure 1 seen over व of ध्रुव- (the mark is the figure, not an e-mātrā: decision d027)'),
]
for u, start, rep in SETTLED:
    r = byn[u]; hit = [x for x in r['uncertain'] if x.startswith(start)]
    if len(hit) != 1: raise SystemExit(f'SETTLED {u}: {len(hit)} doubts start {start!r}')
    r['uncertain'] = [(rep if x == hit[0] else x) for x in r['uncertain'] if not (x == hit[0] and rep is None)]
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
