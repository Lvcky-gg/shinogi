"""Check data/*.json for broken references. Run from repo root: python3 tools/check_data.py
Exits non-zero on errors; prints warnings (likely duplicates) without failing."""
import os, json, sys, collections
PER = {'H','KE','KM','KL','NB','MO','ML','SH','SS','GD'}
S = json.load(open('data/smiths.json')); C = json.load(open('data/schools.json'))
L = json.load(open('data/lineage.json')); F = json.load(open('data/features.json'))
codes = {i[0] for g in F for i in g['items']}; sch = {c['id'] for c in C}
err, warn = [], []
def wts(s, where):
    for t in (s or '').split():
        c, _, w = t.partition(':')
        if c not in codes: err.append(f'{where}: unknown feature {c}')
        if w not in ('0','1','2','3'): err.append(f'{where}: bad weight {t}')
ids = collections.Counter(r[0] for r in S)
err += [f'duplicate smith id {k}' for k, v in ids.items() if v > 1]
for r in S:
    if len(r) != 8: err.append(f'{r[0]}: {len(r)} fields'); continue
    if r[3] not in sch: err.append(f'{r[0]}: unknown school {r[3]}')
    bad = set(r[4].split()) - PER
    if bad: err.append(f'{r[0]}: unknown period {bad}')
    if not r[7]: warn.append(f'{r[0]}: no note')
    wts(r[6], r[0])
for c in C: wts(c.get('f'), 'school ' + c['id'])
for a, b, k in L['edges']:
    for x in (a, b):
        if x not in ids: err.append(f'edge {a}->{b}: unknown smith {x}')
    if k not in L['kinds']: err.append(f'edge {a}->{b}: unknown kind {k}')
    if a == b: err.append(f'self edge {a}')
pairs = collections.Counter(frozenset(e[:2]) for e in L['edges'])
err += [f'duplicate edge {set(p)}' for p, v in pairs.items() if v > 1]
try: A = json.load(open('data/aliases.json'))
except FileNotFoundError: A = {}
for o, n in A.items():
    if n not in ids: err.append(f'alias {o} -> unknown smith {n}')
    if o in ids: err.append(f'alias {o} is still a smith id')
names = collections.defaultdict(list)
for r in S: names[(r[1], r[3])].append(r[0])
warn += [f'same name and school: {v}' for v in names.values() if len(v) > 1]
# works photos (data/images.json): known smith, credit fields, free licence, no duplicates
FREE = ('CC0', 'CC BY', 'Public domain', 'CC BY-SA', 'CC BY-NC')
try: IM = json.load(open('data/images.json'))
except FileNotFoundError: IM = {}
seen = {}
for sid, ws in IM.items():
    if sid not in ids: err.append(f'images: unknown smith {sid}')
    for w in ws:
        miss = [k for k in ('c', 'u', 'f', 'lic', 'src') if not w.get(k)]
        if miss: err.append(f'images {sid}: missing {miss}')
        if not str(w.get('lic', '')).startswith(FREE): err.append(f'images {sid}: licence not recognised: {w.get("lic")}')
        for k in ('u', 'f'):
            v = str(w.get(k, ''))
            if k == 'u' and v.startswith('img/'):  # public-domain plate stored in the repo
                if not os.path.isfile(v): err.append(f'images {sid}: local image missing: {v}')
            elif not v.startswith('https://'): err.append(f'images {sid}: {k} is not https')
        if w.get('u') in seen: warn.append(f'images: same photo on {seen[w["u"]]} and {sid}')
        seen[w.get('u')] = sid
# fittings photos (data/fittings.json schools[].w): same fields and rules
FT = json.load(open('data/fittings.json'))
for fs in FT['schools']:
    for w in fs.get('w', []):
        sid = 'fitting ' + fs['id']
        miss = [k for k in ('c', 'u', 'f', 'lic', 'src') if not w.get(k)]
        if miss: err.append(f'{sid}: missing {miss}')
        if not str(w.get('lic', '')).startswith(FREE): err.append(f'{sid}: licence not recognised: {w.get("lic")}')
        for k in ('u', 'f'):
            v = str(w.get(k, ''))
            if k == 'u' and v.startswith('img/'):  # public-domain plate stored in the repo
                if not os.path.isfile(v): err.append(f'{sid}: local image missing: {v}')
            elif not v.startswith('https://'): err.append(f'{sid}: {k} is not https')
        if w.get('u') in seen: warn.append(f'images: same photo on {seen[w["u"]]} and {sid}')
        seen[w.get('u')] = sid
if '--links' in sys.argv:  # slow: fetch every image once
    import urllib.request, time
    for u, sid in seen.items():
        if u.startswith("img/"): continue  # local file, checked above
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shinogi-research/1.0 (personal study app)'}), timeout=30)
            if not r.headers.get('Content-Type', '').startswith('image'): err.append(f'images {sid}: not an image {u}')
        except Exception as e: err.append(f'images {sid}: {e} {u}')
        time.sleep(.4)
