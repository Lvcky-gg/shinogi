#!/usr/bin/env python3
"""Adds tools/school_pairs.tsv (a|b|source keys|text) to stories.json "apart". Safe to rerun.
Run it after the other add_* scripts: some of them drop pairs that cite their own source."""
import json, re, sys
raw = open('data/stories.json').read(); D = json.loads(raw)
SC = json.load(open('data/schools.json')); sch = {x['id'] for x in SC}
ids = [r for r in json.load(open('data/smiths.json'))]
col = next(i for i in range(len(ids[0])) if sum(isinstance(r[i], str) and r[i] in sch for r in ids) > len(ids) * .9)
sid = {r[0]: r[col] for r in ids}
keys = {s: set() for s in sch}                       # source keys already cited on a school's card or its smiths' cards
cites = lambda t: {k.strip() for g in re.findall(r'\[\[([^\]]+)\]\]', t) for k in g.split(',')}
for s, v in D['school'].items():
    for t in v.get('k', []) + v.get('p', []): keys[s] |= cites(t)
for m, v in D['smith'].items():
    if sid.get(m) in keys:
        for t in v.get('k', []) + v.get('p', []): keys[sid[m]] |= cites(t)
# notes on a third card that speak about one of the two schools: Bizen next to Seki, Bizen's nie, late Sōshū hitatsura, schools counted as one
ALSO = {('yoshii', 'sueseki'): 'kdn-26', ('soshu', 'soden'): 'kss-106', ('suesoma', 'shimada'): 'hno-103', ('taima', 'shikkake'): 'kdk-36'}
D['apart'] = [x for x in D['apart'] if x.get('by') != 'pairs']
for x in D['apart']:
    for i in (x['a'], x['b']):
        s = i if x['k'] == 'school' else sid.get(i)
        if s in keys: keys[s] |= cites(x['t'])
seen, bad, n = set(), [], 0
for i, l in enumerate(open('tools/school_pairs.tsv'), 1):
    if l.startswith('#') or not l.strip(): continue
    a, b, ks, t = [c.strip() for c in l.rstrip('\n').split('|')]
    if a not in sch or b not in sch or a == b: bad.append((i, 'school', a, b)); continue
    if frozenset((a, b)) in seen: bad.append((i, 'twice', a, b))
    seen.add(frozenset((a, b)))
    for k in ks.split(','):
        if k not in D['src']: bad.append((i, 'no such source', k))
        elif k not in keys[a] | keys[b] and ALSO.get((a, b)) != k: bad.append((i, 'source not on either card', k, a, b))
    D['apart'].append({'k': 'school', 'a': a, 'b': b, 't': f'{t} [[{ks}]]', 'by': 'pairs'}); n += 1
if bad: sys.exit('\n'.join(map(str, bad)))
# a card shows its first two comparisons and folds the rest, so the schools with the most similar profiles come first
F = {x['id']: {k: int(v) for k, v in (c.split(':') for c in x['f'].split())} for x in SC}
size = {i: sum(v * v for v in f.values()) ** .5 for i, f in F.items()}
like = lambda a, b: sum(v * F[b].get(k, 0) for k, v in F[a].items()) / size[a] / size[b]
D['apart'] = [x for x in D['apart'] if x['k'] != 'school'] + sorted((x for x in D['apart'] if x['k'] == 'school'), key=lambda x: -like(x['a'], x['b']))
open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
have = {s for x in D['apart'] if x['k'] == 'school' for s in (x['a'], x['b'])}
print(n, 'school pairs; schools with none:', sorted(sch - have))
