"""Kozori, every smith, 17 Dec 2026: 25 new cards, lineage links, signatures and Robert Cole's data.

A card was added where the 1936 Osaka price list or Fujishiro (1938) gives the kanji and either of them, or Cole, puts the
smith in the Kozori group. Cole's pages are copyright: only facts are used, reworded and cited. His charts are romanised, so
he is cited only where the era and signature fit one smith. All links use kind "t" (debated).
The Osaka, Fujishiro, Kōson and Takase notes are in tools/kenwa_notes.tsv and tools/fujishiro_notes.tsv; the tangs in tools/photos.tsv.
Run from repo root after add_kozori.py and before add_fujishiro.py: python3 tools/add_kozori2.py  (idempotent).
"""
import json

# id, name, kanji, period, dates, note (signs 備州長船 + name unless the note says otherwise)
NEW = [
 ["morihisa", "Morihisa", "守久", "NB", "c. 1362–1368", "One of two names given as founder of the group; dated work from 1362."],
 ["morimitsu", "Morimitsu", "守光", "NB MO", "c. 1369–1409", "Written 守光, not the famous 盛光. Dated work from 1369."],
 ["mitsuhiro", "Mitsuhiro", "光弘", "NB", "c. 1361–1364", "Head of a line of his own within Kozori."],
 ["mitsumune", "Mitsumune", "光宗", "NB", "c. 1368–1375", "Son of Mitsuhiro."],
 ["mitsuchika", "Mitsuchika", "光近", "MO", "c. 1394–1428", "Said to be Mitsuhiro's pupil and the father of Mitsumori."],
 ["mitsumori", "Mitsumori", "光守", "NB MO", "c. 1390–1401", "Son of Mitsuchika; a blade dated 1401 is recorded."],
 ["sukemitsu", "Sukemitsu", "祐光", "NB", "c. 1355", "Of Mitsuhiro's line, a century before the well-known 祐光."],
 ["mitsuhisa", "Mitsuhisa", "光久", "NB", "c. 1362–1368", "Said to be Mitsuhiro's brother."],
 ["mitsusue", "Mitsusue", "光末", "NB MO", "c. 1378–1414", "Two generations, dated 1378 and 1414."],
 ["moriyasu", "Moriyasu", "守安", "NB", "c. 1364", "Said to be Mitsuhiro's brother; a blade dated 1364 is recorded."],
 ["mitsushige", "Mitsushige", "光重", "NB", "c. 1356–1361", "Abe Shigeyoshi's group. Thin tantō with slanting gunome."],
 ["shigeie", "Shigeie", "重家", "NB", "c. 1356–1361", "Son of Shigeyoshi. Flat wakizashi with a saw-tooth hamon."],
 ["mitsuie", "Mitsuie", "光家", "NB", "c. 1392", "Said to be a pupil of Nariie."],
 ["ieshige", "Ieshige", "家重", "NB MO", "c. 1380–1399", "Pupil of Yoshikage; close to Ōei-Bizen."],
 ["iemitsu", "Iemitsu", "家光", "MO", "c. 1405", "Works like Iemori."],
 ["tsunemitsu", "Tsunemitsu", "恒光", "MO", "c. 1394–1422", "A late member of the group; a blade dated 1422 is recorded."],
 ["yoshitsugu", "Yoshitsugu", "義次", "NB MO", "c. 1358–1398", "Works like Yoshikage; teacher of Yoshikiyo. Signs 備前國住義次."],
 ["yoshikiyo", "Yoshikiyo", "義清", "NB", "c. 1362–1368", "Thin, curved tantō with a saw-tooth hamon."],
 ["yukimitsu_ko", "Yukimitsu (幸光)", "幸光", "NB MO", "c. 1368–1399", "Written 幸光. Dated work of 1370 and 1399."],
 ["yukimitsu_gyo", "Yukimitsu (行光)", "行光", "NB", "c. 1390–1394", "Written 行光, like the Kamakura master."],
 ["motomasa", "Motomasa", "基正", "NB MO", "c. 1384–1395", "Fujishiro asks whether he is Kozori. Not the Motomasa who writes 基政."],
 ["toshimitsu", "Toshimitsu", "利光", "NB MO", "c. 1384–1403", "From Nagamitsu's line; everything in a small pattern."],
 ["morikage", "Morikage", "守景", "NB MO", "c. 1395", "Written 守景, not the Ōmiya master 盛景."],
 ["hidetsugu", "Hidetsugu", "秀次", "NB MO", "c. 1368–1400", "Son of Hidemitsu."],
]
ROWS = [[i + '_kozori', 'Kozori ' + n, '小反' + k, 'kozori', p, d, '', t if 'Signs ' in t else f'{t} Signs 備州長船{k}.'] for i, n, k, p, d, t in NEW]
ROWS.append(["morisuke_kozori2", "Kozori Morisuke (Ōei)", "小反守助 (応永)", "kozori", "MO", "c. 1420", "", "Dated work of 1420; father of the first Norimitsu (則光). Signs 備州長船守助."])
E_ = [("shigeyoshi_kozori", "shigeie_kozori"), ("shigeyoshi_kozori", "mitsushige_kozori"), ("shigeyoshi_kozori", "morimitsu_kozori"), ("morimitsu_kozori", "iemori_kozori"),
      ("nariie_kozori", "mitsuie_kozori"), ("yoshikage_osafune", "ieshige_kozori"), ("yoshikage_osafune", "mitsusue_kozori"), ("mitsuhisa_kozori", "mitsusue_kozori"),
      ("iemori_kozori", "iemitsu_kozori"), ("mitsuhiro_kozori", "mitsumune_kozori"), ("mitsuhiro_kozori", "mitsuchika_kozori"), ("mitsuchika_kozori", "mitsumori_kozori"),
      ("mitsuhiro_kozori", "sukemitsu_kozori"), ("yoshitsugu_kozori", "yoshikiyo_kozori"), ("hidemitsu_kozori", "hidetsugu_kozori"), ("toshimitsu_kozori", "toshimitsu_osa"),
      ("morisuke_kozori", "morisuke_kozori2"), ("morisuke_kozori2", "norimitsu_oei"), ("tomomitsu", "moromitsu")]

