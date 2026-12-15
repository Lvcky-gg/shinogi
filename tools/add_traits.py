"""Give smiths traits of their own, from tools/smith_traits.tsv, so the identifier can tell them from their school.

Every row names the source keys the traits rest on; each key has to be cited in that smith's kantei notes.
A trait that is not stronger than the school's is skipped: it would add nothing or push the smith down.
Weight 0 says the source denies a trait the rest of the school has.
Run after add_kenwa.py. Idempotent."""
import json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = lambda n: json.load(open(os.path.join(R, 'data', n), encoding='utf-8'))
raw = open(os.path.join(R, 'data', 'smiths.json'), encoding='utf-8').read()
S, D = json.loads(raw), J('stories.json')
F = {i[0] for g in J('features.json') for i in g['items']}
SCH = {s['id']: s for s in J('schools.json')}
pf = lambda f: {k: int(v) for k, v in (x.split(':') for x in f.split())}
BY = {s[0]: s for s in S}
bad, n, same = [], 0, []
for line in open(os.path.join(R, 'tools', 'smith_traits.tsv'), encoding='utf-8'):
    if not line.strip() or line[0] == '#':
        continue
    sid, tr, keys = line.rstrip('\n').split('|')
    s = BY.get(sid)
    if not s:
        bad.append(f'no smith {sid}'); continue
    cited = set(re.split(r'[,\]\[]+', ' '.join(re.findall(r'\[\[(.*?)\]\]', ' '.join(D['smith'].get(sid, {}).get('k', [])))).replace(' ', ',')))
    bad += [f'{sid}: {k} is not cited on the card' for k in keys.split() if k not in cited]
    t = pf(tr)
    bad += [f'{sid}: unknown trait {c}' for c in t if c not in F]
    sch = pf(SCH[s[3]]['f'])
    own = {c: w for c, w in pf(s[6]).items() if w == 0 or w >= sch.get(c, 0)}  # a weaker copy of a school trait only hurts
    own.update({c: w for c, w in t.items() if w > sch.get(c, 0) or (w == 0 and c in sch)})
    if not own:
        same.append(sid)
    s[6] = ' '.join(f'{c}:{w}' for c, w in own.items()); n += 1
if bad:
    sys.exit('\n'.join(bad))
out = '[\n' + ',\n'.join(json.dumps(s, ensure_ascii=False, separators=(',', ':')) for s in S) + '\n]\n'
open(os.path.join(R, 'data', 'smiths.json'), 'w', encoding='utf-8').write(out)
print(n, 'smiths given traits;', len(same), 'no different from the school:', *same)
print(sum(not s[6] for s in S), 'smiths still have none of their own')
