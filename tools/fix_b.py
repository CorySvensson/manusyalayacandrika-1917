#!/usr/bin/env python3
"""Pass B self-check fix: replace OLD by NEW in the deva of record N and log it.
Usage: python3 tools/fix_b.py N OLD NEW "reason" """
import json, sys
n, old, new, why = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
p = 'passB/text.json'; d = json.load(open(p, encoding='utf-8'))
r = [r for r in d if r['n'] == n][0]
assert r['deva'].count(old) == 1, (n, old, r['deva'].count(old))
r['deva'] = r['deva'].replace(old, new)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(p, 'a').write('\n')
open('passB/METHOD.md', 'a', encoding='utf-8').write(f'- Self-check, record {n}: "{old}" -> "{new}" ({why}).\n')
print('fixed', n)
