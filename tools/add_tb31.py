#!/usr/bin/env python3
"""Notes from the NBTHK's Tōken Bijutsu, English edition No. 31 (Winter 1986/87), read from photos of a printed copy, 16 Dec 2026.
The journal is copyrighted: facts only, reworded, each with the article it came from. No pictures are taken from it.
Page 19 was not in the photos, so the Tameyasu blade and the start of the Suishinshi Masahide blade are not covered.
Notes live in tools/tb31_notes.tsv:  kind | id (or a,b) | article | text
  k / p   smith kantei note / smith story       sk / sp  the same for a school
  a / as  how to tell smith a from smith b      (as = schools)
  f       fittings school                       e        fittings era, by name
Adds one smith, Noritaka of the Senō group. Every run removes what this script added before and adds it again.
Run from repo root: python3 tools/add_tb31.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
J = 'Tōken Bijutsu, English edition No. 31 (Winter 1986/87), NBTHK'
ART = {'master': f'NBTHK, “Appreciation of Masterpieces: Sword”, {J}',
       'tosogu': f'Kobayashi Terumasa, “Appreciation of Masterpieces: Tōsōgu”, {J}',
       'hibisho': f'Homma Junji, “Kantō Hibi-shō (Memorandums on the Appraised Swords)”, {J}, pp. 7–9',
       'kansho': f'Hiyama Masanori, Kobayashi Terumasa, Suzuki Takuo, Takayama Takeshi and Tanobe Michihiro, “The Periodic Appreciation Meeting”, {J}, pp. 17–21',
       'shoami': f'Susumu Kashima, “Tōsōgu of the Edo Period (16): Shōami (1)”, {J}',
       'kanzan': f'Satō Kanzan, “Kanzan Tōken Kyōshitsu (27): Mei of the Kamakura Period”, {J}, pp. 28–32',
       'kantei': f'Tanobe Michihiro, “Comments on the Kantei Blade Autumn 1986: Bitchū no Kuni jū Tsugunao saku”, {J}, pp. 37–39',
       'hartley': f'D. S. Hartley, “Japanese Armor and Weapons (2)”, {J}'}
NEW = ["noritaka_senoo", "Senō Noritaka", "妹尾則高", "koaoe", "KE", "c. 1184–1204", "",
       "Said to have founded the Senō (Senoo) group of Bitchū, beside the Aoe group of Yasutsugu. One signed tachi known, a Jūyō Bijutsuhin."]
MINE = re.compile(r'\[\[tb31-\w+\]\]$')
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw)
    fraw = open('data/fittings.json').read(); F = json.loads(fraw)
    sraw = open('data/smiths.json').read()
    if f'["{NEW[0]}",' not in sraw:
        sraw = sraw.rstrip(); assert sraw.endswith(']\n]')
        sraw = sraw[:-2] + ',\n' + json.dumps(NEW, ensure_ascii=False, separators=(',', ':')) + '\n]\n'
        open('data/smiths.json', 'w').write(sraw)
    ids = {r[0] for r in json.loads(sraw)}; sch = {x['id'] for x in json.load(open('data/schools.json'))}
    fs = {x['id']: x for x in F['schools']}; er = {x['n']: x for x in F['eras']}
    for v in [*D['smith'].values(), *D['school'].values(), *fs.values(), *er.values()]:
        for f in ('k', 'p'):
            if f in v: v[f] = [t for t in v[f] if not MINE.search(t)]
    D['apart'] = [x for x in D['apart'] if not MINE.search(x['t'])]
    for X in (D, F):
        for k in [k for k in X['src'] if k.startswith('tb31-')]: del X['src'][k]
    n = 0; bad = []
    for i, l in enumerate(open('tools/tb31_notes.tsv'), 1):
        if l.startswith('#') or not l.strip(): continue
        kind, who, art, t = [x.strip() for x in l.rstrip('\n').split('|', 3)]
        pool = fs if kind == 'f' else er if kind == 'e' else sch if kind in ('sk', 'sp', 'as') else ids
        who = who.split(',') if kind in ('a', 'as') else [who]
        if [w for w in who if w not in pool] or art not in ART: bad.append((i, who, art)); continue
        (F if kind in 'fe' else D)['src']['tb31-' + art] = [ART[art], '']
        t += f' [[tb31-{art}]]'
        if kind in 'fe': pool[who[0]]['p'].append(t)
        elif kind in ('a', 'as'): D['apart'].append({'k': 'school' if kind == 'as' else 'smith', 'a': who[0], 'b': who[1], 't': t})
        else: D['school' if kind[0] == 's' else 'smith'].setdefault(who[0], {'k': [], 'p': []}).setdefault(kind[-1], []).append(t)
        n += 1
    assert not bad, bad
    for p, X, r in (('data/stories.json', D, raw), ('data/fittings.json', F, fraw)):
        open(p, 'w').write(json.dumps(X, ensure_ascii=False, indent=0) + ('\n' if r.endswith('\n') else ''))
    print(n, 'notes from Tōken Bijutsu No. 31')
main()
