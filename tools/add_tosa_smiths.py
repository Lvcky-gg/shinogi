#!/usr/bin/env python3
"""New smiths of Tosa, Chikuzen, Higo and Hirado, from two public-domain books at the National Diet Library:
Okamoto Nobufuru, Tosa no Kuni Tōkō-den, printed in Tosa Bunko 2-1, 1916 (pid 967139), and
Maeda Toshiyasu, Nihontō Monogatari, 1935 (pid 1235420).
Their stories are in tools/kenwa_notes.tsv. Where the book names no school the smith is filed by teacher or province, and the note says so.
Run before add_kenwa.py, from the repo root: python3 tools/add_tosa_smiths.py  (idempotent)
"""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ROWS = [
 ["hisakuni_tosa", "Kōzuke Daijō Hisakuni", "上野大掾久国", "tosa", "SH", "c. 1708–1741", "", "Smith to the lord of Tosa. Pupil of Ōmi no Kami Hisamichi and adopted son of Kunimasu; also signed 土州住久国."],
 ["kunimasu_tosa", "Kōzuke Daijō Kunimasu", "上野大掾国益", "tosa", "SH", "c. 1660–1708", "", "Yoshimichi pupil who moved to Tosa; signed 土州住国益 and 国益作."],
 ["kunimichi_tosa", "Tosa Kunimichi", "土州国道", "tosa", "SS", "c. 1764–1822", "", "Grandson of Hisakuni and a pupil of Suishinshi Masahide."],
 ["yoshimune_tosa", "Fudō Yoshimune", "不動義宗", "tosa", "ML", "c. 1560–1600", "", "Nōcha-yama in Tosa, under the Chōsokabe. Dated here by his lord, Motochika."],
 ["yoshisada_chikuzen", "Nobukuni Yoshisada", "筑前信国吉貞", "nobukuni", "SH", "c. 1590–1620", "", "Twelfth of the Nobukuni line and founder of the Chikuzen branch."],
 ["hisakuni_matasa", "Nobukuni Matasa", "信国又左久国", "nobukuni", "SS", "c. 1808–1865", "", "Twentieth of the Nobukuni line, in Chikuzen. Also signed 正義, 定国, 行国 and 又左."],
 ["munehiro_dotanuki", "Dōtanuki Munehiro", "同田貫宗広", "dotanuki", "SS", "c. 1816–1840", "", "Koyama Jutarō, also called Enju Tarō. Eleventh from Kōzuke no Suke Masakuni."],
 ["masanao_higo", "Matsumura Masanao", "松村昌直", "suishinshi", "SS", "c. 1772–1800", "", "Samurai of Kumamoto and pupil of Suishinshi Masahide."],
 ["arimune_higo", "Numata Arimune", "沼田有宗", "suishinshi", "SS", "c. 1804–1844", "", "Samurai of Kumamoto; studied with both Oku Motohira and Suishinshi Masahide."],
 ["shinryo_doi", "Doi Shinryō", "土肥真了", "osaka", "SH", "c. 1673–1688", "", "Hirado smith, pupil of Inoue Shinkai. First signed Masashige; the name ran four generations."],
]
EDGES = [["hisamichi", "hisakuni_tosa", "s"], ["kunimasu_tosa", "hisakuni_tosa", "f"], ["yoshimichi_osaka", "kunimasu_tosa", "s"],
 ["hisakuni_tosa", "kunimichi_tosa", "t"], ["masahide", "kunimichi_tosa", "s"], ["yoshisada_chikuzen", "nobukuni_shigekane", "t"],
 ["nobukuni_shigekane", "hisakuni_matasa", "t"], ["masahide", "hisakuni_matasa", "s"], ["masakuni_dotanuki", "munehiro_dotanuki", "t"],
 ["arimune_higo", "munehiro_dotanuki", "s"], ["masahide", "masanao_higo", "s"], ["masahide", "arimune_higo", "s"],
 ["motohira", "arimune_higo", "s"], ["shinkai", "shinryo_doi", "s"]]
def main():
    sm = json.load(open('data/smiths.json')); lin = json.load(open('data/lineage.json'))
    sc = {s['id'] for s in json.load(open('data/schools.json'))}; at = {r[0]: i for i, r in enumerate(sm)}
    for r in ROWS:
        assert len(r) == 8 and r[3] in sc, r
        if r[0] in at: sm[at[r[0]]] = r
        else: at[r[0]] = len(sm); sm.append(r)
    have = {tuple(e[:2]) for e in lin['edges']}
    for e in EDGES:
        assert e[0] in at and e[1] in at, e
        if tuple(e[:2]) not in have: lin['edges'].append(e)
    C = dict(ensure_ascii=False, separators=(',', ':'))
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in sm) + '\n]\n')
    open('data/lineage.json', 'w').write(json.dumps(lin, **C))
    print(len(sm), 'smiths,', len(lin['edges']), 'edges')
main()
