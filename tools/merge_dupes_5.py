"""Batch 6: merge smiths that were entered twice under different ids.
The surviving row keeps the fuller note and the union of overrides; lineage edges are re-pointed.
Old ids go into data/aliases.json so saved market entries and links that use them still resolve.
Run from repo root: python3 tools/merge_dupes_5.py  (idempotent).
"""
import json

# old id -> surviving id, plus the surviving row's corrected name/kanji where needed
MERGE = {
    "sukezane_osaka": "sukenao", "sukenao_tsuda": "sukenao",   # Ōmi no Kami Sukenao, three times
    "masatsune_mino": "masatsune_sagami2",                     # Owari Masatsune 2nd, twice
    "kunimasa_osaka": "yoshimichi_osaka2",                     # Yamato no Kami Yoshimichi = Osaka 2nd
    "yasushige": "yasushige_shitahara1",                       # Shitahara Yasushige 1st, twice
}
RENAME = {
    "sukenao": ("Ōmi no Kami Sukenao", "近江守助直",
                "Tsuda Sukehiro's best student and brother-in-law; tōran-midare close to his teacher's. Yoki-wazamono in the Kaihō Kenshaku."),
    "yoshimichi_osaka2": ("Yamato no Kami Yoshimichi (Osaka 2nd)", "大和守吉道", None),
    "yasushige_shitahara1": ("Shitahara Yasushige (1st)", "下原康重 (初代)", None),
}

def merge_ov(a, b):
    d = {}
    for s in (b, a):  # a (survivor) wins on conflicts
        for t in (s or '').split():
            c, w = t.split(':'); d[c] = w
    return ' '.join(f'{c}:{w}' for c, w in d.items())

def main():
    C = dict(ensure_ascii=False, separators=(',', ':'))
    S = json.load(open('data/smiths.json')); by = {r[0]: r for r in S}
    L = json.load(open('data/lineage.json'))
    try: A = json.load(open('data/aliases.json'))
    except FileNotFoundError: A = {}
    for old, new in MERGE.items():
        A[old] = new
        if old in by:
            by[new][6] = merge_ov(by[new][6], by[old][6])
    for k, (n, jp, note) in RENAME.items():
        by[k][1], by[k][2] = n, jp
        if note: by[k][7] = note
    S = [r for r in S if r[0] not in MERGE]
    seen, edges = set(), []
    for a, b, k in L['edges']:
        a, b = MERGE.get(a, a), MERGE.get(b, b)
        if a == b or frozenset((a, b)) in seen: continue
        seen.add(frozenset((a, b))); edges.append([a, b, k])
    L['edges'] = edges
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in S) + '\n]\n')
    open('data/lineage.json', 'w').write(json.dumps(L, **C))
    open('data/aliases.json', 'w').write(json.dumps(A, ensure_ascii=False, indent=0) + '\n')
    print(len(S), 'smiths,', len(edges), 'edges,', len(A), 'aliases')

main()
