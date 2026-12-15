#!/usr/bin/env python3
"""Add the signed blades in tools/touken_blades.tsv to data/stories.json. Idempotent.

The rows come from the exhibition lists (出品目録) that the Japanese Sword Museum / NBTHK publishes as PDFs:
each gives type, signature, length and designation. Dates are converted from the era year in the signature.
Run after add_records.py, which rebuilds `blades` from tools/blades.tsv."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
LISTS = dict(l.rstrip('\n').split('|') for l in open('tools/touken_lists.tsv') if not l.startswith('#'))
def main():
    D = json.load(open('data/stories.json')); ids = {r[0] for r in json.load(open('data/smiths.json'))}
    B = D['blades']
    for v in B.values(): v[:] = [b for b in v if not b[7].startswith('tk:')]
    n = 0
    for ln in open('tools/touken_blades.tsv'):
        if ln.startswith('#') or not ln.strip(): continue
        sid, t, mei, y, L, des, mus, key = ln.rstrip('\n').split('|')
        assert sid in ids, sid; assert key in LISTS, key
        B.setdefault(sid, []).append([t, mei, int(y or 0), float(L or 0), 0, des, mus, 'tk:' + key]); n += 1
    rank = {'N': 0, 'I': 1, 'B': 2, 'Q': 3, 'J': 4, '': 5}
    for v in B.values(): v.sort(key=lambda b: (b[2] or 9999, rank[b[5]], b[0]))
    D['blades'] = {k: v for k, v in sorted(B.items()) if v}; D['lists'] = LISTS
    json.dump(D, open('data/stories.json', 'w'), ensure_ascii=False, indent=0)
    print(n, 'blades from the Sword Museum lists;', len(D['blades']), 'smiths,', sum(map(len, D['blades'].values())), 'blades in all')
if __name__ == '__main__': main()
