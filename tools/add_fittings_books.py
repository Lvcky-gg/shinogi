#!/usr/bin/env python3
"""Fittings notes read from books in the National Diet Library's text layer. Facts only, reworded; each note names whoever is speaking.
Notes live in tools/fittings_book_notes.tsv (fittings school | book:frame[,frame…] | text). Every run removes what this script added before and adds it again.
Run from repo root: python3 tools/add_fittings_books.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BOOK = {
    'ogs': ('1871584', 'Ogura Sōemon, Nihon Tsubakō-roku (日本鐔工録), 1925'),
    'hgo': ('854234', 'Nagaya Shigena, Higo Kinkō-roku (肥後金工録), 1902'),
    'kuw': ('1844105', 'Kuwabara Yōjirō, Nihon Sōken Kinkō-shi (日本装剣金工史), 1941'),
    'aks': ('927286', 'Ogura Sōemon, Akasaka Tsuba Kōroku (赤坂鐔工録), 1921'),
    'cho': ('1190537', 'Ogura Sōemon, Chōshū Tsuba (長州鐔), 1927'),
    'kkd': ('1882240', 'Kuwabara Yōjirō, Sōken Kinkō-dan (装剣金工談), 1904, enlarged edition 1930'),
    'ngk': ('1069175', 'Nagaoka Tsuneki, Sensō to Tsuba (戦争と鐔), 1942'),
}
KEY = '(?:%s)-\\d+' % '|'.join(BOOK)
MINE = re.compile(r'\[\[%s(?:,%s)*\]\]$' % (KEY, KEY))
def main():
    raw = open('data/fittings.json').read(); F = json.loads(raw); fs = {x['id']: x for x in F['schools']}
    for x in fs.values(): x['p'] = [t for t in x['p'] if not MINE.search(t)]
    for k in [k for k in F['src'] if re.fullmatch(KEY, k)]: del F['src'][k]
    n = 0
    for l in open('tools/fittings_book_notes.tsv'):
        if l.startswith('#') or not l.strip(): continue
        who, ref, t = [x.strip() for x in l.split('|', 2)]
        book, frames = ref.split(':'); pid, title = BOOK[book]; keys = []
        for fr in frames.split(','):
            keys.append(f'{book}-{fr}')
            F['src'][keys[-1]] = [f'{title}, National Diet Library, frame {fr}', f'https://dl.ndl.go.jp/pid/{pid}/1/{fr}']
        fs[who]['p'].append(f'{t} [[{",".join(keys)}]]'); n += 1
    open('data/fittings.json', 'w').write(json.dumps(F, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(n, 'fittings notes from', len(BOOK), 'books')
main()
