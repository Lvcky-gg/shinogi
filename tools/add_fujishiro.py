#!/usr/bin/env python3
"""Notes from Fujishiro Yoshio, Nihon Tōkō Jiten (shintō volume 1937, kotō volume 1938), public domain at the National Diet Library:
https://dl.ndl.go.jp/pid/1116191 and https://dl.ndl.go.jp/pid/1116200. Read from the library's text layer and checked against page images where a date was doubtful.
Notes live in tools/fujishiro_notes.tsv: kind | id | volume:frame | text. Kinds as in add_nbthk.py. The tang pictures from the same book come through tools/photos.tsv.
Every run removes what this script added before and adds the file again. Run from repo root: python3 tools/add_fujishiro.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
VOL = {'s': ('shintō volume, 1937', 1116191), 'k': ('kotō volume, 1938', 1116200)}
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw); rs = open('data/smiths.json').read()
    old = '"suishinshi","SS","c. 1830–1860","","Masahide\'s grandson. Hawley SAD325."'
    rs = rs.replace(old, '"suishinshi","SS","c. 1804–1825","","Masahide\'s son; later the second Masahide. Hawley SAD325."'); open('data/smiths.json', 'w').write(rs)
    L = open('data/lineage.json').read(); open('data/lineage.json', 'w').write(L.replace('["masahide","sadahide_suishin","t"]', '["masahide","sadahide_suishin","f"]'))
    ids = {r[0] for r in json.loads(rs)}; sch = {x['id'] for x in json.load(open('data/schools.json'))}
    mine = re.compile(r'\[\[fj-[sk]\d+\]\]$')
    for g in ('smith', 'school'):
        for v in D[g].values():
            for f in ('k', 'p'):
                if f in v: v[f] = [t for t in v[f] if not mine.search(t)]
    D['apart'] = [x for x in D['apart'] if not mine.search(x['t'])]
    for k in [k for k in D['src'] if re.match(r'fj-[sk]\d+$', k)]: del D['src'][k]
    n = 0; bad = []
    for i, l in enumerate(open('tools/fujishiro_notes.tsv'), 1):
        if l.startswith('#') or not l.strip(): continue
        kind, who, pg, t = [x.strip() for x in l.rstrip('\n').split('|', 3)]
        v, p = pg.split(':'); name, pid = VOL[v]; k = f'fj-{v}{p}'
        D['src'][k] = [f'Fujishiro Yoshio, Nihon Tōkō Jiten ({name}), image {p}, National Diet Library', f'https://dl.ndl.go.jp/pid/{pid}/1/{p}']
        pool = sch if kind in ('sk', 'sp', 'as') else ids; who = who.split(',')
        if [w for w in who if w not in pool]: bad.append((i, who)); continue
        t = t + f' [[{k}]]'
        if kind in ('a', 'as'): D['apart'].append({'k': 'school' if kind == 'as' else 'smith', 'a': who[0], 'b': who[1], 't': t})
        else: D['school' if kind[0] == 's' else 'smith'].setdefault(who[0], {'k': [], 'p': []}).setdefault(kind[-1], []).append(t if t.startswith('Fujishiro ') else 'Fujishiro: ' + t)
        n += 1
    assert not bad, bad
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(n, 'Fujishiro notes')
main()
