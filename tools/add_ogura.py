#!/usr/bin/env python3
"""Fittings notes from Ogura Sōemon, Nihon Tsubakō-roku (日本鐔工録), 1925, read from the National Diet Library's text layer: https://dl.ndl.go.jp/pid/1871584
Ogura quotes Wada Tsunashirō's survey and the collector Akiyama Kyūsaku at length; the notes name whoever is speaking. Facts only, reworded.
Notes live in tools/ogura_notes.tsv (fittings school | frame | text). Every run removes what this script added before and adds it again.
Run from repo root: python3 tools/add_ogura.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
MINE = re.compile(r'\[\[ogs-\d+\]\]$')
def main():
    raw = open('data/fittings.json').read(); F = json.loads(raw); fs = {x['id']: x for x in F['schools']}
    for x in fs.values(): x['p'] = [t for t in x['p'] if not MINE.search(t)]
    for k in [k for k in F['src'] if k.startswith('ogs-')]: del F['src'][k]
    n = 0
    for l in open('tools/ogura_notes.tsv'):
        if l.startswith('#') or not l.strip(): continue
        who, fr, t = [x.strip() for x in l.split('|', 2)]
        F['src'][f'ogs-{fr}'] = [f'Ogura Sōemon, Nihon Tsubakō-roku (日本鐔工録), 1925, National Diet Library, frame {fr}', f'https://dl.ndl.go.jp/pid/1871584/1/{fr}']
        fs[who]['p'].append(f'{t} [[ogs-{fr}]]'); n += 1
    open('data/fittings.json', 'w').write(json.dumps(F, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(n, 'fittings notes from Ogura 1925')
main()
