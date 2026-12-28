"""Batch 3: every smith indexed as Yoshimitsu (吉光) in the Nihonto Club swordsmith index
(Hawley-based, https://nihontoclub.com/smiths/YOS412 … YOS475), scanned 2026-12-08.
Awataguchi Yoshimitsu (YOS463) was already in the database. Osafune 賀光 and Ōno 義光 come from
other sources and are kept. Schools follow the index; where it gives none, the note says so.
Run from repo root: python3 tools/add_yoshimitsu.py  (idempotent).
"""
import json

H = lambda n: f" Hawley YOS{n}."

A = [
 ["yoshimitsu_ichimonji","Ichimonji Yoshimitsu","一文字吉光","fukuoka","KL","c. 1311–1319","","Late Fukuoka Ichimonji smith, son of Sukehide. Fujishiro jōjō-saku; Tōkō Taikan ¥8M."+H(412)],
 ["yoshimitsu_sagami","Sagami Yoshimitsu","相州吉光","fukuoka","KE","c. 1201–1204","","Hawley lists him in Sagami as a pupil of a Yoshifusa, with no school given; filed with Ichimonji for that link."+H(439)],
 ["yoshimitsu_kozori1","Kozori Yoshimitsu (1st)","小反吉光 (初代)","kozori","NB","c. 1375–1389","","Dated work of 1376, signed 備州長船吉光, and of 1389, signed 備前國住人吉光; the index equates him with Yoshikiyo (吉清). Tōkō Taikan ¥4M."+H(413)],
 ["yoshimitsu_kozori2","Kozori Yoshimitsu (2nd)","小反吉光 (二代)","kozori","MO","c. 1429–1441","","A tang dated 1430 is recorded. Signed 備州長船吉光."+H(414)],
 ["yoshimitsu_kozori3","Kozori Yoshimitsu (3rd)","小反吉光 (三代)","kozori","ML","c. 1469–1487","","A date of 1482 is recorded. Signed 備州長船吉光."+H(415)],
 ["yoshimitsu_osafune4","Osafune Yoshimitsu (4th)","長船吉光 (四代)","suebizen","ML","c. 1520–1521","","A tang dated 1520 is recorded. Sue-Bizen continuation of the Kozori Yoshimitsu line; signed 備州長船吉光."+H(416)],
 ["yoshimitsu_osafune5","Osafune Yoshimitsu (5th)","長船吉光 (五代)","suebizen","ML","c. 1532–1555","","Dated work of 1534 is recorded. Signed 備州長船吉光."+H(417)],
 ["yoshimitsu_heianjo","Heianjō Yoshimitsu","平安城吉光","nobukuni","MO","c. 1455–1457","","Kyōto Nobukuni line; signed 信國吉光作 and 平安城吉光. Marked wazamono in the index; Tōkō Taikan ¥4M."+H(466)],
 ["yoshimitsu_buzen","Buzen Nobukuni Yoshimitsu","豊前信国吉光","nobukuni","ML","c. 1521–1528","","Kyūshū branch of the Nobukuni school in Buzen; signed 信國吉光作. Fujishiro chū-saku."+H(418)],
 ["yoshimitsu_yamato1","Yamato Yoshimitsu (1st)","大和吉光 (初代)","senjuin","KL","c. 1299–1302","","Senjuin school. Tōkō Taikan ¥8M."+H(471)],
 ["yoshimitsu_yamato2","Yamato Yoshimitsu (2nd)","大和吉光 (二代)","senjuin","KL","c. 1324–1326","","Senjuin school; signed 大和國住吉光. Tōkō Taikan ¥7M."+H(473)],
 ["yoshimitsu_yamato_ryakuo","Yamato Yoshimitsu (Ryakuō)","大和吉光 (暦応)","senjuin","NB","c. 1338–1342","","Signed 大和國住吉光; the index gives no school, filed with Senjuin as the Yamato Yoshimitsu line."+H(472)],
 ["yoshimitsu_yamato3","Yamato Yoshimitsu (3rd)","大和吉光 (三代)","senjuin","MO","c. 1394–1428","","Senjuin school."+H(474)],
 ["yoshimitsu_yamato4","Yamato Yoshimitsu (4th)","大和吉光 (四代)","senjuin","ML","c. 1469–1487","","Senjuin school."+H(475)],
 ["yoshimitsu_tosa1","Tosa Yoshimitsu (1st)","土佐吉光 (初代)","senjuin","KL","c. 1299–1302","","Senjuin-trained, a pupil of Masamitsu; founder of the Tosa Yoshimitsu line. Tōkō Taikan ¥8M."+H(446)],
 ["yoshimitsu_tosa2","Tosa Yoshimitsu (2nd)","土佐吉光 (二代)","tegai","NB","c. 1338–1342","","Signed 土佐國蒲原住藤原五郎左衛門尉吉光 and 土佐吉光; Tegai school per the index."+H(447)],
 ["yoshimitsu_tosa3","Tosa Yoshimitsu (3rd)","土佐吉光 (三代)","tegai","NB","c. 1345–1362","","Tosa Yoshimitsu line; school assumed from the 2nd generation."+H(448)],
 ["yoshimitsu_tosa4","Tosa Yoshimitsu (4th)","土佐吉光 (四代)","tegai","MO","c. 1394–1428","","Tosa Yoshimitsu line; school assumed from the 2nd generation."+H(449)],
 ["yoshimitsu_tosa5","Tosa Yoshimitsu (5th)","土佐吉光 (五代)","tegai","MO","c. 1444–1457","","Signed 土州吉光; school assumed from the 2nd generation."+H(450)],
 ["yoshimitsu_tosa6","Tosa Yoshimitsu (6th)","土佐吉光 (六代)","tegai","ML","c. 1528–1532","","Tosa Yoshimitsu line; school assumed from the 2nd generation. Tōkō Taikan ¥6M."+H(451)],
 ["yoshimitsu_echizen","Echizen Yoshimitsu","越前吉光","shimosaka","SH","c. 1624–1644","","Signed 越前國住吉光. Marked wazamono in the index; Tōkō Taikan ¥3M."+H(422)],
 ["yoshimitsu_hizen","Hizen Yoshimitsu","肥前吉光","hizen","SH","c. 1624–1644","","Signed 肥前國吉光."+H(424)],
 ["yoshimitsu_settsu","Settsu Yoshimitsu","摂州吉光","mishina","SH","c. 1661–1673","","Pupil of Yoshimichi; signed 攝州住藤原吉光, and also worked as Yoshisada (吉貞). Tōkō Taikan ¥1.5M."+H(444)],
 ["yoshimitsu_fukuda","Fukuda Yoshimitsu","肥前国吉光 (福田光雄)","gendai","GD","1935–1970","","Fukuda Mitsuo (b. 1912) of Saga; studied under Koyama Nobumitsu from 1932 and worked as a navy-commissioned smith. Sesko, Index of Japanese Swordsmiths p. 840."+H(438)],
 ["yoshimitsu_mikawa","Mikawa Yakuōji Yoshimitsu","三河薬王寺吉光","ishido","ML","c. 1487–1489","","Mikawa, of the Yakuōji smiths; son of Kuniyoshi in the Tōken Zensho (1912). Signed 佐竹住藥王寺吉光. Not in the Hawley-based index; filed with Yakuōji Suketsugu."],
 ["yoshimitsu_sa","Chikuzen Sa Yoshimitsu","筑前左吉光","sa","MO","c. 1394–1428","","Chikuzen, of the later Sa line. The Tōkō Sōran (1925, after one older book) and the Tōken Jiten (1915) put him in Ōei; the Kotō Meizukushi Taizen (1792) lists him among the Sa smiths with no date. Not in the Hawley-based index."],
 ["yoshimitsu_naminohira","Naminohira Yoshimitsu","波平吉光","naminohira","ML","c. 1469–1487","","Satsuma, of Taniyama; signs 波平吉光作 in the Kotō Meizukushi Taizen (1792). The Tōken Jiten (1915) calls him a kotō smith and, after one account, puts him in Bunmei; the date is not sure. Not in the Hawley-based index."],
 ["yoshimitsu_tosa_genroku","Tosa Yoshimitsu (Genroku)","土佐吉光 (元禄)","tegai","SH","c. 1688–1704","","Tosa smith of the Genroku era, called a late branch of Awataguchi in the Dai Nihon Jinmei Jisho (1926) genealogy. Also in the 1825 index to the Kokon Kaji Bikō and the Tōken Jiten (1915). Not in the Hawley-based index; filed with the Tosa Yoshimitsu line."],
 ["yoshimitsu_fujimoto","Tosa Yoshimitsu (Fujimoto Keinojō)","土佐吉光 (藤本慶之丞)","tosa","SS","c. 1844–1854","","Fujimoto Keinojō of Tosa, pupil of Sa Yukihide; first signed 敬吉, later the two characters 吉光 and 土佐國住吉光作. Counted as the 10th of the shintō Tosa Yoshimitsu line. Not in the Hawley-based index."],
 ["yoshimitsu_aizu","Aizu Tōshirō Yoshimitsu","会津藤四郎吉光","aizu","SS","c. 1772–1781","","Aizu, Mutsu; signs 奥州會津藤四郎吉光, of the An'ei era. The Tōkō Sōran (1925) adds a 2nd generation in Kyōwa and a 3rd in Tenpō. Not in the Hawley-based index."],
 ["yoshimitsu_sanuki","Sanuki Yoshimitsu","讃岐吉光","suebizen","ML","c. 1558–1570","","Came from Bizen to Sanuki in the Eiroku era and settled in Kagawa district, where the village of Yoshimitsu (吉光) is said to be named after him. Known from local histories; no signed blade is recorded here. Not in the Hawley-based index; filed with Sue-Bizen for his origin, so the province and kantei points shown are that school's, not his."],
 ["yoshimitsu_kataro","Sanuki Yoshimitsu (Katarō)","讃岐吉光 (嘉太郎)","osaka","SS","c. 1781–1789","","Katarō (嘉太郎) of Utazu in Sanuki, who late in life moved to Yoshimitsu village and signed 吉光. Not in the Hawley-based index; filed with Osaka because his teacher's house, the Natsume Kaga-no-kami, came from there. The province and kantei points shown are that school's, not his: he worked in Sanuki."],
 ["yoshimitsu_edo","Edo Yoshimitsu (Kobayashi Genzō)","江戸吉光 (小林源蔵)","suishinshi","SS","c. 1830–1848","","Kobayashi Genzō (小林源藏) of Hitachi, art name Ichiryūsai (一流齋), who lived in Edo. The date is an estimate: the books give none for him, but put his son Yoshitsugu (吉次) in the Kōka era (1844–48). Not in the Hawley-based index; no book names his school, so he is filed with Suishinshi only for place and period, and the kantei points shown are that school's, not his."],
 ["yoshimitsu_tanaka","Tanaka Yoshimitsu","田中吉光","gendai","GD","1969–1989","","Nagano smith; signed 於坂城伊那谷吉光作 and 田中吉光."+H(437)],
]

