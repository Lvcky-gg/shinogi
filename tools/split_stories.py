#!/usr/bin/env python3
"""Cut data/stories.json into small files, so a card loads its own school's stories and not everyone's.

    python3 tools/split_stories.py          # write data/st/
    python3 tools/split_stories.py --check  # only say whether data/st/ is up to date

data/stories.json stays the master: edit that, never data/st/. Run this after every change to it
(check_data.py fails if you forget). The page uses:

  data/st/index.json     named swords without their history, the feature lists, who counts as one,
                         exhibition lists, and the ids of smiths without a written story
  data/st/<school>.json  that school's and its smiths' stories, signatures, named swords, blades,
                         comparisons and the sources they cite
  data/stories.json      search, and whenever a small file will not load

"i" on a named sword or comparison is its place in the master list, so parts loaded in any order sort back the same way.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'data', 'st')
load = lambda n: json.load(open(os.path.join(ROOT, 'data', n + '.json'), encoding='utf-8'))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')) + '\n'


def build():
    """{file name: text} for everything in data/st/."""
    D, smiths, schools = load('stories'), load('smiths'), load('schools')
    home = {s[0]: s[3] for s in smiths}
    at = lambda kind, i: home.get(i) if kind == 'smith' else i
    parts = {s['id']: {k: {} for k in ('smith', 'school', 'mei', 'blades')} | {k: [] for k in ('named', 'apart', 'dozen')} for s in schools}
    for k in ('smith', 'mei', 'blades'):
        for i, e in D[k].items():
            if i in home: parts[home[i]][k][i] = e
    for i, e in D['school'].items(): parts[i]['school'][i] = e
    for n, x in enumerate(D['named']):
        for sid in {home.get(x.get('id')), x.get('sc')} - {None, ''}: parts[sid]['named'].append({**x, 'i': n})
    for n, x in enumerate(D['apart']):
        for sid in {at(x['k'], x['a']), at(x['k'], x['b'])} - {None}: parts[sid]['apart'].append({**x, 'i': n})
    for n, x in enumerate(D['dozen']):
        for sid in {at(x['k'], i) for i in x['ids']} - {None}: parts[sid]['dozen'].append({**x, 'i': n})

    def sources(o):
        """every source an object cites: [[a,b]] in text, s fields, and a signature list's Nihonto Club page"""
        used = set()
        def walk(v):
            if isinstance(v, str):
                for m in re.findall(r'\[\[([^\]]+)\]\]', v): used.update(k.strip() for k in m.split(','))
            elif isinstance(v, dict):
                if isinstance(v.get('s'), str): used.update(k.strip() for k in v['s'].split(','))
                if isinstance(v.get('h'), str): used.add('nc-' + v['h'])
                for x in v.values(): walk(x)
            elif isinstance(v, list):
                for x in v: walk(x)
        walk(o)
        return {k: v for k, v in D['src'].items() if k in used}

    out = {}
    for sid, p in parts.items():
        src = sources(p); del p['dozen']  # the groups themselves are in the index; only their sources are needed here
        out[sid + '.json'] = dump({**{k: v for k, v in p.items() if v}, 'src': src})
    light = [{k: v for k, v in x.items() if k != 'p'} | {'i': n} for n, x in enumerate(D['named'])]
    # a sword with no known smith or school has no school file, so its history stays here
    for x, y in zip(light, D['named']):
        if y.get('id') not in home and not y.get('sc') and y.get('p'): x['p'] = y['p']
    lone = [x for x in light if x.get('id') not in home and not x.get('sc')]
    out['index.json'] = dump({'named': light, 'feat': D['feat'], 'dozen': D['dozen'], 'lists': D['lists'],
                              'bare': [i for i in home if not (D['smith'].get(i) or {}).get('p')], 'src': sources([D['feat'], lone])})
    return out


def stale(out):
    """names of files in data/st/ that are missing, out of date or left over"""
    have = set(os.listdir(OUT)) if os.path.isdir(OUT) else set()
    read = lambda n: open(os.path.join(OUT, n), encoding='utf-8').read()
    return sorted([n for n, t in out.items() if n not in have or read(n) != t] + [n for n in have if n.endswith('.json') and n not in out])


if __name__ == '__main__':
    out = build(); old = stale(out)
    if '--check' in sys.argv:
        print(f'{len(old)} files out of date: run python3 tools/split_stories.py' if old else 'data/st/ is up to date'); sys.exit(bool(old))
    os.makedirs(OUT, exist_ok=True)
    for n in old:
        p = os.path.join(OUT, n)
        if n in out: open(p, 'w', encoding='utf-8').write(out[n])
        else: os.remove(p)
    print(f'{len(out)} files, {len(old)} changed')
