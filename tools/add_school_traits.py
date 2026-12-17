#!/usr/bin/env python3
"""Raises the kantei weights of schools from tools/school_traits.tsv, in place in data/schools.json. Safe to rerun; never lowers a weight.
A smith whose own point matched or beat the old school weight is raised with the school, so nobody cited for a trait falls below their schoolmates."""
import json, re, sys
F = {i[0] for g in json.load(open('data/features.json')) for i in g['items']}
D = json.load(open('data/stories.json')); M = json.load(open('data/smiths.json'))
p = 'data/schools.json'; s = open(p).read(); S = {x['id']: x for x in json.loads(s)}
col = next(i for i in range(len(M[0])) if sum(isinstance(r[i], str) and r[i] in S for r in M) > len(M) * .9)
sid = {r[0]: r[col] for r in M}
cites = lambda t: {k.strip() for g in re.findall(r'\[\[([^\]]+)\]\]', t) for k in g.split(',')}
keys = {i: set() for i in S}
for kind in ('school', 'smith'):
    for i, v in D[kind].items():
        j = i if kind == 'school' else sid.get(i)
        for t in v.get('k', []) + v.get('p', []):
            if j in keys: keys[j] |= cites(t)
for x in D['apart']:
    for i in (x['a'], x['b']):
        j = i if x['k'] == 'school' else sid.get(i)
        if j in keys: keys[j] |= cites(x['t'])
bad, up, new = [], [], []
for n, l in enumerate(open('tools/school_traits.tsv'), 1):
    if l.startswith('#') or not l.strip(): continue
    i, tr, src = [c.strip() for c in l.split('|')]
    if i not in S: bad.append((n, 'school', i)); continue
    bad += [(n, 'source not on a card of', i, k) for k in src.split() if k not in keys[i]]
    f = dict(c.split(':') for c in S[i]['f'].split())
    for c in tr.split():
        k, w = c.split(':')
        if k not in F: bad.append((n, 'feature', k)); continue
        if k in S[i]['x'].split(): bad.append((n, 'the school lists it as rare', i, k)); continue
        if int(f.get(k, 0)) < int(w): (up if k in f else new).append((i, k, f.get(k, 0), w)); f[k] = w
    v = ' '.join(f'{k}:{w}' for k, w in f.items())
    if v != S[i]['f']:
        a = s.index('{"id":"%s"' % i); old = '"f":"%s"' % S[i]['f']; b = s.index(old, a); s = s[:b] + '"f":"%s"' % v + s[b + len(old):]
if bad: sys.exit('\n'.join(map(str, bad)))
q = 'data/smiths.json'; m = open(q).read(); N = 0
for i, k, was, now in up + new:
    for r in M:
        if r[col] != i or not r[6]: continue
        own = re.search(rf'(?<!\S){k}:(\d)', r[6])
        if own and int(was) <= int(own[1]) < int(now) and int(own[1]) > 0:
            row = m.index('["%s"' % r[0]); old = '"%s"' % r[6]; b = m.index(old, row); assert b - row < 600, r[0]
            r[6] = r[6][:own.start()] + f'{k}:{now}' + r[6][own.end():]; m = m[:b] + '"%s"' % r[6] + m[b + len(old):]; N += 1
assert json.loads(m) == M
json.loads(s); open(p, 'w').write(s); open(q, 'w').write(m); print(N, 'smith points raised with their school;', end=' '); print(len(new), 'traits added,', len(up), 'raised')
