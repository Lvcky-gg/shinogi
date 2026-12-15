#!/usr/bin/env python3
"""Histories of named swords, and named swords the atlas did not have yet, reworded from the Japanese Wikipedia's separate articles on them (CC BY-SA; facts only).
tools/named_new.tsv: kanji | romaji | smith id, or @school:maker text when the smith is unknown | type | designation | holder | article | a (1 = attributed, unsigned) | lost (1)
tools/named_notes.tsv: kanji | article | text
Every run removes what this script added before and adds both files again. Run from repo root: python3 tools/add_named.py
"""
import json, re, os
from urllib.parse import quote
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
MINE = re.compile(r'\[\[ws-[^\]]+\]\]$')
def rows(p, n):
    for i, l in enumerate(open(p), 1):
        if l.startswith('#') or not l.strip(): continue
        c = [x.strip() for x in l.rstrip('\n').split('|', n - 1)]
        assert len(c) == n, (p, i, l[:60])
        yield c
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw)
    ids = {r[0] for r in json.load(open('data/smiths.json'))}
    sch = {x['id'] for x in json.load(open('data/schools.json'))}
    D['named'] = [x for x in D['named'] if not x['s'].startswith('ws-')]
    for x in D['named']:
        if 'p' in x:
            x['p'] = [t for t in x['p'] if not MINE.search(t)]
            if not x['p']: del x['p']
    for k in [k for k in D['src'] if k.startswith('ws-')]: del D['src'][k]
    def src(a):
        k = 'ws-' + a.replace(' ', '_')
        D['src'][k] = [f'Wikipedia (Japanese), “{a}”, retrieved 15 Dec 2026', 'https://ja.wikipedia.org/wiki/' + quote(a.replace(' ', '_'))]
        return k
    have = {x['jp'] for x in D['named']}; new = 0
    for jp, n, sid, t, d, h, art, a, lost in rows('tools/named_new.tsv', 9):
        x = {'jp': jp, 'n': n, 's': src(art), 't': t}
        if sid.startswith('@'):
            sc, x['mk'] = sid[1:].split(':', 1)
            if sc:
                assert sc in sch, sc
                x['sc'] = sc
        else: assert sid in ids, sid; x['id'] = sid
        assert jp not in have, jp; have.add(jp)
        if d: x['d'] = d
        if h: x['h'] = h
        if a: x['a'] = 1
        if lost: x['lost'] = 1
        D['named'].append(x); new += 1
    by = {x['jp']: x for x in D['named']}; n = 0
    for jp, art, t in rows('tools/named_notes.tsv', 3):
        by[jp].setdefault('p', []).append(f'{t} [[{src(art)}]]'); n += 1
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(new, 'new named swords,', n, 'notes')
main()