# the small story files the page loads must match the master
import split_stories as _sp
_old = _sp.stale(_sp.build())
if _old: err.append(f'data/st: {len(_old)} files out of date ({", ".join(_old[:4])}): run python3 tools/split_stories.py')
# stories: known ids, list-shaped entries, every [[citation]] has a source
import re as _re
ST = json.load(open('data/stories.json', encoding='utf-8'))
_ids = {'smith': set(ids), 'school': set(sch)}
for g in ('smith', 'school'):
    for i, e in ST.get(g, {}).items():
        if i not in _ids[g]: err.append(f'stories {g} {i}: unknown id')
        for k in ('p', 'k'):
            if k in e and not isinstance(e[k], list): err.append(f'stories {g} {i}: {k} is not a list')
        if not e.get('p') and not e.get('k'): warn.append(f'stories {g} {i}: empty entry')
        for f in ('k', 'p'):
            if len(e.get(f) or []) != len(set(e.get(f) or [])): err.append(f'stories {g} {i}: the same note twice in {f}')
_txt = [t for g in ('smith', 'school') for e in ST.get(g, {}).values() for k in ('p', 'k') for t in e.get(k, [])]
_txt += [t for x in ST.get('named', []) for t in x.get('p', [])]
for x in ST.get('apart', []):
    g = x.get('k')
    if g not in _ids: err.append(f'stories apart: bad kind {g}'); continue
    for i in (x.get('a'), x.get('b')):
        if i not in _ids[g]: err.append(f'stories apart: unknown {g} {i}')
    if x.get('a') == x.get('b'): err.append(f'stories apart: {x.get("a")} paired with itself')
    if not _re.search(r'\[\[[^\]]+\]\]', x.get('t', '')): err.append(f'stories apart {x.get("a")}/{x.get("b")}: no citation')
    _txt.append(x.get('t', ''))
for x in ST.get('dozen', []):
    g = x.get('k')
    if g not in _ids: err.append(f'stories dozen: bad kind {g}'); continue
    ids = x.get('ids', [])
    if len(ids) < 2 or len(set(ids)) != len(ids): err.append(f'stories dozen {ids}: needs two or more distinct ids')
    for i in ids:
        if i not in _ids[g]: err.append(f'stories dozen: unknown {g} {i}')
    if not x.get('s'): err.append(f'stories dozen {ids}: no source')
    _txt.append(f"[[{x.get('s', '')}]]")
for t in _txt:
    for ks in _re.findall(r'\[\[([^\]]+)\]\]', t):
        for k in ks.split(','):
            if k.strip() not in ST['src']: err.append(f'stories: citation {k.strip()} has no source')
for i, bs in ST.get('blades', {}).items():
    if i not in _ids['smith']: err.append(f'blades: unknown smith {i}')
    for b in bs:
        if len(b) != 8: err.append(f'blades {i}: {len(b)} fields'); continue
        t, mei, y, nag, sori, des, mus, u = b
        if not t or not mei: err.append(f'blades {i}: no type or mei')
        if y and not 900 <= y <= 2030: err.append(f'blades {i}: odd year {y}')
        if nag and not 5 <= nag <= 400: err.append(f'blades {i}: odd length {nag}')
        if des not in ('', 'N', 'I', 'B', 'Q', 'J') or mus not in ('', 'T', 'K', 'N', 'F', 'S'): err.append(f'blades {i}: bad code {des}/{mus}')
        if u.startswith('tk:') and u[3:] not in ST.get('lists', {}): err.append(f'blades {i}: unknown list {u}')
        if not _re.match(r'(bk:\d+|cb:\w+/.+|tk:\w+)$', u): err.append(f'blades {i}: bad record {u}')
# essays: each claim cited from the same card's notes, its numbers and names found there, and re-read when the notes change
import essays as _es
_known = _es.known_names(ST); _nm = {r[0]: r[1] for r in S}
for i, e in ST['smith'].items():
    if 'e' not in e: continue
    err += [f'essay {i}: {p}' for p in _es.problems(e, _nm.get(i, ''), _known, ST['src'])]
    _f = f'tools/essays/{i}.txt'
    if not os.path.isfile(_f) or [p.strip() for p in open(_f, encoding='utf-8').read().split('\n\n') if p.strip()] != e['e']: err.append(f'essay {i}: {_f} differs: run python3 tools/essays.py')
    if e.get('es') != _es.stamp(e): warn.append(f'essay {i}: its notes have changed. Re-read it, then run python3 tools/essays.py --reviewed {i}')
for w in warn: print('warn:', w)
for e in err: print('ERROR:', e)
print(f'{len(S)} smiths, {len(C)} schools, {len(L["edges"])} edges, {len(seen)} photos: {len(err)} errors, {len(warn)} warnings')
sys.exit(1 if err else 0)
