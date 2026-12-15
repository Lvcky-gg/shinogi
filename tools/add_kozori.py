"""Kozori batch and NBTHK reference notes, collected 14 Dec 2026.

Kozori: Robert Cole's Sho-shin pages (https://www.sho-shin.com/kozori1.htm to kozori8.htm) give the family charts in
romanised form only. They are copyright, so only facts are used, reworded and cited. A new smith was added only where
the Agency for Cultural Affairs database (online.bunka.go.jp) confirms the kanji. Chart links use kind "t" (debated).
NBTHK: shinsa standards (revised 19 May 2015), shinsa flow, schedule, fees, paper history and sword care, touken.or.jp.
Run from repo root: python3 tools/add_kozori.py  (idempotent).
"""
import json

SS = 'https://www.sho-shin.com/kozori%d.htm'
SRC = {f'ss-kozori{n}': [f'Robert Cole, Sho-shin: Bizen Kozori school, {t}', SS % n] for n, t in [
    (1, 'Shigeyoshi and Morimitsu lines'), (2, 'the four brothers'), (3, 'Tsunehiro'),
    (5, 'Yoshikage, Iemori, Tadamitsu and Norimitsu lines'), (6, 'Yoshimitsu line'), (7, 'Hidemitsu line'), (8, 'Masamitsu line')]}
BK = {'581366': '太刀 銘備州長舩家守／應永元年十月日', '464527': '太刀 銘 備州長船家守 応永元年十月　日',
      '209819': '太刀〈銘備州長船住成家／貞治二二年十二月日〉', '447125': '短刀 銘 備州長船重吉 □徳元年八月　日',
      '156021': '太刀〈銘備州長船秀光／応安二二年十月日〉', '203060': '太刀〈銘備州長船秀光／康暦二年二月日〉',
      '209599': '太刀〈銘備州長船秀光／至徳四年〉', '477178': '太刀 銘 備州長船秀光 康応元年六月　日',
      '604439': '刀 銘 備州長船秀光／応安五年二月', '455173': '太刀 銘 備州長船秀光／明徳二二年二月日',
      '198443': '太刀〈銘備州長船師光／応永九年〉', '440592': '短刀 銘 備州長船師光 応永十二年十月　日',
      '209579': '脇指〈銘備州長船義景／応安七年二月日〉', '203540': '太刀〈銘備前国長船住義景／〉',
      '154228': '太刀〈銘備州長船経家／文安二年二月日〉', '154118': '太刀〈銘備州長船政光康安元年十一月日／〉',
      '476736': '短刀 銘 備州長船政光 永和二年二月　日', '589596': '太刀 銘 備州長船政光／応永五年二月日'}
SRC.update({f'bk-{i}': [f'Bunka Isan Online (Agency for Cultural Affairs): {t}', f'https://online.bunka.go.jp/heritages/detail/{i}'] for i, t in BK.items()})

ROWS = [
 ["shigeyoshi_kozori", "Kozori Shigeyoshi", "小反重吉", "kozori", "NB", "c. 1362–1390", "", "Signed 備州長船重吉. An earlier Shigeyoshi, Kuzaemon, is one of the names put forward as founder of the school."],
 ["nariie_kozori", "Osafune Nariie", "長船成家", "kozori", "NB", "c. 1352–1381", "h_choji:2 h_gunome:2 a_sakaashi:2 u_midare:2 r_bohi:2 r_soebi:2 p_wide:1", "Signed 備州長船住成家. Tachi dated 1365 is an Important Cultural Property."],
 ["iemori_kozori", "Kozori Iemori", "小反家守", "kozori", "NB MO", "c. 1379–1394", "k_ko:2 p_thin:1 h_kogunome:3 e_tight:1", "Signed 備州長船家守; two tachi dated 1394 are in the national museums."],
 ["tsunehiro_kozori", "Kozori Tsunehiro", "小反恒弘", "kozori", "NB MO", "c. 1379–1400", "h_koshinohiraita:3 h_togari:1 k_ko:1", "Named with Hidemitsu and Moromitsu as a leading Kozori smith."],
 ["yoshikage_osafune", "Osafune Yoshikage", "長船義景", "soden", "NB", "c. 1368–1375", "k_o:2 u_midare:2 j_hadatatsu:1 h_notare:2 h_gunome:2 a_ashi:1 a_yo:1 b_yakitsume:1", "Signed 備州長船義景 and 備前国長船住義景. Wakizashi dated 1374."],
]
EDGES = [["yoshimitsu_soden", "yoshimitsu_kozori1", "t"], ["shigeyoshi_kozori", "nariie_kozori", "t"], ["shigeyoshi_kozori", "yasumitsu", "t"],
         ["kanemitsu", "yoshikage_osafune", "t"], ["yoshikage_osafune", "iemori_kozori", "t"], ["chogi", "tsunehiro_kozori", "t"]]

