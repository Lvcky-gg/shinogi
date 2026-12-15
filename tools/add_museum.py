#!/usr/bin/env python3
"""Captions and exhibition lists of the Japanese Sword Museum (NBTHK), national database records, and six smiths they led to.

Read 15 Dec 2026. The museum's English captions for the Edo Sansaku exhibition (Masahide, Naotane, Kiyomaro, 2025) and
the articles by Cole and Sesko are copyrighted: facts only, reworded and cited. Kanji come from the museum lists.
Run from repo root: python3 tools/add_museum.py  (idempotent).
"""
import json, re
C = 'https://www.touken.or.jp/Portals/0/pdf/english/Caption/%E6%B1%9F%E6%88%B8%E4%B8%89%E4%BD%9C%E5%B1%95/'
SRC = {
'jsm-masahide': ['The Japanese Sword Museum, Edo Sansaku exhibition (2025): captions for Suishinshi Masahide', C + '%E6%AD%A3%E7%A7%80_%E9%80%9A%E6%9C%9F.pdf'],
'jsm-naotane': ['The Japanese Sword Museum, Edo Sansaku exhibition (2025): captions for Taikei Naotane', C + '%E7%9B%B4%E8%83%A4_%E5%89%8D%E6%9C%9F.pdf'],
'jsm-kiyomaro': ['The Japanese Sword Museum, Edo Sansaku exhibition (2025): captions for Minamoto Kiyomaro', C + '%E6%B8%85%E9%BA%BF_%E5%89%8D%E6%9C%9F.pdf'],
'bk-165365': ['Agency for Cultural Affairs: tachi signed 備州長船基光 (Important Cultural Property)', 'https://online.bunka.go.jp/heritages/detail/165365'],
'bk-551605': ['Cultural Heritage Online: katana signed 奥州白川臣手柄山正繁, 1801', 'https://online.bunka.go.jp/heritages/detail/551605'],
'sanmei-masashige': ['Sanmei, jūmonji yari signed Tegarayama Kai no Kami Masashige, 1809', 'https://sanmei.com/contents/media/A72280_Y1518_PUP_E.html'],
'aoi-masashige': ['Aoi Art, appraisal quiz: Tegarayama Masashige, 1797', 'https://www.aoijapan.com/?p=73529'],
'ss-hirama': ['Robert Cole, Sho-shin: Harima shintō', 'https://www.sho-shin.com/shinto-hirama.html'],
'ss-motoshig': ['Robert Cole, Sho-shin: Motoshige', 'https://www.sho-shin.com/motoshig.htm'],
'ss-kanemit1': ['Robert Cole, Sho-shin: Kanemitsu school', 'https://www.sho-shin.com/kanemit1.htm'],
'ss-yam12': ['Robert Cole, Sho-shin: Yamato Hōshō', 'https://www.sho-shin.com/yam12.htm'],
'ss-sanyo13': ['Robert Cole, Sho-shin: Bingo Mihara', 'https://www.sho-shin.com/sanyo13.htm'],
'ss-heianjo2': ['Robert Cole, Sho-shin: Heianjō', 'https://www.sho-shin.com/heianjo2.html'],
'ms-heianjo34': ['Markus Sesko, Kantei 4 – Yamashiro #34: Heianjō and Go-Sanjō schools 1', 'https://markussesko.com/2018/02/05/kantei-4-yamashiro-34-heianjo-and-go-sanjo-schools-1/'],
}
LIST = 'https://www.touken.or.jp/Portals/0/pdf/museum/%E9%87%8D%E8%A6%81%E7%BE%8E%E8%A1%93%E5%93%81%E5%B1%95%E7%9B%AE%E9%8C%B2%28%E6%97%A5%E6%9C%AC%E8%AA%9E%29.pdf'
SRC['jsm-jubi'] = ['The Japanese Sword Museum, exhibition of Jūyō Bijutsuhin (2026): list of works', LIST]
SRC['jsm-kobi'] = ['The Japanese Sword Museum, “Beauty of expression in the Japanese sword” (2025): list of works', 'https://www.touken.or.jp/Portals/0/pdf/mokuroku/%E3%80%90%E7%9B%AE%E9%8C%B2%E3%80%91%E6%97%A5%E6%9C%AC%E5%88%80-%E7%BE%8E%E3%81%AE%E8%A1%A8%E7%8F%BE%E3%81%A8%E8%96%A9%E6%91%A9%E9%87%91%E5%B7%A5%E3%81%AE%E7%B2%BE%E9%AB%84.pdf']
ROWS = [
["motomitsu", "Osafune Motomitsu", "長船基光", "soden", "NB", "c. 1342–1375", "h_katachi:2 u_midare:2 e_tight:2 a_yo:2 n_kattesagari:2", "Saemon no Jō; of Kanemitsu's circle. Long-tempered even gunome inside a gentle notare."],
["shigezane", "Osafune Shigezane", "長船重真", "soden", "KL NB", "c. 1326–1356", "h_katachi:2 u_midare:2 a_sakaashi:2 h_kochoji:1 j_hadatatsu:1 a_yo:1", "Jirōbei; Motoshige's younger brother. Slanting ashi."],
["sadaoki_hosho", "Hōshō Sadaoki", "保昌貞興", "hosho", "KL NB", "c. 1320–1362", "t_tanto:2 h_kuichigai:2 b_hakikake:2", "Hōshō smith known for tantō in masame."],
["yoshinori_sanjo", "Sanjō Yoshinori", "三条吉則", "nobukuni", "NB MO ML", "c. 1334–1489", "h_komidare:2 b_hakikake:2 h_yahazu:1 h_hitatsura:1 n_funagata:2", "Later Sanjō (Go-Sanjō) line of Kyōto, several generations."],
["sukekuni_kokubunji", "Kokubunji Sukekuni", "国分寺助国", "mihara", "KL NB", "c. 1306–1334", "u_shirake:2 a_sunagashi:1 h_komidare:1 h_choji:1 b_kaerifukai:2 t_tachi:2", "Bingo smith of the Kokubunji; said to be the father of Mihara Masaie."],
["masashige_tegarayama", "Tegarayama Masashige", "手柄山正繁", "suishinshi", "SS", "c. 1788–1830", "h_toranba:3 j_jinie:2 a_sunagashi:2 e_wide:2 a_ara:1 n_iriyama:1", "Kai no Kami; Harima smith in the service of Matsudaira Sadanobu of Shirakawa."],
]
EDGES = [["kanemitsu", "motomitsu", "t"], ["motomitsu", "hidemitsu_kozori", "t"], ["motoshige", "shigezane", "t"], ["sadakiyo_hosho", "sadaoki_hosho", "t"],
         ["yoshinori_sanjo", "nagayoshi_kyo", "t"], ["sukekuni_kokubunji", "masaie", "t"], ["masahide", "masashige_tegarayama", "t"], ["sukehiro", "masashige_tegarayama", "i"]]
