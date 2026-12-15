#!/usr/bin/env python3
"""Kantei notes from the NBTHK's English edition of Tōken Bijutsu (nos. 662–814, 2012–2024), archived from touken.or.jp.

Source PDFs: https://www.touken.or.jp/Portals/0/pdf/english/tobi_translation/ (read from the Wayback Machine, 15 Dec 2026).
The magazine is copyrighted: facts only, reworded, each with the issue it came from. No pictures are taken from it.
Notes live in tools/nbthk_notes.tsv:  kind | id (or a,b) | issues (662 or 662,670) | text
  k / p   smith kantei note / smith story       sk / sp  the same for a school
  a / as  how to tell smith a from smith b      (as = schools)
Every run removes what this script added before and adds the file again, so wording can be edited freely.
Run from repo root: python3 tools/add_nbthk.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = {}
for l in open('tools/nbthk_issues.tsv'):
    if l.startswith('#'): continue
    no, ym, u = l.rstrip('\n').split('|'); SRC['tb-' + no] = [f'NBTHK, Tōken Bijutsu no. {no} ({ym}), English edition', u]
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw)
    ids = {r[0] for r in json.load(open('data/smiths.json'))}; sch = {x['id'] for x in json.load(open('data/schools.json'))}
    mine = re.compile(r'\[\[tb-\d+(,tb-\d+)*\]\]$')
    for g in ('smith', 'school'):
        for v in D[g].values():
            for f in ('k', 'p'):
                if f in v: v[f] = [t for t in v[f] if not mine.search(t)]
    D['apart'] = [x for x in D['apart'] if not mine.search(x['t'])]
    for k in [k for k in D['src'] if re.match(r'tb-\d+$', k)]: del D['src'][k]
    n = 0; bad = []
    for i, l in enumerate(open('tools/nbthk_notes.tsv'), 1):
        if l.startswith('#') or not l.strip(): continue
        kind, who, iss, t = [x.strip() for x in l.rstrip('\n').split('|', 3)]
        ks = ['tb-' + x.strip() for x in iss.split(',')]
        for k in ks:
            if k not in SRC: bad.append((i, k)); continue
            D['src'][k] = SRC[k]
        t = t + ' [[' + ','.join(ks) + ']]'
        pool = sch if kind in ('sk', 'sp', 'as') else ids
        who = who.split(',')
        if [w for w in who if w not in pool]: bad.append((i, who)); continue
        if kind in ('a', 'as'): D['apart'].append({'k': 'school' if kind == 'as' else 'smith', 'a': who[0], 'b': who[1], 't': t})
        else: D['school' if kind[0] == 's' else 'smith'].setdefault(who[0], {'k': [], 'p': []}).setdefault(kind[-1], []).append('NBTHK: ' + t)
        n += 1
    assert not bad, bad
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(n, 'NBTHK notes from', len([k for k in D['src'] if re.match(r'tb-\d+$', k)]), 'issues')
main()