SRC = {'nwk-kozori': ['NihontoWatch, overview of the Kozori school, drawing on NBTHK entries', 'https://nihontowatch.com/schools/NS-Kozori']}
LEAD = "In short: if it is late Nanbokuchō Osafune but everything is small, think Kozori. Look for a low, crowded midare that keeps changing its small shapes, a standing itame with thick pale chikei like stripes of another steel, utsuri, a sharp-tipped midare-komi bōshi, and a small, finely cut mei. [[tb-664,tb-699,tb-753,nbj-45-74,nbj-9-48]]"
SCHOOL = {"k": [LEAD,
  "How to tell the members apart, from NihontoWatch's reading of the NBTHK entries. Moromitsu has the lowest and quietest midare. Nariie's gunome crowds together where Kanemitsu's opens. Hidemitsu leans toward slanting ashi, near Aoe, and sometimes turns to chū-suguha. Tsunehiro likes a gunome close to kataochi. Iesuke and Iemori open the valleys, as Ōei-Bizen does. [[nwk-kozori]]",
  "NihontoWatch: older blades have a deep koshi-zori with clear funbari and a small kissaki. Toward Ōei the kasane grows heavy. [[nwk-kozori]]",
  "NihontoWatch: the ji is itame with mokume and nagare, standing a little, with fine ji-nie. The utsuri is usually midare, sometimes bō or straight. The small hamon is in nioi with ko-nie. It sits on a shallow ko-notare, with pointed and squared elements. The bōshi is pointed or ko-maru, with hakikake. [[nwk-kozori]]",
  "Fujishiro's entries sort the group into two kinds of work. Yoshikiyo, Shigeie and Tsunehiro are known for curved tantō or flat wakizashi with a saw-tooth hamon (nokogiri-ba). Nariie, Iemori, Tsunemitsu and Toshimitsu are known for small gunome-chōji. Mitsushige and Yukimitsu (行光) made both kinds, with the slanting gunome on the tantō. [[fj-k69,fj-k184,fj-k77,fj-k84,fj-k13,fj-k22,fj-k182,fj-k178]]",
  "Read both characters of the mei, because many Kozori names sound like a better-known smith's: 守光 and 盛光 (Morimitsu), 守景 and 盛景 (Morikage), 守助 and 盛助 (Morisuke), 安光 and 康光 (Yasumitsu), 幸光 and 行光 (Yukimitsu), 基正 and 基政 (Motomasa). [[opl-217,opl-215,opl-219,opl-136,opl-187,opl-222]]"],
 "p": ["The Osaka price list of 1936 values most Kozori smiths at 800 to 1,500 yen, and the first Hidemitsu at 4,000. The great Kanemitsu pupils it describes nearby, such as Motomitsu, stand at 5,000. [[opl-208,opl-191,opl-222]]",
  "NihontoWatch sums up the NBTHK's use as a definition by exclusion: late Osafune smiths who belong to none of the Kanemitsu, Chōgi, Motoshige or Ōmiya lines. [[nwk-kozori]]",
  "NihontoWatch: collectors value the group for its many ubu, signed and dated tachi, which give late Osafune history almost year by year from Jōji (1362) into Ōei. Blades came down in the Kuroda, Kaga Maeda, Shōnai Sakai and Hōjō families. [[nwk-kozori]]"]}