SCHOOL = {"k": [
  "The Agency for Cultural Affairs defines Kozori-mono as the group of Nanbokuchō Bizen smiths whose blades are slender overall and tempered in a small-patterned gunome-midare. It ranks Hidemitsu as highly skilled and names him with Tsunehiro and Moromitsu as the group's representatives. [[bk-604439]]",
  "Not every blade is slender: the 1371 Hidemitsu tachi, an Important Cultural Property, is wide and thin with an ō-kissaki, and a 1372 Hidemitsu has an ō-kissaki and a standing bō-utsuri. [[bk-156021,bk-604439]]",
  "Cole sees the Kanemitsu manner with less sori. Later work has a low ko-gunome that turns pointed, or a rounded gunome that can be mistaken for Yoshii. [[ss-kozori1]]"],
 "p": [
  "Two explanations of the name are recorded: a founder called Kozori Kuzaemon, whom Cole's chart identifies with the second Shigeyoshi (c. 1331), or a nickname for the shallower curve (ko-zori) of blades made after Kanemitsu. [[ss-kozori1]]",
  "Cole's charts split Kozori into several lines: Shigeyoshi and his descendants; four brothers, Mitsuhiro, Mitsuhisa, Moriyasu and Toshiyuki, around 1361–62; Tsunehiro, out of the Chōgi school; Iemori, a pupil of Yoshikage; a Yoshimitsu line; a Hidemitsu line; and a Masamitsu line from Kanemitsu's workshop. [[ss-kozori1,ss-kozori2,ss-kozori3,ss-kozori5,ss-kozori6,ss-kozori7,ss-kozori8]]",
  "The group leads on to later Bizen. Cole makes the Ōei-Bizen smith Yasumitsu a son of the third Shigeyoshi, and traces the Sue-Bizen Tadamitsu line back to Iemori. These family links come from the charts of sword books and are not settled. [[ss-kozori1,ss-kozori5]]"]}

