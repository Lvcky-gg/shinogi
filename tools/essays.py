#!/usr/bin/env python3
"""Essays: the readable story at the top of a long card. One file per smith, tools/essays/<smith id>.txt.

    python3 tools/essays.py                    # put the essays into data/stories.json, then split
    python3 tools/essays.py --reviewed <id>    # the card's notes changed and the essay was re-read and still holds

An essay only retells notes already on the same card, which stay below it. Lines starting "# " are headings.
check_data.py runs problems() on each essay, and every stretch of text up to a citation must pass:
  - it ends in a citation, and the cited source is used in that smith's own notes (never another smith's)
  - its numbers, Japanese text and names all occur in the notes that cite those sources
These catch slips, not meaning: read each sentence against its note as well.
"es" is a fingerprint of the notes the essay was written from. When notes change, check_data.py warns until it is reviewed.
"""
import hashlib, json, os, re, subprocess, sys, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CITE = re.compile(r'\[\[([^\]]+)\]\]')
CJK = re.compile(r'[\u3400-\u9fff々]+')
UNITS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()
WORDS = {w: i for i, w in enumerate(UNITS)} | {w: 20 + 10 * i for i, w in enumerate(TENS)} | {'hundred': 100, 'thousand': 1000}
# capitalised words that are not claims: how an essay may refer to things any note takes for granted
PLAIN = {'japan', 'japanese', 'i'}
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('’', "'")
keys = lambda s: [k.strip() for k in s.split(',')]
stamp = lambda e: hashlib.sha1('\n'.join(e.get('p', []) + e.get('k', [])).encode()).hexdigest()[:10]


def numbers(t):
    """every number, in digits or words; "one" and "two" are too common in plain speech to mean anything"""
    t = fold(t)
    out = {n.replace(',', '') for n in re.findall(r'\d+(?:,\d{3})+|\d+(?:\.\d+)?', t)}
    for a, b in re.findall(r'\b(' + '|'.join(WORDS) + r')(?:-(' + '|'.join(UNITS[1:10]) + r'))?\b', t):
        n = WORDS[a] + (WORDS[b] if b else 0)
        if n > 2: out.add(str(n))
    return out


def names(t, known=()):
    """capitalised words; one that opens a sentence counts only if it is a known name"""
    out = set()
    for m in re.finditer(r"[^\W\d_][\w'’-]*", t):
        w = m.group()
        if not w[0].isupper() or CJK.search(w): continue
        before = t[:m.start()].rstrip(' “(')
        w = re.sub(r"'s?$", '', fold(w))
        if (not before or before[-1] in '.?!:') and w not in known: continue
        out.add(w)
    return out - PLAIN


def known_names(D):
    """every word the notes capitalise in mid-sentence and never write small"""
    text = [CITE.sub(' ', t) for g in ('smith', 'school') for e in D[g].values() for k in 'pk' for t in e.get(k, [])]
    small = {fold(w) for t in text for w in re.findall(r"[^\W\d_][\w'’-]*", t) if w[0].islower()}
    return set().union(*map(names, text)) - small


def problems(e, name='', known=(), titles={}):
    notes, out = e.get('p', []) + e.get('k', []), []
    by = {}
    for n in notes:
        for g in CITE.findall(n):
            for k in keys(g): by.setdefault(k, []).append(CITE.sub(' ', n))
    for para in e['e']:
        if para.startswith('# '): continue
        parts = CITE.split(para)
        if parts[-1].strip(): out.append(f'text after the last citation: {parts[-1].strip()[:60]}')
        for text, ks in zip(parts[::2], parts[1::2]):
            ks = keys(ks); bad = [k for k in ks if k not in by]
            if bad: out.append(f'cites {", ".join(bad)}, which is not in this card\'s notes'); continue
            src = ' '.join(n for k in ks for n in by[k]); fs = fold(' '.join([src, name] + [titles.get(k, [''])[0] for k in ks]))
            at = f' ({",".join(ks)[:30]}: {text.strip()[:50]}…)'
            for n in sorted(numbers(text) - numbers(src)): out.append(f'number {n} is not in the cited note{at}')
            for j in CJK.findall(text):
                if j not in src: out.append(f'{j} is not in the cited note{at}')
            have = set(re.findall(r'\w+', fs))
            for w in sorted(names(text, known)):
                if not set(re.findall(r'\w+', w)) <= have: out.append(f'name "{w}" is not in the cited note{at}')
    return out


def main():
    path = os.path.join(ROOT, 'data', 'stories.json'); raw = open(path, encoding='utf-8').read(); D = json.loads(raw)
    smiths = {s[0]: s[1] for s in json.load(open(os.path.join(ROOT, 'data', 'smiths.json'), encoding='utf-8'))}
    reviewed = set(sys.argv[2:]) if sys.argv[1:2] == ['--reviewed'] else set(); folder = os.path.join(ROOT, 'tools', 'essays'); bad = 0; known = known_names(D)
    have = {f[:-4] for f in os.listdir(folder) if f.endswith('.txt')}
    for i in sorted(reviewed - have): print(f'{i}: no essay'); bad += 1
    for i in sorted(have):
        if i not in D['smith']: print(f'{i}: no such smith in stories.json'); bad += 1; continue
        e = D['smith'][i]; text = [p.strip() for p in open(os.path.join(folder, i + '.txt'), encoding='utf-8').read().split('\n\n') if p.strip()]
        # the same essay keeps its old fingerprint, so changed notes go on warning until someone looks
        if e.get('e') != text or i in reviewed: e['e'], e['es'] = text, stamp(e)
        for p in problems(e, smiths.get(i, ''), known, D['src']): print(f'{i}: {p}'); bad += 1
        print(f'{i}: {sum(len(CITE.sub("", p).split()) for p in text)} words')
    for i, e in D['smith'].items():
        if i not in have and 'e' in e: del e['e']; e.pop('es', None)
    if bad: print(f'{bad} problems, nothing written'); return 1
    open(path, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    return subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'split_stories.py')]).returncode


if __name__ == '__main__': sys.exit(main())