C = lambda n: f' [[ss-kozori{n}]]'
SMITH = {
 "yoshimitsu_kozori1": {"k": [
   "The mei 備州長船吉光 stayed the same for about 160 years, so the mei alone does not name the generation. Look for a date, then judge the shape: late Nanbokuchō for the first, Eikyō for the second, Bunmei for the third, Sue-Bizen for the fourth and fifth. [[nc-YOS413,nc-YOS414,nc-YOS415,nc-YOS416,nc-YOS417]]"]},
 "yoshimitsu_kozori2": {"k": [
   "The only word found on his own hamon is in a book of 1792: midare, a wavy hamon, on the blade of 1430. The period is Eikyō-Bizen: the gunome is smaller and narrower than in Ōei work, and the valleys run further down toward the edge. [[sk-laterbizen]]",
   "Compare Norimitsu of the same years: a gentle shape with shallow sori, fine mokume with bō-utsuri, a large koshi-no-hiraita with little activity, and a short kaeri. [[nag-bs]]"]},
 "morihisa_kozori": {"k": ["Cole: mokume, with ko-gunome midare and ashi, or gunome-chōji." + C(1)], "p": ["Cole keeps him apart from Shigeyoshi's line and starts a small line with him: Morimoto, then Iehide and Moriyuki. A second Morihisa, in Ōei, was a son of the first Morimitsu (守光)." + C(1)]},
 "morimitsu_kozori": {"k": ["Cole on the first: Kanemitsu's manner, gunome-chōji with wide valleys. The second, in Ōei: tachi of normal width with a thick back, a strong bō-utsuri, and small gunome-chōji mixed with ko-chōji." + C(1)],
  "p": ["Cole makes him a son of the second Shigeyoshi and the father of Iemori." + C(1) + " Later smiths of the name, in Eikyō (1429), Kanshō (1460) and Meiō (1492), come down from Sukemitsu. The Eikyō one has gunome-chōji with slanting ashi." + C(2)]},
 "mitsuhiro_kozori": {"k": ["Cole: chū-suguha with ashi, or gunome-chōji." + C(2)], "p": ["Cole makes him one of four brothers, with Mitsuhisa, Moriyasu and Toshiyuki." + C(2)]},
 "mitsumune_kozori": {"k": ["Cole: from ko-midare to gunome-midare." + C(2)], "p": ["Cole lists two later generations, in Ōei and Eikyō." + C(2)]},
 "mitsumori_kozori": {"k": ["Cole: some togari in the second generation's work." + C(1)]},
 "sukemitsu_kozori": {"k": ["Cole: mokume, with ko-midare in chū-suguha and gunome." + C(2)], "p": ["Cole also makes him Mitsuhiro's pupil but dates him to Meitoku (1390), a generation later than the price list's blade of 1355." + C(2)]},
 "mitsuhisa_kozori": {"k": ["Cole: Kozori gunome-chōji." + C(2)], "p": ["Cole makes him Mitsuhiro's brother and the father of Mitsusue and Tsuneie." + C(2)]},
 "mitsusue_kozori": {"k": ["Cole: gunome-chōji like Yoshikage and Kanemitsu." + C(5)], "p": ["Cole makes him a son of Mitsuhisa who studied under Yoshikage." + C(5)]},
 "moriyasu_kozori": {"k": ["Cole: gunome-chōji of medium width, in the style of his day." + C(2)], "p": ["Cole makes him Mitsuhiro's brother. A second Moriyasu worked from about 1368 into Ōei." + C(2)]},
 "mitsushige_kozori": {"k": ["Cole: standing mokume. Gunome-chōji on a suguha base, or ko-midare made of ko-chōji." + C(1)], "p": ["Cole makes him a son of Shigeyoshi. He warns that the name is also found in Ko-Bizen and in Motoshige's group." + C(1)]},
 "shigeie_kozori": {"k": ["Cole: close to the Kanemitsu school, but in a small pattern of ko-chōji and ko-midare." + C(1)], "p": ["Cole counts him as the second Shigeie, working to about 1368. An earlier one, about 1334, was the first Shigeyoshi's son or pupil." + C(1)]},
 "mitsuie_kozori": {"k": ["Cole: suguha with ashi, or gunome-chōji with ko-chōji." + C(1)]},
 "ieshige_kozori": {"k": ["Cole: gunome-midare in ko-nie and nioi." + C(5)], "p": ["Cole dates him from Kōryaku (1379), as a pupil of Yoshikage. He files an Ōei Ieshige under Ōmiya Morikage's group, so the name may cover two smiths." + C(5)]},
 "iemitsu_kozori": {"p": ["Cole's chart puts him in the Ōei era, descended from Iemori through Morishige." + C(5)]},
 "yoshitsugu_kozori": {"k": ["Cole: gunome-midare in rough nie. The Ōei-era Yoshitsugu has ko-midare." + C(6)]},
 "yukimitsu_ko_kozori": {"k": ["Cole: gunome-chōji in nioi. The second, in Ōei, ranges from ko-midare to gunome-chōji." + C(1)], "p": ["Cole has three generations, from 1368, in Ōei, and in Kakitsu (1441)." + C(1) + " One of his charts makes a Yukimitsu the grandson of Kanemitsu's brother Yoshimitsu." + C(6)]},
 "yukimitsu_gyo_kozori": {"p": ["Not the same name as 幸光, which is read the same way and belongs to another Kozori Yukimitsu. [[fj-k178,opl-187]]"]},
 "morikage_kozori": {"k": ["Cole: mokume, with gunome-chōji." + C(7)], "p": ["Cole traces him to Hatakeda and makes him the teacher of the fourth Hidemitsu." + C(7)]},
 "hidetsugu_kozori": {"k": ["Cole: itame, with ko-midare made of chōji and gunome." + C(7)], "p": ["Cole also makes him Hidemitsu's son, from Ōan (1368) into Ōei." + C(7)]},
 "morisuke_kozori2": {"k": ["Cole: gunome-midare in the Ōei style." + C(5)], "p": ["Cole counts him as the fourth Morisuke, of a line with Hatakeda roots. In his chart Norimitsu comes from the line through Norimori." + C(5)]},
 "hidemitsu2": {"k": ["Cole: gunome-chōji with open waists, where the first Kozori Hidemitsu has a strong standing utsuri and looks to Kanemitsu's Enbun work." + C(7)]},
 "shigeyoshi_kozori": {"p": ["Cole also gives him pupils or sons who have no card here: Sadamitsu, Shigetsugu, Yoshikuni and Sanemasa." + C(1)]},
}