INDEX = "Cole's chart has the same succession of dates for the name: Enbun (1356) to Eiwa (1375), then Eikyō (1429), Bunmei (1469), Eishō (1504) and Tenbun (1532), the last two counted as Sue-Bizen. [[ss-kozori6]]"
SMITH = {
 "shigeyoshi_kozori": {"k": ["Cole describes a tantō of about 22 cm (7.3 sun) with a thick kasane and uchizori: standing mokume, bō-utsuri and a tight suguha or shallow notare in nioi. More usual for him is gunome-chōji in ko-nie. [[ss-kozori1]]"],
  "p": ["Cole lists three early generations: the first (c. 1303), a son and pupil of Osafune Kagehide; the second (c. 1331), Kozori Kuzaemon; and the third, working from Jōji (1362) to Meitoku (1390) and named as father of the Ōei-Bizen smith Yasumitsu. [[ss-kozori1]]",
        "Tokyo National Museum holds a tantō signed 備州長船重吉 and dated the eighth month of the first year of an era whose first character is lost and whose second is 徳. [[bk-447125]] Eitoku (1381), Shitoku (1384) and Meitoku (1390) would all fit the third generation's dates."]},
 "nariie_kozori": {"k": ["The 1365 tachi: 78.7 cm, sori 2.4 cm, motohaba 3.1 cm, chū-kissaki and koshi-zori; tight ko-itame with a clear midare-utsuri; chōji mixed with gunome, busy ashi and yō, slanting (saka-gakari) throughout, with a tight nioiguchi; midare-komi bōshi ending ko-maru; bōhi with soebi; an ubu tang with katte-sagari yasurime. [[bk-209819]]"],
  "p": ["His tachi signed 備州長船住成家 and dated the twelfth month of Jōji 4 (1365) is an Important Cultural Property. The official note calls it the first generation's best work, sound in ji and ha. [[bk-209819]]",
        "His descent is disputed. The official note reports a tradition that he came from Kagehide's line but says this is unclear. Cole makes him a son of Shigeyoshi, dates him 1352–1381, and lists a second Nariie in Ōei. [[bk-209819,ss-kozori1]]"]},
 "iemori_kozori": {"k": ["Cole describes a thin, shallow ko-dachi with ko-kissaki: ko-itame and itame with ji-nie and faint utsuri in spots along the shinogi, a narrow, even ko-gunome in tight ko-nie, and a small ko-maru with short kaeri. Some blades have a livelier gunome-chōji. [[ss-kozori5]]"],
  "p": ["Kyoto National Museum calls Iemori a smith of the Kozori, a minority group within the Osafune school, and sees early Muromachi character in its tachi dated the tenth month of Ōei 1 (1394). Its kenukigata-tachi mounting was made later for the blade by the Kiya, a polishing house ranked beside the Hon'ami. [[bk-581366]] Tokyo National Museum has another Iemori tachi dated the same month. [[bk-464527]]",
        "Cole makes him the third Iemori: son of the Kozori Morimitsu, pupil of Yoshikage, working from Kōryaku (1379) to Ōei (1394). From him the chart runs to the Sue-Bizen Tadamitsu line. [[ss-kozori5]]"]},
 "tsunehiro_kozori": {"k": ["Cole on the Ōei-era Tsunehiro: a narrow tachi with ko-kissaki and saki-zori; standing itame under a clear utsuri; koshi-no-hiraita gunome-chōji with some togari, tight nioi and small ashi; a pointed midare bōshi; a small tachi-mei. [[ss-kozori3]]"],
  "p": ["The Agency for Cultural Affairs names Tsunehiro with Hidemitsu and Moromitsu as the representative Kozori smiths. [[bk-604439]]",
        "Cole puts a first Tsunehiro in the Chōgi school, a second in Kōryaku (1379) and a third in Ōei (1394), signing Bishū Osafune Tsunehiro. [[ss-kozori3]]"]},
 "yoshikage_osafune": {"k": ["The signed tachi: shortened to 74.2 cm, shallow sori of 1.6 cm, wide throughout (3.1 to 2.8 cm) with an ō-kissaki; itame that stands a little, with ji-nie and midare-utsuri; notare mixed with gunome, a rather subdued nioiguchi with ko-nie and many ashi and yō; midare-komi bōshi finished in yakitsume. [[bk-203540]]"],
  "p": ["Two of his blades are Important Cultural Properties: a tachi signed 備前国長船住義景, and a wakizashi signed 備州長船義景 dated Ōan 7 (1374), owned by Tanzan Jinja in Nara. [[bk-203540,bk-209579]]",
        "Cole makes him a pupil of Kanemitsu and son-in-law of Chōgi, and the teacher of the Kozori smiths Iemori, Mitsusue and Ieshige. [[ss-kozori5]]"]},
 "hidemitsu_kozori": {"k": ["Tachi of 1371, which the official note calls a masterpiece of the first Hidemitsu of the Kozori group: 81.5 cm, wide and thin with an ō-kissaki; ko-itame with some flowing grain and faint utsuri; gunome with midare in a subdued nioiguchi with ko-nie; bonji, ken and kuwagata carvings. [[bk-156021]]",
        "Katana of 1372: 75.0 cm, sori 2.7 cm, ō-kissaki; tight ko-itame with ji-nie and a standing bō-utsuri; small gunome with ko-chōji and ko-midare, tight nioiguchi; pointed midare-komi bōshi; kurikara and gomabashi. [[bk-604439]]"],
  "p": ["Dated blades on the national database run from 1371 and 1372 to 1380, 1387, 1389 and 1393. [[bk-156021,bk-604439,bk-203060,bk-209599,bk-477178,bk-455173]] Because signed work covers so long a span, the name is thought to have passed through several generations, from Nanbokuchō to late Muromachi. [[bk-604439]]",
        "The sources do not agree on the first generations. Tokyo National Museum reports one account that Hidemitsu was a pupil of Motomitsu; Cole makes Motomitsu his father, starts the line around 1326–1336, and treats the second, Uemon no Jō (1362–1381), as the first Kozori Hidemitsu. The Agency for Cultural Affairs calls the maker of the 1371 tachi the first. [[bk-455173,ss-kozori7,bk-156021]]",
        "The 1389 tachi, a quiet blade in a suguha manner, was presented to the imperial court by the shōgun Tokugawa Iemochi when he went up to Kyōto in 1864. Its origami, by Hon'ami Tadaaki, is dated the year before. [[bk-477178]]"]},
 "hidemitsu2": {"p": ["Cole separates a third Hidemitsu, working from Shitoku (1384) into Ōei, whose hamon is koshi-no-hiraita gunome-chōji, and a fourth, Saemon no Jō, from Ōei 20 (1413) to Bun'an (1444), a pupil of Morikage. [[ss-kozori7]] Tokyo National Museum's tachi of 1393 falls in the third's dates; its shape looks back to Kamakura. [[bk-455173]]"]},
 "yoshimitsu_kozori1": {"p": ["Cole dates the first Kozori Yoshimitsu from Enbun (1356) to Eiwa (1375), earlier than the index. He calls him Totarō, son of the Osafune Yoshimitsu who was Kanemitsu's brother, and so Kanemitsu's nephew, and gives him a pupil, Yoshihiro. [[ss-kozori6]]",
        "Cole's page is romanised and does not show which characters each Yoshimitsu used. [[ss-kozori6]] If the family link is right, the line passed from 義光 to 吉光, so check the first character of the mei."]},
 "yoshimitsu_kozori2": {"p": [INDEX]}, "yoshimitsu_kozori3": {"p": [INDEX]}, "yoshimitsu_osafune4": {"p": [INDEX]}, "yoshimitsu_osafune5": {"p": [INDEX]},
 "moromitsu": {"p": ["The Agency for Cultural Affairs counts Moromitsu among the representative Kozori smiths, though he is usually filed with Ōei-Bizen. [[bk-604439]] Dated examples include a tachi of Ōei 9 (1402) at Kitano Tenmangū, an Important Cultural Property, and a tantō of 1405 in Tokyo National Museum. [[bk-198443,bk-440592]]"]},
 "tsuneie": {"p": ["A tachi signed 備州長船経家 and dated Bun'an 2 (1445), at Kitaguchi Hongū Fuji Sengen Jinja, is an Important Cultural Property. [[bk-154228]] Cole's chart has an earlier Tsuneie, a Kozori smith of about 1368. [[ss-kozori2]]"]},
 "masamitsu": {"k": ["Late work, a tachi of 1398 with an ubu tang: 67.0 cm, ko-kissaki, strong koshi-zori and clear taper; standing itame with mokume and utsuri; gunome that run in pairs; shallow notare bōshi with a little hakikake. [[bk-589596]]"],
  "p": ["Signed and dated work runs about forty years, from a tachi of Kōan 1 (1361), an Important Cultural Property, through a tantō of 1376 to a tachi of 1398. [[bk-154118,bk-476736,bk-589596]]",
        "Cole sees two phases: early blades close to Kanemitsu, with sloping kataochi gunome, and later ones in the Kozori manner with a low, even ko-gunome. Some books give the Ōei work to a second generation. [[ss-kozori8]]"]},
 "norimitsu_ho": {"p": ["Cole records his giant ōdachi: 377.6 cm overall with a nagasa of 223.5 cm, three mekugi-ana, signed Bishū Osafune Norimitsu at the age of 33 for Yakushiji Yagorō Hisamochi, then 21. He gives the date as 1448; the year he transcribes, Bun'an “ni-ni” (2+2, the fourth), is 1447 by the usual count. He also shows a one-handed sword of 56.6 cm dated Bun'an 6 (1449). [[ss-kozori5]]"]},
}