EDGES = [
 ["yoshimitsu_kozori1","yoshimitsu_kozori2","f"],["yoshimitsu_kozori2","yoshimitsu_kozori3","f"],
 ["yoshimitsu_kozori3","yoshimitsu_osafune4","f"],["yoshimitsu_osafune4","yoshimitsu_osafune5","f"],
 ["yoshimitsu_yamato1","yoshimitsu_yamato2","f"],["yoshimitsu_yamato2","yoshimitsu_yamato3","t"],["yoshimitsu_yamato3","yoshimitsu_yamato4","f"],
 ["yoshimitsu_tosa1","yoshimitsu_tosa2","f"],["yoshimitsu_tosa2","yoshimitsu_tosa3","f"],["yoshimitsu_tosa3","yoshimitsu_tosa4","f"],
 ["yoshimitsu_tosa4","yoshimitsu_tosa5","f"],["yoshimitsu_tosa5","yoshimitsu_tosa6","f"],
 ["yoshimichi_osaka","yoshimitsu_settsu","s"],
 ["yukihide","yoshimitsu_fujimoto","s"],
]

def main():
    sm = json.load(open('data/smiths.json'))
    sc = {s['id'] for s in json.load(open('data/schools.json'))}
    lin = json.load(open('data/lineage.json'))
    ids = {r[0] for r in sm}
    added = 0
    for r in A:
        assert len(r) == 8 and r[3] in sc, r
        if r[0] not in ids:
            sm.append(r); ids.add(r[0]); added += 1
    have = {tuple(e[:2]) for e in lin['edges']}
    ne = 0
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if tuple(e[:2]) not in have:
            lin['edges'].append(e); ne += 1
    C = dict(ensure_ascii=False, separators=(',', ':'))
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in sm) + '\n]\n')
    open('data/lineage.json', 'w').write(json.dumps(lin, **C))
    print(f'smiths +{added} = {len(sm)}; edges +{ne} = {len(lin["edges"])}')

if __name__ == '__main__':
    main()