def add(dst, new):
    for t in new:
        if t not in dst: dst.append(t)

def main():
    J = dict(ensure_ascii=False, separators=(',', ':'))
    S = json.load(open('data/smiths.json')); ids = {r[0] for r in S}
    for r in ROWS:
        if r[0] not in ids: S.append(r); ids.add(r[0])
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **J) for r in S) + '\n]\n')
    L = json.load(open('data/lineage.json')); have = {frozenset(e[:2]) for e in L['edges']}
    for a, b in E_:
        assert a in ids and b in ids, (a, b)
        if frozenset((a, b)) not in have: L['edges'].append([a, b, 't'])
    open('data/lineage.json', 'w').write(json.dumps(L, **J))
    raw = open('data/stories.json').read(); D = json.loads(raw); D['src'].update(SRC)
    for kind, items in (('school', {'kozori': SCHOOL}), ('smith', SMITH)):
        for i, v in items.items():
            assert kind == 'school' or i in ids, i
            d = D[kind].setdefault(i, {'k': [], 'p': []})
            for k in ('k', 'p'): add(d.setdefault(k, []), v.get(k, []))
    k = D['school']['kozori']['k']; k.insert(0, k.pop(k.index(LEAD)))
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(f'{len(S)} smiths, {len(L["edges"])} edges')

main()