SMITH = {
'motomitsu': {
 'p': ["Cole: Motomitsu, Saemon no Jō, was Kanemitsu's son and pupil and worked from the 1340s to about 1375. A second follows in Ōei and another around 1492. The Agency for Cultural Affairs says only that the first is held to belong to Kanemitsu's school, and notes that few signed tachi by him survive. [[ss-kanemit1,bk-165365]]",
       "Hidemitsu, the best known Kozori smith, is said in one account to be his pupil and by Cole to be his son. [[bk-455173,ss-kozori7]]"],
 'k': ["The official record of his Important Cultural Property tachi: 74.8 cm, wide, thin and shallow in curve with a large point; tight ko-itame, a little flowing near the front monouchi, with midare-utsuri; gunome, mixed with chōji on the back, full of ashi and yō; a rather tight nioiguchi; kurijiri and katte-sagari file marks. [[bk-165365]]",
       "Cole: standing mokume with chikei and ji-nie; kataochi-gunome whose ko-nie and nioi look angular or squarish inside a gently rolling notare; a midare bōshi with a small ko-maru. [[ss-kanemit1]]"]},
'shigezane': {
 'p': ["Cole: Shigezane, Jirōbei, was the son of Saemon no Jō Morishige and the younger brother of Motoshige, with Kagemitsu as teacher. His dates run from 1326 to 1356. Because the career is long and the style changes after 1350, some modern books divide the name between two smiths. [[ss-motoshig]]"],
 'k': ["Cole: earlier work looks like Motoshige's: narrow, thick, graceful tachi; standing itame with midare-utsuri; kataochi-gunome, or ko-midare with gunome-chōji and ashi. [[ss-motoshig]]",
       "Cole: in the later work look for chōji-ashi and yō and, above all, slanting ashi (saka-ashi). [[ss-motoshig]]"]},
'sadaoki_hosho': {
 'p': ["Cole makes Sadaoki a son of Sadakiyo and pupil of Sadayoshi, around 1362, and adds that he may be Sadamune's son. The Japanese Sword Museum, which holds a signed tantō of 25.7 cm, dates him to the end of the Kamakura period. [[ss-yam12,jsm-kobi]]"],
 'k': ["Cole: tantō of normal width in an even but rough masame with coarse ji-nie; suguha or ko-midare in strong ko-nie with kuichigai-ba and hotsure; a nie-swept hakikake bōshi. [[ss-yam12]]"]},
'yoshinori_sanjo': {
 'p': ["Sesko: the Yoshinori line is called Go-Sanjō, later Sanjō, to keep it apart from Munechika's school, with which it probably had no connection. It worked closely with the Heianjō smiths in the middle of the Muromachi period, but how the two began is not known. [[ms-heianjo34]]",
       "Sesko compares four early signatures and finds it reasonable to see four successive generations in them: the Important Cultural Property tachi of the Sakakiyama shrine in Gifu (end of Kamakura to early Nanbokuchō), a tantō signed 三条吉則作, a katana of no later than early Muromachi, and a sunnobi tantō dated 1419. [[ms-heianjo34]]",
       "Cole: a sixth Yoshinori, around 1469–1489, left Kyōto after the Ōnin War and worked in Izumi and Echizen. Heianjō Nagayoshi is given as a son of this line. [[ss-heianjo2]]"],
 'k': ["Sesko on the Sakakiyama tachi: 75.8 cm, deep koshizori, marked taper and ko-kissaki; a somewhat standing itame with mokume and nagare; dense classical ko-midare with ko-chōji, widening toward the yokote into a broad, nie-laden bōshi that looks almost ichimai. [[ms-heianjo34]]",
       "Sesko: on three of the early blades the hamon grows wider and busier along the monouchi. The tantō dated 1419, with nie-utsuri, compact suguha, suken and gomabashi, has points in common with the Nobukuni school of the time. [[ms-heianjo34]]",
       "Cole on the Bunmei-era Yoshinori: mostly wakizashi; standing mokume with masame; ko-chōji, ko-midare and gunome, some yahazu and hitatsura; carvings of hi, ken, kurikara and bonji; long signatures on a funagata tang. [[ss-heianjo2]]"]},
'sukekuni_kokubunji': {
 'p': ["Cole: Sukekuni worked for the village attached to Bingo's Kokubunji, one of the provincial temples founded by Emperor Shōmu, from about 1306 to 1334. He is called the son of the Bizen smith Sukemura and the father of Mihara Masaie; the second Sukekuni is in turn called Masaie's son. Long signatures give the village of Tōjō. [[ss-sanyo13]]",
       "A signed tachi of 72.7 cm is a Jūyō Bijutsuhin. The museum dates it between the end of Kamakura and the Nanbokuchō period. [[jsm-jubi]]"],
 'k': ["Cole: tachi of late Kamakura shape; flowing, whitish itame with ji-nie; ko-nie suguha with ko-midare, chōji and sunagashi; a large, round, straight bōshi with a ko-maru and long return. [[ss-sanyo13]]"]},
'masashige_tegarayama': {
 'p': ["Masashige was born in 1760 at Tegarayama in Harima, second son of the second Tegarayama Ujishige; his everyday name was Miki Asahichi. He became head of the family after his elder brother's accidental death, entered the service of Matsudaira Sadanobu, lord of Shirakawa, in 1788, became Kai no Kami in 1803 and died in 1830 at 71. [[sanmei-masashige]]",
       "Aoi Art: he moved from Harima to Ōsaka and then to Kanda in Edo, and studied tōran-ba with Masahide. When Masahide turned to the kotō revival, Masashige stayed with Sukehiro's tōran-ba and big gunome-midare. [[aoi-masashige]]",
       "A katana and a spear, both of the second month of 1801, are signed as a retainer of Shirakawa in Ōshū (奥州白川臣手柄山正繁). [[bk-551605]]"],
 'k': ["Cole on two examples: tight ko-itame with strong, coarse ji-nie, or itame with large grain near the base; tōran-ba of gunome-midare in deep nioi with plentiful ara-nie and running sunagashi, or wide suguha in shallow notare; yamagata tang, sometimes with two rows of keshō file marks. [[ss-hirama]]"]},
'masahide': {
 'p': ["The Sword Museum: he began as a farm-tool smith, signed Iehide (宅英) and then Hidekuni (英国), and trained with Shimohara Yoshihide at Hachiōji in 1771. The Akimoto of Yamagata took him on in 1774, when he became Masahide; he settled in Edo around 1783. His oldest known date is 1777, on a blade already made in Musashi. [[jsm-masahide]]",
       "One wakizashi of 1809 was quenched, at its owner's wish, in water from Mount Fuji, as the tang records. [[jsm-masahide]]",
       "On a daishō of 1817 his son Sadahide did the forging and Masahide the hardening. He took the name Amahide (天秀) in 1819, and the tang of 1820 makes him 72, which is not his real age: adding years in pride at old age is called kirō-heki, and Naotane did the same. [[jsm-masahide]]"],
 'k': ["The Sword Museum: up to middle age he worked after Ōsaka shintō, above all Sukehiro's tōran-midare, also Shinkai's suguha and, rarely, Ikkanshi Tadatsuna with carvings to match; a short straight yakidashi and patches of mura-nie are typical. [[jsm-masahide]]",
       "The Sword Museum: after 1804 the revival work is narrow, in small chōji that ripple gently and sometimes slant, unlike Ishidō chōji. The pattern is nicknamed “Masahide chōji”. The steel is the plain, tight ko-itame of shinshintō. [[jsm-masahide]]",
       "The Sword Museum: he began stamping his tangs in 1798. A chū-suguha with a tight nioiguchi is unusual for him, and so is a Yamato-style suguha with kuichigai-ba and uchinoke. [[jsm-masahide]]"]},
'naotane': {
 'p': ["The Sword Museum: his earliest known blade is signed Shōji Naotane and dated 1801, when he was 23. He had come to Masahide around 1798 and was independent by about 1804. [[jsm-naotane]]",
       "The Sword Museum: he made three long journeys, and place stamps and inscriptions mark the stops: Hisai in Ise in 1832, Matsushiro in Shinano in 1836, Kyōto in 1848 for the court noble Takatsukasa Masamichi. An order of fifty naginata in 1834 suggests he ran a workshop. [[jsm-naotane]]",
       "The Sword Museum: after Masahide and his son both died in 1825 he brought up Masahide's grandson Masatsugu, who later became his son-in-law. They signed a blade together in the first month of 1857. Naotane's last work is from the following month; he died on the 27th of the fifth month. [[jsm-naotane]]",
       "“Tsukikage Naotane” takes its name from a poem about moonlight on the tang; the carving is by Yoshitane. [[jsm-naotane]]"],
 'k': ["The Sword Museum: his Bizen work follows Kagemitsu and Kanemitsu with kataochi-gunome. The tops of the hamon seem to melt into the ji and make utsuri, and near the base the nioiguchi turns hazy, a habit of the Suishinshi school. [[jsm-naotane]]",
       "The Sword Museum: early blades are tōran-midare after Sukehiro. Pure Sōshū work is rare; from the 1830s he mixes Bizen and Sōshū, with the whirlpool grain called uzumaki-hada. [[jsm-naotane]]"]},
'kiyomaro': {
 'p': ["The Sword Museum: he and his elder brother, who then signed 完利, made a wakizashi together in 1830, when they were 18 and 27. The name 秀寿 appears only in 1834, and the two tantō that carry it are in quite different styles. [[jsm-kiyomaro]]",
       "The Sword Museum: about half a dozen blades of 1844, made on the way back from Hagi, are called “Komoro-uchi” after the town where he made them. [[jsm-kiyomaro]]"],
 'k': ["The Sword Museum: suguha by him is very rare; there is a tantō of 1847 with a straight utsuri. About five naginata are known, and shinogi-zukuri wakizashi are very scarce. Blades with futasuji-hi tend to be among his best. [[jsm-kiyomaro]]",
       "The Sword Museum: on many blades of 1844 the third stroke of 行 in 正行 is cut upward. Only a few signatures add 製, “made”. [[jsm-kiyomaro]]",
       "The Sword Museum: in some hamon, lines of nie split the pattern so that it looks double. [[jsm-kiyomaro]]"]},
}
SCHOOL = {}
APART = [
('smith', 'sukehiro', 'masashige_tegarayama', "Both make tōran-ba. Sukehiro's is made of fine, even nie under a bright nioiguchi; on Masashige expect coarse ara-nie, rough ji-nie and streams of sunagashi. [[nag-shinto,ss-hirama]]"),
('smith', 'motoshige', 'shigezane', "Brothers with much the same hand. Cole separates them by the ashi: slanting saka-ashi with chōji-ashi and yō are the thing to look for in Shigezane's later work. [[ss-motoshig]]"),
]
def main():
    C = dict(ensure_ascii=False, separators=(',', ':'))
    S = json.load(open('data/smiths.json')); ids = {r[0] for r in S}
    for r in ROWS:
        if r[0] not in ids: S.append(r); ids.add(r[0])
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in S) + '\n]\n')
    L = json.load(open('data/lineage.json')); have = {frozenset(e[:2]) for e in L['edges']}
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if frozenset(e[:2]) not in have: L['edges'].append(e)
    open('data/lineage.json', 'w').write(json.dumps(L, **C))
    schools = {x['id'] for x in json.load(open('data/schools.json'))}
    raw = open('data/stories.json').read(); D = json.loads(raw); n = 0
    for kind, known, items in (('school', schools, SCHOOL), ('smith', ids, SMITH)):
        for i, v in items.items():
            assert i in known, i
            d = D[kind].setdefault(i, {'k': [], 'p': []})
            for g in ('p', 'k'):
                have = d.setdefault(g, [])
                for t in v.get(g, []):
                    for ks in re.findall(r'\[\[([^\]]+)\]\]', t):
                        for k in ks.split(','):
                            if k not in D['src']: D['src'][k] = SRC[k]
                    if t not in have: have.append(t); n += 1
    for kind, a, b, t in APART:
        for x in (a, b): assert x in (ids if kind == 'smith' else schools), x
        if not any(x['t'] == t for x in D['apart']): D['apart'].append({'k': kind, 'a': a, 'b': b, 't': t}); n += 1
        for k in re.findall(r'\[\[([^\]]+)\]\]', t)[0].split(','): D['src'].get(k) or D['src'].update({k: SRC[k]})
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(len(S), 'smiths,', len(L['edges']), 'edges,', n, 'new paragraphs')

main()
