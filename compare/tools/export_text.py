#!/usr/bin/env python3
"""compare/tools/export_text.py: write the established text as plain text (the printed lines of each unit, a blank line between
units; the editor's footnotes are left out), in Devanagari and in IAST, into release/. Run from the repository root, after establish.py."""
import json, os, re, sys
os.makedirs('release', exist_ok=True)
sys.path.insert(0, 'compare/tools')
from deva2iast import translit as transliterate
recs = sorted(json.load(open('established/text.json', encoding='utf-8')), key=lambda r: r['n'])
head = ["Manuṣyālayacandrikā, as printed in Trivandrum Sanskrit Series LVI (Trivandrum 1917), ed. T. Gaṇapati Śāstrī.",
        'Letter-by-letter transcription from the page images, version 0.9 (public review draft). The text as printed, without the footnote figures; the editor\'s footnotes, scan pages, doubts and decisions are in established/text.json.']
clean = lambda s: re.sub(r'\[\d+(?:, ?\d+)*\]', '', s)
open('release/manusyalayacandrika_1917_tss_lvi_devanagari.txt', 'w', encoding='utf-8').write('\n\n'.join(head + [clean(r['deva']) for r in recs]) + '\n')
open('release/manusyalayacandrika_1917_tss_lvi_iast.txt', 'w', encoding='utf-8').write('\n\n'.join(head + ['\n'.join(transliterate(x) for x in clean(r['deva']).split('\n')) for r in recs]) + '\n')
print('units', len(recs))