PAPERS = {
 "NBTHK Hozon Tōken": "Worth preserving; the entry level. Under the NBTHK's standards (revised 2015) it takes work up to the end of Edo with a genuine signature, or unsigned work whose period, province and school can be named. Some tiredness or flaws are allowed. Work from Meiji on must be signed and well made. Retempered blades fail, apart from rare signed work by famous smiths no later than Nanbokuchō.",
 "NBTHK Tokubetsu Hozon Tōken": "Especially worth preserving: a Hozon blade that is better made and well preserved. Unsigned Muromachi and Edo blades do not normally qualify, unless judged superior work by a famous smith in excellent condition.",
 "NBTHK Jūyō Tōken": "Important sword, judged once a year and open only to blades with Tokubetsu Hozon. Unsigned work can pass only if it is no later than Nanbokuchō. Muromachi and later work must be signed, and Edo and later work should in principle have an ubu, signed tang. Published in the Zufu.",
 "NBTHK Tokubetsu Jūyō Tōken": "Especially important: the society's top tier, judged every second year and open only to Jūyō blades. The standard is a value equal to a Jūyō Bijutsuhin or close to a Jūyō Bunkazai.",
 "Old NBTHK Kichō / Tokubetsu Kichō": "Kichō papers began in September 1948, with Tokubetsu Kichō for better work. The system ended in 1982, when Hozon replaced it. Now discounted by the market; often resubmitted.",
 "Kōshu Tokubetsu Kichō": "The top grade of the old papers, issued from September 1973 until 1982; still respected.",
}
PAPERS_NEW = [
 ["Hold and no change", "保留・現状", "Two shinsa results that are not a pass or a fail. Horyū (保留) means the judges could not settle whether a signature is right, or could not readily attribute an unsigned blade; there is no fee. Genjō (現状) means a blade that already holds a paper stays at that level."],
 ["How NBTHK shinsa runs", "審査の流れ", "Apply in advance, online or by post, the month before. Submit the blade with its reservation slip, original registration certificate and any earlier papers. The result comes by post, then the blade is returned and the paper follows. Places are limited, and applying twice for one item voids both. In fiscal 2026 swords were taken in June, September, December and March for Hozon and Tokubetsu Hozon, in October for Jūyō, and in April for Tokubetsu Jūyō. Check touken.or.jp for current dates."],
 ["NBTHK fees (from November 2026)", "審査料", "For a sword, member / non-member, tax included. Hozon: pass ¥35,200 / ¥40,700, fail ¥14,300 / ¥19,800. Tokubetsu Hozon alone: pass ¥49,500 / ¥55,000. Both at once, both passed: ¥78,100 / ¥89,100. Jūyō: pass ¥314,600 / ¥369,600, not passed ¥29,700 / ¥84,700. Tokubetsu Jūyō: pass ¥486,200 / ¥541,200, not passed ¥44,000 / ¥99,000. The society does not value swords."],
 ["Checking an NBTHK paper", "台帳照会", "The society will check a paper's number and issue date against its register by phone. It warns that a match does not prove the paper or the blade genuine, because papers are forged with matching signatures and lengths; by appointment it will examine the blade itself. A lost Hozon paper is not reissued; a lost Jūyō paper can be replaced once by a certificate of designation."],
]
CARE = {
 "Oil": "Remove old oil with nuguigami or a soft tissue, working from the mune and up from the habaki toward the tip, with no pressure at the kissaki. Apply a thin, even film of chōji oil; too much runs into the saya. The NBTHK advises fresh oil about once a month for the first six months after a polish, then care twice a year, in spring and autumn.",
 "Uchiko": "Use sparingly and only on old, stable polishes; overuse leaves fine scratches. The NBTHK's own routine still includes a light uchiko between two wipes. Keep one paper for the old oil and another for the powder, and keep both clean: grit scratches.",
 "Storage": "Store the blade in a shirasaya, not in koshirae, lying flat in a dry place away from heat. Stood upright, the oil runs down to the tip. The NBTHK warns against camphor and naphthalene mothballs, which cause rust. Koshirae, by contrast, should not be kept too dry.",
 "Polish": "Only a trained togishi should polish or treat rust; never rub at it yourself. Rust that returns in one place often means the blade is touching the saya, which needs a saya maker. Shirasaya are closed with rice paste so they can be split and cleaned; never use modern glue. A sashikomi or hadori finish changes how the hamon looks.",
 "Shinsa": "Hozon comes first, then each step up; Hozon and Tokubetsu Hozon can be applied for together. The NBTHK needs the blade's original Japanese registration certificate, so owners abroad usually go through a dealer or agent in Japan. See Papers for the standards, dates and fees.",
}

