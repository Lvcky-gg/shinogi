#!/usr/bin/env python3
"""Stories from two public-domain books at the National Diet Library, read from the library's text layer:
Takase Shinkyō (pen name Ukō), Tōken-dan, 1910: https://dl.ndl.go.jp/pid/854220
Kenwaroku, 1912, talks given from 1898 by Betsuyaku Nariyoshi (vol. 1) and Imamura Chōga (vol. 2): https://dl.ndl.go.jp/pid/854113 and 854114
Notes live in tools/kenwa_notes.tsv. Every run removes what this script added before and adds the file again. Run from repo root: python3 tools/add_kenwa.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BOOK = {'t': ('tdn', 854220, 'Takase Shinkyō (pen name Ukō, 高瀨羽皐), Tōken-dan (刀劍談), 1910'),
        '1': ('kw1', 854113, 'Betsuyaku Nariyoshi, Kenwaroku (劍話錄), vol. 1, 1912'),
        '2': ('kw2', 854114, 'Imamura Chōga, Kenwaroku (劍話錄), vol. 2, 1912')}
MINE = re.compile(r'\[\[(tdn|kw1|kw2)-\d+\]\]$')
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw)
    ids = {r[0] for r in json.load(open('data/smiths.json'))}; sch = {x['id'] for x in json.load(open('data/schools.json'))}
    named = {x['jp']: x for x in D['named']}
    for v in [*D['smith'].values(), *D['school'].values(), *D['named']]:
        for f in ('k', 'p'):
            if f in v: v[f] = [t for t in v[f] if not MINE.search(t)]
    for x in D['named']:
        if x.get('p') == []: del x['p']
    for k in [k for k in D['src'] if re.match(r'(tdn|kw1|kw2)-\d+$', k)]: del D['src'][k]
    n = 0; bad = []
    for i, l in enumerate(open('tools/kenwa_notes.tsv'), 1):
        if l.startswith('#') or not l.strip(): continue
        kind, who, ref, t = [x.strip() for x in l.rstrip('\n').split('|', 3)]
        b, fr = ref.split(':'); pre, pid, name = BOOK[b]; k = f'{pre}-{fr}'
        if who not in (named if kind == 'n' else sch if kind[0] == 's' else ids): bad.append((i, who)); continue
        D['src'][k] = [f'{name}, National Diet Library, frame {fr}', f'https://dl.ndl.go.jp/pid/{pid}/1/{fr}']
        t += f' [[{k}]]'
        if kind == 'n': named[who].setdefault('p', []).append(t)
        else: D['school' if kind[0] == 's' else 'smith'].setdefault(who, {'k': [], 'p': []}).setdefault(kind[-1], []).append(t)
        n += 1
    assert not bad, bad
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(n, 'notes from Tōken-dan and Kenwaroku')
main()