def add(dst, new):
    for t in new:
        if t not in dst: dst.append(t)

def main():
    C = dict(ensure_ascii=False, separators=(',', ':'))
    S = json.load(open('data/smiths.json')); ids = {r[0] for r in S}
    for r in ROWS:
        if r[0] not in ids: S.append(r); ids.add(r[0])
    for r in S:
        if r[0] == 'hidemitsu_kozori': r[5], r[7] = 'c. 1362–1393', 'The best known Kozori smith; dated work from 1371.'
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in S) + '\n]\n')

    L = json.load(open('data/lineage.json')); have = {frozenset(e[:2]) for e in L['edges']}
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if frozenset(e[:2]) not in have: L['edges'].append(e)
    open('data/lineage.json', 'w').write(json.dumps(L, **C))

    raw = open('data/stories.json').read(); D = json.loads(raw); D['src'].update(SRC)
    for kind, items in (('school', {'kozori': SCHOOL}), ('smith', SMITH)):
        for i, v in items.items():
            assert kind == 'school' or i in ids, i
            d = D[kind].setdefault(i, {'k': [], 'p': []})
            for k in ('k', 'p'): add(d.setdefault(k, []), v.get(k, []))
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))

    p = 'data/schools.json'; t = open(p).read()
    for a, b in [
        ('"f":"s_nanboku:1 s_oei:1 j_itame:2 u_jifu:1 u_midare:1 h_komidare:2 h_kogunome:2 a_nioi:2 b_komaru:1 mei_niji:1","x":"h_juka",\n"hist":"Minor Osafune line: Hidemitsu, Mitsutsune, Tsuneie and others."',
         '"f":"s_nanboku:1 s_oei:1 p_narrow:1 j_itame:2 u_jifu:1 u_midare:1 u_bo:1 h_komidare:2 h_kogunome:2 h_koshinohiraita:2 a_nioi:2 b_komaru:1 mei_niji:1","x":"h_juka",\n"hist":"Osafune smiths outside the main line, between Kanemitsu and Ōei-Bizen: Hidemitsu, Tsunehiro, Moromitsu, Shigeyoshi, Nariie, Iemori and others."'),
        ('"sugata":"Small Nanbokuchō and early Muromachi blades.","jigane":"Itame, standing.","hamon":"Small, busy ko-midare and ko-gunome."',
         '"sugata":"Mostly slender late Nanbokuchō and early Muromachi blades with shallow sori; some around 1370 are wide with ō-kissaki.","jigane":"Itame with mokume, often standing, with utsuri.","hamon":"Small, busy ko-midare and ko-gunome, or gunome open at the base (koshi-no-hiraita)."')]:
        if b not in t: assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    open(p, 'w').write(t)

    # ref.json is hand-formatted, one entry per line: edit lines in place
    p = 'data/ref.json'; ref = json.load(open(p)); lines = open(p).read().split('\n')
    for sec, new in (('papers', PAPERS), ('care', CARE)):
        start = lines.index(f'"{sec}":['); end = next(i for i in range(start, len(lines)) if lines[i].startswith(']'))
        for i in range(start + 1, end):
            r = json.loads(lines[i].rstrip(','))
            if r[0] in new: r[-1] = new[r[0]]; lines[i] = json.dumps(r, **C) + (',' if lines[i].endswith(',') else '')
    names = {r[0] for r in ref['papers']}; at = next(i for i, l in enumerate(lines) if l.startswith('["Old NBTHK Kichō'))
    lines[at:at] = [json.dumps(r, **C) + ',' for r in PAPERS_NEW if r[0] not in names]
    open(p, 'w').write('\n'.join(lines)); json.load(open(p))
    print(f'{len(S)} smiths, {len(L["edges"])} edges')

main()
