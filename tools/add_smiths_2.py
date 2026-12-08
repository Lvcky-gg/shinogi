"""Batch 2 of smith additions. Sources used to pick names: ja.wikipedia
「刀剣の業物一覧」 (Kaihō Kenshaku wazamono ranks), 「日本の刀工一覧」 (Kokuhō smiths),
Category:日本の刀工, plus standard references (Fujishiro, Nagayama, Sesko).
Run from repo root: python3 tools/add_smiths_2.py  (idempotent: skips ids already present).
Row: [id, name, jp, school, periods, years, overrides, note]
"""
import json, re, sys

W_SJ = "Saijō ō-wazamono"
W_O = "Ō-wazamono"
W_Y = "Yoki-wazamono"
W_W = "Wazamono"

NEW_SCHOOLS = [
 {"id":"nio","n":"Niō","jp":"二王","den":"Yamato","prov":"Suō","per":"KL NB MO ML",
  "yrs":"c. 1250 – 1600",
  "f":"t_tachi:1 o_koshi:1 p_narrow:1 j_itame:2 j_masame:2 j_itamasa:2 u_shirake:2 j_shirakeji:2 h_suguha:3 h_hososugu:1 h_kuichigai:2 h_nijuba:1 a_nie:2 a_hotsure:2 a_uchinoke:1 b_komaru:2 b_yakitsume:1 b_hakikake:1 n_kurijiri:1 n_kiri:1 n_kattesagari:1 mei_niji:2",
  "x":"h_choji h_juka u_midare h_toranba",
  "hist":"Suō school traced to Kiyotsuna in the late Kamakura period. The name is said to come from a temple gate whose Niō guardians the smith saved from fire. The line kept working in Suō through the Muromachi period and, as Niō Kiyozane and others, into shintō. The work is Yamato-den at heart and quiet in feeling.",
  "sugata":"Kamakura–Nanbokuchō tachi of standard width; later uchigatana and hira-zukuri tantō. Nothing extreme.",
  "jigane":"Itame mixed with masame, often slightly hada-tatsu, with a whitish shirake-utsuri.",
  "hamon":"Suguha or ko-midare on a suguha base in ko-nie, with hotsure, kuichigai-ba and nijūba: Yamato-style activity.",
  "boshi":"Ko-maru or yakitsume, with hakikake.",
  "nakago":"Kurijiri; kiri or katte-sagari yasurime.",
  "mei":"Two-character mei 「清綱」, 「清永」, 「清実」, sometimes prefixed 「二王」.",
  "pts":["Yamato-style suguha with hotsure and kuichigai","Masame-mixed itame with shirake","Suō attribution: a Wakimono with Yamato roots"],
  "vs":"Yamato main schools are crisper and stronger in masame. Mihara is similar but more consistently itame with a tighter suguha.",
  "mem":"Kiyotsuna, Kiyonaga, Kiyozane"},
 {"id":"mizuta","n":"Mizuta","jp":"水田","den":"Soshu","prov":"Bitchū","per":"ML SH",
  "yrs":"c. 1550 – 1700",
  "f":"p_wide:2 p_thick:2 k_chu:1 k_o:1 t_katana:2 s_keicho:2 j_itame:2 j_oitame:2 j_masame:1 j_hadatatsu:2 j_jinie:2 h_notare:2 h_gunomemidare:2 h_omidare:1 a_nie:3 a_ara:2 a_muranie:2 a_sunagashi:2 a_kinsuji:1 b_midarekomi:2 b_kaerifukai:1 n_kurijiri:1 n_kattesagari:1",
  "x":"a_nioi h_choji u_midare h_suguha",
  "hist":"Smiths of Mizuta village in Bitchū, many of them named Kunishige. They peaked from the late Muromachi into the early Edo period. They are known for strong, heavy, practical blades in a rough Sōshū manner. Ōyogo Kunishige is ranked yoki-wazamono in the Kaihō Kenshaku.",
  "sugata":"Wide, thick, often ō-kissaki or long chū-kissaki; Keichō-style shapes.",
  "jigane":"Large itame with masame, visible and somewhat rough, with ji-nie.",
  "hamon":"Notare and gunome-midare in strong, sometimes coarse nie with sunagashi and mura-nie.",
  "boshi":"Midare-komi with a deep return.",
  "nakago":"Kurijiri; katte-sagari yasurime.",
  "mei":"「備中国住水田国重」 and variants, often naming Ōyogo, Tamenosuke and other generations.",
  "pts":["Heavy Sōshū-style blades from Bitchū","Coarse nie and sunagashi","Kunishige mei"],
  "vs":"Dōtanuki is plainer and more Yamato. Early shintō Kyō work (Horikawa) has a finer, more controlled nie.",
  "mem":"Ōyogo Kunishige, Mizuta Kunishige, Tamenosuke Kunishige"},
 {"id":"kishu","n":"Kishū shintō","jp":"紀州新刀","den":"Yamato","prov":"Kii","per":"SH",
  "yrs":"c. 1615 – 1700",
  "f":"t_katana:2 s_keicho:1 s_kanbun:1 p_thick:1 j_masame:2 j_itamasa:2 j_jinie:2 j_chikei:1 h_suguha:2 h_notare:2 h_gunome:1 a_nie:3 a_hotsure:2 a_sunagashi:2 a_kinsuji:2 a_uchinoke:1 b_komaru:2 b_hakikake:2 n_kurijiri:1 n_sujikai:1",
  "x":"a_nioi h_choji u_midare",
  "hist":"Kii (Wakayama) under the Tokugawa branch house. The central figure is Nanki Shigekuni, Monju Shigekuni, who claimed Tegai descent. He came from Suruga with Tokugawa Yorinobu and set the Yamato-Sōshū house style, which his line carried on for generations.",
  "sugata":"Keichō to Kanbun shapes; solid and well balanced.",
  "jigane":"Itame with strong masame along the shinogi-ji and ha, rich ji-nie and chikei.",
  "hamon":"Suguha or notare in deep nie with hotsure, sunagashi and kinsuji; some Gō-style midare.",
  "boshi":"Ko-maru with hakikake.",
  "nakago":"Kurijiri; sujikai yasurime.",
  "mei":"「於南紀重国造之」 and 「紀州住文殊重国」.",
  "pts":["Yamato masame with Sōshū nie","Hotsure and kinsuji","Nanki mei"],
  "vs":"Hōshō is pure masame and older. Hizen suguha is calmer with konuka-hada.",
  "mem":"Nanki Shigekuni (1st and 2nd)"},
]

A = [
# --- Heian / Kamakura: Kokuhō smiths and their schools ---
["sanetsune","Ko-Bizen Sanetsune","古備前真恒","kobizen","H KE","c. 1150–1190","t_tachi:3","Maker of the Kunōzan Tōshōgū tachi (Kokuhō)."],
["takahira_kobizen","Ko-Bizen Takahira","古備前高平","kobizen","H KE","c. 1150–1190","","Counted with Kanehira and Sukehira as the 'Sanpira' of Ko-Bizen."],
["yoshikane_kobizen","Ko-Bizen Yoshikane","古備前吉包","kobizen","KE","c. 1190–1210","","Ko-Bizen smith; one of the earliest uses of the Yoshi- prefix in Bizen."],
["sukekane_kokuho","Ko-Bizen Sukekane","古備前助包","kobizen","H KE","c. 1160–1200","t_tachi:3","Ko-Bizen smith with a Kokuhō tachi. Some lists merge or confuse him with Sukekane of the Ichimonji line."],
["yasuie_hoki","Ko-Hōki Yasuie","古伯耆安家","kohoki","H","c. 1000–1050","","Said to be in Yasutsuna's line; a Kokuhō tachi survives."],
["masatsune_aoe","Ko-Aoe Masatsune","古青江正恒","koaoe","KE","c. 1190–1220","","Bitchū Masatsune, a Go-Toba goban-kaji, distinct from Ko-Bizen Masatsune. A Kokuhō tachi survives."],
["moritoshi_aoe","Ko-Aoe Moritoshi","古青江守利","koaoe","KE","c. 1200–1230","","Ko-Aoe smith with a Kokuhō tachi."],
["nobuyoshi_ryumon","Ryūmon Nobuyoshi","龍門延吉","senjuin","KL","c. 1290–1320","","Yamato smith of Ryūmon, associated with Senjuin. Maker of a Kokuhō tachi."],
["nagayoshi_senjuin","Senjuin Nagayoshi","千手院長吉","senjuin","KM KL","c. 1250–1300","","Senjuin smith with a Kokuhō naginata/tachi to his name."],
["sadayoshi_aya","Ayanokōji Sadayoshi","綾小路定吉","ayanokoji","KM","c. 1260–1290","","Ayanokōji smith after Sadatoshi; ko-midare and ko-chōji in ko-nie."],
["kuninaga_rai","Nakajima Rai Kuninaga","中島来国長","rai","NB","c. 1330–1370","","Rai Kunitoshi pupil who moved to Nakajima in Settsu."],
["yoshiie_ichi","Ichimonji Yoshiie","一文字吉家","fukuoka","KE","c. 1200–1230","","Early Fukuoka Ichimonji smith; ko-midare with ko-chōji."],
["muneyoshi_ichi","Ichimonji Muneyoshi","一文字宗吉","fukuoka","KE","c. 1210–1230","","Go-Toba goban-kaji tradition; Norimune's line."],
["yoshikane_ichi","Ichimonji Yoshikane","一文字吉包","fukuoka","KE KM","c. 1210–1250","","Fukuoka Ichimonji smith."],
["nobufusa_ichi","Ichimonji Nobufusa","一文字信房","fukuoka","KE","c. 1200–1230","","Listed among the Go-Toba goban-kaji; Kokuhō-designated work."],
["sukenari_ichi","Ichimonji Sukenari","一文字助成","fukuoka","KE","c. 1200–1230","","Go-Toba goban-kaji tradition."],
["kunimune","Bizen Saburō Kunimune","備前三郎国宗","osafune","KM","c. 1250–1280","t_tachi:3 h_choji:3","Said to have gone to Kamakura and taught there, so a Sōshū forerunner. Kokuhō tachi at Terukuni Jinja."],
["sanemitsu","Osafune Sanemitsu","長船真光","osafune","KL","c. 1290–1320","","Osafune smith with a Kokuhō tachi."],
["kanemitsu_kokuho","Osafune Kagemasa","長船景政","osafune","KL","c. 1310–1330","","Shinzaburō Kagemasa; Kokuhō tachi. Kagemitsu's line."],
["tomomitsu_kokuho","Osafune Tomomitsu","長船倫光","soden","NB","c. 1360–1380","","Nanbokuchō Osafune smith with a Kokuhō tachi; Kanemitsu school."],
["yukihiro_sa","Sa Yukihiro","左行弘","sa","NB","c. 1350–1370","","Ō-Sa pupil; a Kokuhō tantō survives."],
["yoshihiro_sa","Sa Yoshihiro","左吉弘","sa","NB","c. 1350–1380","","Ō-Sa school."],
["sadayoshi_sa","Sa Sadayoshi","左貞吉","sa","NB","c. 1340–1370","","Ō-Sa school; tantō in Sōshū manner."],
["naotsuna","Sekishū Naotsuna","石州直綱","soshu","NB","c. 1340–1360","t_tachi:2","Iwami smith counted among Masamune's Juttetsu."],
["kinju","Kinjū","金重","shizu","NB","c. 1340–1360","","Traditionally a Masamune pupil and founder of Seki smithing in Mino; one of the Juttetsu."],
["kunimitsu_uda","Uda Kunimitsu","宇多国光","uda","NB","c. 1350–1380","","Uda school of Etchū."],
["kunitsugu_uda","Uda Kunitsugu","宇多国次","uda","NB MO","c. 1380–1420","","Uda school of Etchū."],
["hoju","Hōju","宝寿","mogusa","KM KL NB","c. 1250–1380","","Name used by an Ōshū (Mutsu) line from the Kamakura to the Nanbokuchō periods. Archaic Yamato-like work with masame and nie."],
["kiyotsuna_nio","Niō Kiyotsuna","二王清綱","nio","KL NB","c. 1300–1340","","Founder of the Niō school of Suō."],
["kiyonaga_nio","Niō Kiyonaga","二王清永","nio","NB MO","c. 1360–1420","","Niō school of Suō."],
["kiyozane_nio","Niō Kiyozane","二王清実","nio","ML SH","c. 1550–1620","",W_W+" in the Kaihō Kenshaku; late Niō smith."],

# --- Masamune's Juttetsu / Sōshū ---
["tsunaie_soshu","Sōshū Tsunaie","相州綱家","suesoma","ML","c. 1550–1580","","Sue-Sōshū smith; Kaihō Kenshaku wazamono (mixed rank)."],
["hirotsugu_soshu","Sōshū Hirotsugu","相州広次","suesoma","MO ML","c. 1440–1500","","Sue-Sōshū smith; hitatsura and Sōshū tantō."],

# --- Bizen ---
["munemitsu_sakyo","Sakyōnoshin Munemitsu","左京進宗光","suebizen","ML","c. 1470–1500","",W_Y+"; Sue-Bizen, Katsumitsu's brother."],
["arimitsu","Osafune Arimitsu","長船在光","suebizen","MO ML","c. 1450–1490","","Sue-Bizen smith; Kaihō Kenshaku wazamono (mixed rank)."],
["sukemitsu_sue","Osafune Sukemitsu","長船祐光","oei","MO","c. 1440–1470","",W_Y+"; Eikyō–Kakitsu period Osafune."],
["tadamitsu_y","Osafune Tadamitsu (Hikobei)","長船忠光","suebizen","ML","c. 1490–1530","",W_Y+"; Sue-Bizen."],
["norimitsu_y","Osafune Norimitsu","長船則光","oei","MO","c. 1440–1470","",W_Y+"; Eikyō Norimitsu line."],
["norimitsu_sukeemon","Sukeemon Norimitsu","助右衛門則光","suebizen","ML","c. 1500–1530","",W_Y+"; Sue-Bizen."],
["norimitsu_ho","Osafune Norimitsu (法光)","長船法光","oei","MO","c. 1450–1480","",W_Y+"; written with 法, distinct from 則光."],
["hidesuke","Osafune Hidesuke","長船秀助","suebizen","ML","c. 1490–1520","",W_Y+"; Sue-Bizen."],
["sukesada_toshiro","Tōshirō Sukesada","藤四郎祐定","suebizen","ML","c. 1520–1550","",W_O+"; Sue-Bizen Sukesada."],
["sukesada_shichibei","Shichibei Sukesada","七兵衛祐定","suebizen","ML SH","c. 1570–1600","","Sue-Bizen; Kaihō Kenshaku wazamono (mixed rank)."],
["harumitsu_juro","Jūrōzaemon Harumitsu","十郎左衛門春光","suebizen","ML","c. 1540–1570","",W_W+"; Sue-Bizen."],
["hisamitsu","Osafune Hisamitsu","長船久光","suebizen","ML","c. 1500–1530","","Sue-Bizen; Kaihō Kenshaku wazamono (mixed rank)."],
["yoshimitsu_ga","Osafune Yoshimitsu (賀光)","長船賀光","suebizen","ML","c. 1500–1540","","Sue-Bizen; Kaihō Kenshaku wazamono (mixed rank)."],
["tsuneie_sue","Osafune Tsuneie","長船経家","suebizen","ML","c. 1490–1530","","Sue-Bizen; Kaihō Kenshaku wazamono (mixed rank)."],
["iesuke2","Osafune Iesuke (2nd)","長船家助 (二代)","oei","MO","c. 1440–1470","",W_Y+"."],
["morikage_omiya2","Ōmiya Morikage","大宮盛景","omiya","NB MO","c. 1370–1400","",W_Y+"; Ōmiya school of Bizen."],
["tamenori_yoshii","Yoshii Tamenori","吉井為則","yoshii","MO","c. 1400–1450","","Yoshii school; gunome in a row with ko-nie."],
["ujinori_yoshii","Yoshii Ujinori","吉井氏則","yoshii","NB MO","c. 1370–1420","","Yoshii school; later moved to Izumo per tradition."],
["hidemitsu2","Osafune Hidemitsu (2nd)","長船秀光 (二代)","kozori","NB MO","c. 1380–1400","",W_SJ+" in the Kaihō Kenshaku; the Ōei-era Hidemitsu."],
["motoshige_sj","Osafune Motoshige","長船元重","soden","KL NB","c. 1320–1350","",W_SJ+"; distinctive upright gunome mixing with suguha and a long reign."],

# --- Yamato ---
["kanesada_tegai","Tegai Kanesada","手掻包定","tegai","NB MO","c. 1360–1420","","Tegai smith; Kaihō Kenshaku wazamono (mixed rank)."],
["kanesada_kawachi","Kawachi no Kami Kanesada","河内守包定","tegai","SH","c. 1660–1690","","Shintō descendant of the Tegai name; Kaihō Kenshaku wazamono (mixed rank)."],
["shigekuni","Nanki Shigekuni","南紀重国","kishu","SH","c. 1610–1640","t_katana:2 j_masame:3 a_nie:3 a_kinsuji:2",W_Y+". Came with Tokugawa Yorinobu from Suruga to Kii; Yamato-Sōshū house style."],
["shigekuni2","Nanki Shigekuni (2nd)","南紀重国 (二代)","kishu","SH","c. 1640–1680","","Kaihō Kenshaku wazamono (mixed rank)."],
["kunishige_oyogo","Ōyogo Kunishige","大与五国重","mizuta","ML SH","c. 1590–1630","",W_Y+"; the best-known Mizuta smith."],
["kunishige_mizuta","Mizuta Kunishige","水田国重","mizuta","ML SH","c. 1570–1620","","Generic name for the Mizuta Kunishige line of Bitchū."],
["tamenosuke_mizuta","Tamenosuke Kunishige","為助国重","mizuta","SH","c. 1610–1650","","Mizuta smith in the Kunishige line."],

# --- Mino ---
["kanekuni_seki","Seki Kanekuni","関兼国","sueseki","MO ML","c. 1460–1530","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanesada_hachiya","Hachiya Kanesada","蜂屋兼貞","sueseki","ML","c. 1500–1540","","Hachiya branch of Seki; Kaihō Kenshaku wazamono (mixed rank)."],
["kanenori_seki","Seki Kanenori","関兼則","sueseki","ML","c. 1500–1560","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanetatsu","Seki Kanetatsu","関兼辰","sueseki","ML","c. 1520–1560","","Kaihō Kenshaku wazamono (mixed rank)."],
["kaneoto","Seki Kaneoto","関兼音","sueseki","ML","c. 1520–1560","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanemichi_seki","Seki Kanemichi","関兼道","sueseki","ML","c. 1560–1590","","Father of the four Mishina brothers who went to Kyōto; Kaihō Kenshaku wazamono (mixed rank)."],
["jumyo","Seki Jumyō","関寿命","sueseki","ML SH","c. 1530–1600","","Long line whose name ('long life') made its blades favoured gifts; Kaihō Kenshaku wazamono (mixed rank)."],
["nagatoshi_seki","Seki Nagatoshi","関長俊","sueseki","ML","c. 1530–1570","","Kaihō Kenshaku wazamono (mixed rank)."],
["masatoshi_sakakura","Sakakura Masatoshi","坂倉正利","sueseki","ML","c. 1530–1580","",W_Y+"; Sakakura group of Seki."],
["kanefusa_seki","Seki Kanefusa","関兼房","sueseki","ML","c. 1530–1570","",W_Y+"; Kanefusa-midare with rounded gunome."],
["kanetsune_y","Seki Kanetsune","関兼常","sueseki","ML","c. 1530–1570","",W_Y+"."],
["kanesada3","Kanesada (3rd)","兼定 (三代)","sueseki","ML","c. 1530–1560","",W_Y+"; successor to No-Sada."],
["kanemoto_seiseki","Seiseki Kanemoto","清関兼元","sueseki","MO","c. 1480–1510","",W_SJ+"; first Kanemoto."],
["kaneaki_takatenjin","Takatenjin Kaneaki","高天神兼明","sueseki","ML","c. 1550–1590","",W_O+"; Tōtōmi smith in the Mino tradition."],
["kuninaga_akasaka","Akasaka Senjuin Kuninaga","赤坂千手院国長","sueseki","MO ML","c. 1470–1530","","Mino Akasaka branch claiming Yamato Senjuin descent; Kaihō Kenshaku wazamono (mixed rank)."],
["hironaga_senjuin","Senjuin Hironaga","千手院広長","sueseki","ML","c. 1500–1540","","Akasaka Senjuin of Mino; Kaihō Kenshaku wazamono (mixed rank)."],
["morikuni_senjuin","Senjuin Morikuni","千手院盛国","sueseki","ML","c. 1500–1550","",W_W+"; Akasaka Senjuin of Mino."],
["ujifusa_wakasa","Wakasa no Kami Ujifusa","若狭守氏房","sueseki","ML","c. 1560–1590","",W_Y+"; Seki, later in Owari's orbit."],

# --- Hokuriku ---
["kanenori_kashu","Kashū Kanenori","加州兼則","kaga","ML","c. 1570–1600","",W_O+"; Kaga smith of Mino descent."],
["katsuie_kashu","Kashū Katsuie","加州勝家","kaga","ML SH","c. 1570–1620","",W_W+"; Kaga."],
["ieyoshi_kashu","Kashū Ieyoshi","加州家吉","kaga","ML SH","c. 1580–1620","","Kaga; Kaihō Kenshaku wazamono (mixed rank)."],
["ietada_kashu","Kashū Ietada","加州家忠","kaga","ML SH","c. 1590–1630","","Kaga; Kaihō Kenshaku wazamono (mixed rank)."],
["kanemaki","Komatsu Kanemaki","小松兼巻","kaga","SH","c. 1620–1660","","Komatsu, Kaga; Kaihō Kenshaku wazamono (mixed rank)."],
["takahira_kaga","Etchū no Kami Takahira","越中守高平","kaga","SH","c. 1650–1680","","Kaga Kanewaka's line; Kaihō Kenshaku wazamono (mixed rank)."],
["kiyomitsu_harima","Harima Daijō Kiyomitsu","播磨大掾清光","kaga","SH","c. 1650–1680","",W_W+"; Kaga Kiyomitsu line."],
["kiyomitsu_gorozaemon_k","Gorozaemon Kiyomitsu","五郎左衛門清光","kaga","ML","c. 1550–1580","",W_W+"; Kaga Kiyomitsu, the 'beggar Kiyomitsu' line."],
["kiyomitsu_katsubei","Katsubei Kiyomitsu","勝兵衛清光","kaga","ML SH","c. 1580–1620","",W_W+"; Kaga."],
["yukimitsu_fuji","Fujishima Yukimitsu","藤島行光","fujishima","MO ML","c. 1460–1520","","Kaga; Kaihō Kenshaku wazamono (mixed rank)."],
["tomoshige_o","Fujishima Tomoshige","藤島友重","fujishima","MO","c. 1430–1470","",W_O+"; the ranked Tomoshige generation."],
["yoshiie_darani","Darani Yoshiie","陀羅尼吉家","kaga","ML","c. 1530–1570","","Darani group of Kaga; Kaihō Kenshaku wazamono (mixed rank)."],
["katsukuni_iyo","Iyo Daijō Katsukuni","伊予大掾勝国","kaga","SH","c. 1640–1670","",W_O+"; Kaga, Darani line."],

# --- Ōmi / Kyōto shintō ---
["hisamichi","Ōmi no Kami Hisamichi","近江守久道","mishina","SH","c. 1660–1700","",W_Y+"; Kyō Mishina line."],
["hisamichi_kinshiro","Kinshirō Hisamichi","金四郎久道","mishina","SH","c. 1700–1730","",W_W+"; Hisamichi line."],
["kinmichi_izumi","Izumi no Kami Kinmichi","和泉守金道","mishina","SH","c. 1650–1690","",W_W+"; Mishina, the 'Kinmichi' sword-licensing house."],
["kunikiyo_yamashiro","Yamashiro no Kami Kunikiyo","山城守国清","horikawa","SH","c. 1620–1660","",W_W+"; Horikawa pupil who worked in Echizen for the Matsudaira."],
["kunitsuna_sagami","Sagami no Kami Kunitsuna","相模守国綱","horikawa","SH","c. 1630–1670","",W_W+"."],
["masatoshi_etchu_w","Ōmi Daijō Tadahiro (2nd)","近江大掾忠広","hizen","SH","c. 1630–1693","",W_O+"; second Hizen generation (already listed as Tadahiro); kept for the rank."],
["yoshikado","Musashi no Kami Yoshikado","武蔵守吉門","mishina","SH","c. 1650–1690","",W_Y+"."],
["yoshimichi_kyo2","Kyō Yoshimichi (2nd)","京吉道 (二代)","mishina","SH","c. 1660–1700","",W_Y+"; sudare-ba line of Tanba no Kami Yoshimichi."],
["yoshimichi_osaka2","Osaka Yoshimichi (2nd)","大阪吉道 (二代)","osaka","SH","c. 1660–1700","",W_Y+"; Osaka branch of the Tanba Yoshimichi line."],
["masanori_yamato","Yamato Daijō Masanori","大和大掾正則","mishina","SH","c. 1600–1640","",W_Y+"; Kyōto Sanjō Yoshinori line."],
["umetada_shigeyoshi_w","Umetada Shigeyoshi","埋忠重義","umetada","SH","c. 1630–1660","",W_W+"; entry duplicates Umetada Shigeyoshi for the rank."],
["sadashige_tsushima","Tsushima no Kami Sadashige","対馬守貞重","osaka","SH","c. 1660–1690","",W_O+"."],
["tsunemitsu_tsushima","Tsushima no Kami Tsunemitsu","対馬守常光","osaka","SH","c. 1670–1700","",W_Y+"."],
["naomichi_tango","Tango no Kami Naomichi","丹後守直道","mishina","SH","c. 1650–1690","",W_Y+"; Mishina line."],
["daido","Shinano no Kami Daidō","信濃守大道","mishina","ML SH","c. 1570–1600","","Seki smith, father of the Mishina brothers, who received a title from the court."],

# --- Osaka shintō ---
["kuniyasu_higo","Higo no Kami Kuniyasu","肥後守国康","osaka","SH","c. 1640–1680","",W_O+"; Osaka, Kunisada school."],
["kunishige_kishinmaru","Kishinmaru Kunishige","鬼神丸国重","osaka","SH","c. 1660–1690","",W_W+"; Ikeda, Settsu."],
["sukenobu_dewa","Dewa no Kami Sukenobu","出羽守助信","osaka","SH","c. 1670–1700","",W_W+"; Settsu."],
["sukenao_tsuda","Tsuda Ōmi no Kami Sukenao","津田近江守助直","osaka","SH","c. 1670–1700","",W_Y+"; Sukehiro's pupil and brother-in-law; tōran-midare."],
["yasuhiro_bitchu","Bitchū no Kami Yasuhiro","備中守康広","osaka","SH","c. 1660–1700","",W_Y+"; Osaka Ishidō line."],
["yasunaga_kawachi","Kawachi no Kami Yasunaga","河内守康永","osaka","SH","c. 1660–1690","",W_W+"; Osaka."],
["motoyuki_kawachi","Kawachi no Kami Motoyuki","河内守本行","osaka","SH","c. 1660–1700","",W_W+"; Osaka, also signed Matsuba Motoyuki."],
["hiromasa_wakasa","Wakasa no Kami Hiromasa","若狭守広政","osaka","SH","c. 1660–1690","",W_W+"; Osaka."],
["sukenobu_settsu","Settsu Sukenobu","摂州助信","osaka","SH","c. 1670–1700","","Osaka; Sukehiro school."],
["sukehiro_maru","Tsuda Sukehiro (maru-mei)","丸津田助広","osaka","SH","c. 1674–1682","",W_W+"; Sukehiro's later round-script (maru) signature period, when he made his finest tōran-midare."],
["sukehiro_soboro_w","Soboro Sukehiro","ソボロ助広","osaka","SH","c. 1635–1663","",W_SJ+" in the 1805 reprint; first Sukehiro."],
["suketaka_sesshu","Sesshū Suketaka","摂州助高","osaka","SH","c. 1670–1700","",W_W+"; Settsu."],
["tadatsuna1","Ōmi no Kami Tadatsuna (1st)","一竿子忠綱 (初代)","osaka","SH","c. 1660–1690","",W_Y+"; father of Ikkanshi."],
["tadayuki1","Settsu no Kami Tadayuki (1st)","摂津守忠行 (初代)","osaka","SH","c. 1650–1680","",W_Y+"; Osaka."],
["tadamichi_echigo","Echigo no Kami Tadamichi","越後守忠道","osaka","SH","c. 1660–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanesada_echigo2","Echigo no Kami Kanesada (2nd)","越後守包貞 (二代)","osaka","SH","c. 1670–1700","",W_O+"; Terukane's successor."],
["kunimitsu_sesshu","Sesshū Kunimitsu","摂州国光","osaka","SH","c. 1650–1680","",W_W+"; Osaka."],
["nagashige_settsu","Settsu no Kami Nagashige","摂津守永重","osaka","SH","c. 1660–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["sukesada_izumi","Izumi no Kami Sukesada","泉守祐定","osaka","SH","c. 1660–1690","","Osaka Bizen-den smith. Attribution is tentative."],
["sadatsugu_iga","Iga no Kami Sadatsugu","伊賀守定次","osaka","SH","c. 1650–1680","",W_Y+"."],
["kunisuke_naka_w","Kawachi no Kami Kunisuke (Naka)","河内守国助 (中)","osaka","SH","c. 1660–1690","",W_W+"; kobushi-gata chōji. Duplicate entry for the rank."],
["suketaka_ozaki","Ozaki Suketaka","尾崎助隆","osaka","SS","c. 1790–1815","h_toranba:3 a_nie:3 s_shinshinto:2","Osaka shinshintō, a leading revivalist of Sukehiro's tōran-midare."],

# --- Edo shintō ---
["okinao","Nagasone Okinao","長曽祢興直","edo","SH","c. 1670–1690","","Kotetsu's pupil."],
["kunimasa_hojoji","Hōjōji Kunimasa","法城寺国正","edo","SH","c. 1650–1680","","Edo Hōjōji school."],
["sadakuni_hojoji","Hōjōji Sadakuni","法城寺貞国","edo","SH","c. 1650–1690","","Edo Hōjōji school."],
["kuniyoshi_hojoji","Hōjōji Kuniyoshi","法城寺国吉","edo","SH","c. 1650–1690","","Edo Hōjōji; Kaihō Kenshaku wazamono (mixed rank)."],
["kaneshige_izumi","Izumi no Kami Kaneshige","和泉守兼重","edo","SH","c. 1620–1660","","Tōdō retainer in Edo, father of Kazusa no Suke Kaneshige; sometimes named as Kotetsu's teacher."],
["kanenaka_musashi","Musashi no Kami Kanenaka","武蔵守兼中","edo","SH","c. 1650–1680","",W_W+"."],
["tomotsune_musashi","Musashi no Kami Tomotsune","武蔵守友常","edo","SH","c. 1650–1680","",W_W+"."],
["sadanori_suzuki","Suzuki Sadanori","鈴木貞則","edo","SH","c. 1650–1690","",W_W+"."],
["kaboku","Ōmura Kaboku","大村加卜","edo","SH","c. 1670–1700","","Physician-smith in Edo who wrote the sword treatise Kenkō Hiden-shi."],
["yasutsugu2","Echizen Yasutsugu (2nd)","越前康継 (二代)","shimosaka","SH","c. 1620–1650","",W_Y+"; Yasutsugu line, aoi-mon on the nakago."],
["yasutsugu3","Echizen Yasutsugu (3rd)","越前康継 (三代)","shimosaka","SH","c. 1650–1680","","Edo branch of the Yasutsugu line."],
["kanenori_echizen","Echizen Kanenori","越前兼則","shimosaka","SH","c. 1600–1640","",W_Y+"; Mino-descended Echizen smith."],
["kanetane_echizen","Echizen Kanetane","越前兼植","shimosaka","SH","c. 1650–1680","",W_Y+"."],
["shigetaka_harima","Harima Daijō Shigetaka","播磨大掾重高","shimosaka","SH","c. 1630–1670","",W_W+"; Echizen Shimosaka."],
["tsuguhiro_shimosaka","Shimosaka Tsuguhiro","下阪継広","shimosaka","SH","c. 1650–1680","",W_W+"; Echizen."],
["tametoshi_shimosaka","Shimosaka Tametoshi","下阪為利","shimosaka","SH","c. 1650–1690","","Echizen; Kaihō Kenshaku wazamono (mixed rank)."],
["munemichi_kazusa","Kazusa Daijō Munemichi","上総大掾宗道","shimosaka","SH","c. 1640–1680","",W_W+"; Shimosaka line."],
["ujishige_tegarayama","Tegarayama Ujishige","手柄山氏重","shitahara","SH","c. 1650–1690","",W_W+"; Harima Himeji. Later Tegarayama Masashige of the shinshintō is a descendant."],

# --- Northern shintō ---
["nagamichi","Miyoshi Nagamichi","三善長道","aizu","SH","c. 1650–1685","t_katana:2 a_nie:2",W_SJ+"; 'Aizu Kotetsu', the Aizu domain's leading shintō smith."],
["masanaga_oshu","Ōshū Masanaga","奥州政長","aizu","SH","c. 1640–1680","",W_Y+"; Aizu."],
["kanetomo_aizu","Aizu Kanetomo","会津兼友","aizu","SH","c. 1650–1690","",W_W+"; Aizu."],
["kunisada_aizu","Aizu Kunisada","会津国貞","aizu","SH","c. 1650–1690","",W_W+"."],
["kunikane_yamashiro","Yamashiro no Kami Kunikane","山城守国包","sendai","SH","c. 1650–1680","",W_Y+"; second Sendai Kunikane."],

# --- Western shintō ---
["masanaga_bitchu","Bitchū Daijō Masanaga","備中大掾正永","mizuta","SH","c. 1660–1700","",W_W+"."],
["korekazu_ishido1","Musashi Daijō Korekazu (1st)","武蔵大掾是一 (初代)","ishido","SH","c. 1650–1680","",W_Y+"; Edo Ishidō."],
["morihisa_toren","Tōren Morihisa","東連守久","ishido","SH","c. 1650–1690","",W_W+"; Ishidō line."],
["hirotaka_hoki","Hōki no Kami Hirotaka","伯耆守汎隆","kohoki","SH","c. 1640–1680","",W_W+"; shintō of Hōki, not Ko-Hōki; filed here for province."],
["yoshikuni_tosa","Jōshū Yoshikuni","上野守吉国","tosa","SH","c. 1670–1710","s_kanbun:1 h_toranba:2",W_W+"; Tosa, trained in Osaka."],
["yoshiyuki_mutsu","Mutsu no Kami Yoshiyuki","陸奥守吉行","tosa","SH","c. 1670–1710","",W_W+"; Tosa shintō; Sakamoto Ryōma's sword is attributed to him."],
["yoshikuni_onizuka","Onizuka Yoshikuni","鬼塚吉国","tosa","SH","c. 1680–1720","",W_W+"; Tosa."],
["hirotaka_aki","Aki Hirotaka","安芸広隆","mihara","SH","c. 1650–1690","","Hiroshima; Kaihō Kenshaku wazamono (mixed rank)."],
["masaie4","Mihara Masaie (4th)","三原正家 (四代)","mihara","MO","c. 1394–1428","",W_SJ+"; the Ōei-era Masaie."],
["masachika_mihara","Mihara Masachika","三原正近","mihara","MO ML","c. 1450–1550","","Kaihō Kenshaku wazamono (mixed rank)."],
["shigeyoshi_nami","Naminohira Shigeyoshi","波平重吉","naminohira","ML SH","c. 1550–1620","","Kaihō Kenshaku wazamono (mixed rank)."],
["hiroyasu_nami","Naminohira Hiroyasu","波平寛安","naminohira","SH","c. 1620–1660","","Kaihō Kenshaku wazamono (mixed rank)."],
["kunihira_satsuma","Satsuma Kunihira","薩摩国平","satsuma","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kunitomi_nisshu","Nisshū Kunitomi","日州国富","satsuma","ML SH","c. 1580–1620","","Hyūga; Kaihō Kenshaku wazamono (mixed rank)."],
["yukinaga_takada","Takada Yukinaga","高田行長","takada","ML SH","c. 1560–1620","",W_Y+"; Bungo Takada."],
["shigeyuki_takada","Takada Shigeyuki","高田重行","takada","SH","c. 1620–1660","",W_W+"."],
["teruyuki_takada","Takada Teruyuki","高田輝行","takada","SH","c. 1620–1660","","Kaihō Kenshaku wazamono (mixed rank)."],
["muneyuki_takada","Takada Muneyuki (統行)","高田統行","takada","ML SH","c. 1580–1620","",W_W+"."],
["masatomo_bungo","Bungo no Kami Masatomo","豊後守正全","takada","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank). His province is uncertain."],
["teruhiro_higo","Higo no Kami Teruhiro","肥後守輝広","umetada","SH","c. 1600–1630","",W_W+"; Umetada pupil who served Fukushima Masanori, later in Hiroshima."],
["kunihira_kawashima","Kawashima Kunihira","川島国平","satsuma","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["masateru_mutsu","Mutsu no Kami Terumasa","陸奥守輝政","horikawa","SH","c. 1640–1680","","Kaihō Kenshaku wazamono (mixed rank)."],
["tadakuni_inaba","Shinano Daijō Tadakuni","信濃大掾忠国","horikawa","SH","c. 1640–1680","",W_W+"; Inaba and Kyōto (Heianjō)."],
["tadashige_mutsu","Mutsu Tadashige","陸奥忠重","horikawa","SH","c. 1650–1690","",W_Y+"."],
["toshinaga_mutsu","Mutsu no Kami Toshinaga","陸奥守歳長","horikawa","SH","c. 1660–1690","",W_W+"."],
["yoshitake_izumo","Izumo Daijō Yoshitake","出雲大掾吉武","horikawa","SH","c. 1650–1690","",W_W+"; Kyōto, later Edo."],
["yoshimasa_kozuke","Kōzuke no Suke Yoshimasa","上野介吉正","horikawa","SH","c. 1650–1690","",W_W+"."],
["yoshihiro_ise","Ise Daijō Yoshihiro","伊勢大掾吉広","horikawa","SH","c. 1650–1690","",W_Y+"."],
["hidetoki","Yamashiro no Kami Hidetoki","山城守秀辰","horikawa","SH","c. 1660–1700","",W_W+"."],
["nobutaka_hoki2","Hōki no Kami Nobutaka (2nd)","伯耆守信高 (二代)","owari","SH","c. 1650–1690","",W_W+"; Owari."],
["masatsune_sagami2","Sagami no Kami Masatsune (2nd)","相模守政常 (二代)","owari","SH","c. 1640–1680","",W_W+"; Owari, Mino-den."],
["kanesada_kozuke","Kōzuke no Kami Kanesada","上野守兼定","owari","SH","c. 1640–1680","","Kaihō Kenshaku wazamono (mixed rank)."],
["kaneyasu_sagami","Sagami no Kami Kaneyasu","相模守兼安","owari","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanemasa_shimosa","Shimōsa Daijō Kanemasa","下総大掾兼正","owari","SH","c. 1640–1680","","Kaihō Kenshaku wazamono (mixed rank)."],
["muneyoshi_shimosa","Shimōsa Daijō Muneyoshi","下総大掾宗吉","owari","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["michitatsu_wakasa","Wakasa no Kami Michitatsu","若狭守道辰","mishina","SH","c. 1660–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["ichiho_tsushima","Tsushima no Kami Ichiho","対馬守一法","horikawa","SH","c. 1650–1690","",W_W+"."],
["kazumine","Sasaki Kazumine","佐々木一峯","horikawa","SH","c. 1660–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["kanekage_sakushu","Sakushū Kanekage","作州兼景","sueseki","SH","c. 1620–1660","",W_W+"; Mimasaka, Mino-descended."],
["kanekuni_tsutsui","Tsutsui Kanekuni","筒井包国","tegai","SH","c. 1660–1700","",W_W+"; Osaka, Yamato-descended, father of Kiju."],
["kiju","Tsutsui Kiju","筒井紀充","tegai","SH","c. 1690–1720","",W_W+"; Kanekuni's son."],
["kiyohira_hachiman","Hachimanyama Kiyohira","八幡山清平","kaga","SH","c. 1650–1690","",W_W+"."],
["kunimichi_dewa","Dewa Daijō Kunimichi","出羽大掾国路","horikawa","SH","c. 1610–1650","",W_W+"; Horikawa pupil (duplicate entry for the rank)."],
["kunitsugu_yamashiro","Yamashiro Daijō Kunitsugu","山城大掾国次","horikawa","SH","c. 1620–1650","",W_Y+"."],
["kuniyoshi_takai","Takai Kuniyoshi","高井国義","osaka","SH","c. 1660–1700","",W_W+"."],
["kunitake_sugawara","Sugawara Kunitake","菅原国武","horikawa","SH","c. 1650–1690","",W_W+"."],
["sadahiro_kaga","Kaga no Kami Sadahiro","加賀守貞広","osaka","SH","c. 1660–1690","",W_W+"."],
["sadayuki_yamato","Yamato Daijō Sadayuki","大和大掾貞行","horikawa","SH","c. 1650–1690","",W_W+"."],
["sadashige_izumi","Izumi no Kami Sadashige","和泉守貞重","osaka","SH","c. 1660–1690","",W_W+"."],
["shinryo_doi","Doi Shinryō","土肥真了","osaka","SH","c. 1680–1710","",W_W+"."],
["sukeshige_dewa","Dewa no Kami Sukeshige","出羽守助重","osaka","SH","c. 1670–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["sukechika_musashi","Musashi Sukechika","武蔵助鄰","edo","SH","c. 1660–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["takeyasu_mutsu","Mutsu no Kami Tameyasu","陸奥守為康","ishido","SH","c. 1640–1670","","Kaihō Kenshaku wazamono (mixed rank); first Kishū Ishidō Tameyasu."],
["shizumasa_iga","Iga Shizumasa","伊賀鎮政","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["nobuyoshi_takai","Takai Nobuyoshi","高井信吉","osaka","SH","c. 1650–1690","",W_W+"; Osaka."],
["nobuyoshi_echizen","Echizen no Kami Nobuyoshi","越前守信吉","mishina","SH","c. 1660–1700","",W_O+"; Mishina line in Kyōto and Osaka."],
["masakiyo_mondo_o","Mondo no Shō Masakiyo","主水正正清","satsuma","SH","c. 1700–1730","",W_O+" (duplicate entry for the rank)."],
["yasuyo_ichinohira_o","Ichi no Hira Yasuyo","一平安代","satsuma","SH","c. 1700–1730","",W_O+" (duplicate entry for the rank)."],
["moromitsu_y","Yasumitsu (Sakyōnosuke)","左京亮康光","oei","MO","c. 1420–1440","",W_O+" (duplicate entry for the rank)."],
["morimitsu_o","Shūri no Suke Morimitsu","修理亮盛光","oei","MO","c. 1400–1430","",W_O+" (duplicate entry for the rank)."],
["moriyoshi_tsuchiya","Taira Morikata","平盛方","osaka","SH","c. 1660–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["yasuharu_soshu","Sōshū Yasuharu","相州康春","suesoma","ML","c. 1530–1570","","Kaihō Kenshaku wazamono (mixed rank) (duplicate entry for the rank)."],
["yasushige_shitahara1","Shitahara Yasushige (1st)","下原康重 (初代)","shitahara","ML SH","c. 1590–1630","","Kaihō Kenshaku wazamono (mixed rank)."],
["yasuyuki_yamato","Yamato no Kami Yasuyuki","大和守安行","satsuma","SH","c. 1660–1700","","Kaihō Kenshaku wazamono (mixed rank)."],
["yoshinari_harima","Harima no Kami Yoshinari","播摩守吉成","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["yoshikuni_sanjo","Sanjō Yoshikuni","三条義国","mishina","ML SH","c. 1570–1620","","Kaihō Kenshaku wazamono (mixed rank)."],
["kunihisa_kozuke","Kōzuke no Kami Hisakuni","上野守久国","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["hirokane_shinano","Shinano no Kami Hirokane","信濃守弘包","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kuniteru_matsuyama","Matsuyama Kuniteru","松山国輝","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kuniyuki_yamato","Yamato no Kami Kuniyuki","大和守国行","horikawa","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["kunifusa_uda2","Uda Kunifusa","宇多国房","uda","ML","c. 1540–1580","","Kaihō Kenshaku wazamono (mixed rank) (later generation)."],
["masatoshi_ishido","Ishidō Masatoshi","石道正俊","ishido","SH","c. 1650–1690","","Kaihō Kenshaku wazamono (mixed rank)."],
["masatsune_sagami1","Sagami no Kami Masatsune (1st)","相模守政常 (初代)","owari","ML SH","c. 1590–1620","","Kaihō Kenshaku wazamono (mixed rank) (duplicate entry for the rank)."],
["korekazu_unju","Unju Korekazu","運寿是一","ishido","SS","c. 1840–1890","",""],

# --- Shinshintō ---
["naokatsu","Jirōtarō Naokatsu","次郎太郎直勝","suishinshi","SS","c. 1830–1858","","Taikei Naotane's son-in-law and pupil."],
["hamabe_toshinori","Hamabe Toshinori","浜部寿格","suishinshi","SS","c. 1770–1810","h_choji:2","Inaba Bizen-den revivalist who worked before and alongside Suishinshi; his pupils carried the Hamabe name."],
["munehira_koyama","Koyama Munehira","固山宗平","koyama","SS","c. 1830–1860","","Munetsugu's elder brother."],
["tadayoshi_hosokawa","Hosokawa Tadayoshi","細川忠義","hosokawa","SS","c. 1840–1870","","Masayoshi's son."],
["masao_suzuki","Suzuki Masao","鈴木正雄","kiyomaro","SS","c. 1850–1870","","Kiyomaro's pupil; close to his teacher's style."],
["tomotaka","Nankai Tarō Tomotaka","南海太郎朝尊","tosa","SS","c. 1830–1865","","Tosa-born theorist-smith of Kyōto who wrote Shintō Bengi; 'Suishinshi in the East, Tomotaka in the West'."],
["tokurin","Ichige Tokurin","市毛徳鄰","suishinshi","SS","c. 1840–1870","","Mito domain smith."],
["norikatsu","Katsumura Norikatsu","勝村徳勝","hosho","SS","c. 1850–1875","j_masame:3 h_suguha:2 s_shinshinto:2","Mito domain; known for a Yamato Hōshō-style masame revival."],

# --- Gendaitō ---
["akihide_kurihara","Kurihara Akihide (Hikosaburō)","栗原彦三郎 (昭秀)","gendai","GD","1879–1954","","Founder of the Nihontō Tanren Denshūjo in Tokyo, which trained a generation of pre-war smiths."],
["toshihide_horii","Horii Toshihide","堀井俊秀","gendai","GD","1886–1963","","Muroran (Japan Steel Works) smith of the Horii line."],
["masamine","Sumitani Masamine","隅谷正峯","gendai","GD","1921–1998","h_choji:3 u_midare:2","Ningen Kokuhō (1981); Kamakura Bizen-style chōji with utsuri."],
["yoshimitsu_ono","Ōno Yoshimitsu","大野義光","gendai","GD","b. 1948","h_choji:3 h_juka:2","Famed for Ichimonji-style jūka-chōji."],
["kiyohira_miyairi","Miyairi Kiyohira","宮入清平","gendai","GD","1924–1989","","Brother of Miyairi Akihira."],
["sadayoshi_enomoto","Enomoto Sadayoshi","榎本貞吉","gendai","GD","1922–1999","","Gendai smith; Sōshū-den."],
["kuniie_yoshihara","Yoshihara Kuniie","吉原国家","gendai","GD","b. 1945","","Yoshihara Shōji, Yoshindo's brother; the name was also used by their grandfather."],
["yoshihiro_kubo","Kubo Yoshihiro","久保善博","gendai","GD","b. 1967","","Contemporary smith; Sōshū and Bizen work."],
["masahira_fujiyasu","Fujiyasu Masahira","藤安将平","gendai","GD","b. 1946","","Contemporary smith; noted for Kamakura-style work."],
]

EDGES = [
 ["masamune","naotsuna","t"],["masamune","kinju","t"],["samonji","yukihiro_sa","s"],
 ["samonji","yoshihiro_sa","s"],["samonji","sadayoshi_sa","s"],["kunitoshi_rai","kuninaga_rai","s"],
 ["yasutsuna","yasuie_hoki","t"],["kotetsu","okinao","s"],["kiyomaro","masao_suzuki","s"],
 ["naotane","naokatsu","f"],["munetsugu","munehira_koyama","f"],["masayoshi_hosokawa","tadayoshi_hosokawa","f"],
 ["shigekuni","shigekuni2","f"],["kunihiro","kunikiyo_yamashiro","s"],["kunihiro","kunitsugu_yamashiro","s"],
 ["kanesada_shinto","kanesada_aizu","f"],["kanetomo_naoe","kanetomo_aizu","i"],
 ["sukehiro1","sukehiro","f"],["sukehiro","sukenao_tsuda","s"],["sukehiro","suketaka_ozaki","i"],
 ["kanemoto_seiseki","kanemoto","f"],["nosada","kanesada3","f"],["kiyotsuna_nio","kiyonaga_nio","t"],
 ["kunishige_oyogo","tamenosuke_mizuta","t"],["daido","kinmichi","f"],["kanemichi_seki","kinmichi","f"],
 ["yasutsugu1","yasutsugu2","f"],["yasutsugu2","yasutsugu3","f"],["tsunatoshi","korekazu_unju","f"],
 ["kaneshige_izumi","kaneshige","f"],["kunimune","shintogo","t"],["kunimitsu_awa","shintogo","t"],
 ["tadatsuna1","ikkanshi_tadayuki","f"],["kanekuni_tsutsui","kiju","f"],["terukane","kanesada_echigo2","f"],
]


DROP = set("""kanemitsu_kokuho tomomitsu_kokuho masatoshi_etchu_w umetada_shigeyoshi_w sukehiro_soboro_w motoshige_sj
moromitsu_y morimitsu_o masakiyo_mondo_o yasuyo_ichinohira_o kunimichi_dewa kunisuke_naka_w yasuharu_soshu masatsune_sagami1
kanemichi_seki daido masanaga_bitchu masatomo_bungo shizumasa_iga kunitake_sugawara sadayuki_yamato yoshinari_harima
kunihisa_kozuke hirokane_shinano kuniteru_matsuyama kuniyuki_yamato moriyoshi_tsuchiya sukechika_musashi sukeshige_dewa
shinryo_doi sadashige_izumi sadahiro_kaga kuniyoshi_takai ichiho_tsushima kazumine michitatsu_wakasa kaneyasu_sagami
kanesada_kozuke kanemasa_shimosa muneyoshi_shimosa toshinaga_mutsu yoshitake_izumo yoshimasa_kozuke yoshihiro_ise hidetoki
tadashige_mutsu masateru_mutsu tadakuni_inaba kunitsugu_yamashiro sadatsugu_iga nagashige_settsu tadamichi_echigo
sukenobu_settsu sukesada_izumi sadashige_tsushima tsunemitsu_tsushima yoshikado takeyasu_mutsu masatoshi_ishido
yoshikuni_sanjo yasuyuki_yamato kunihira_kawashima kunitomi_nisshu hirotaka_aki kunitsuna_sagami masanori_yamato
nobuyoshi_echizen kiyohira_hachiman kanekage_sakushu kanesada_kawachi tadayuki1 tadatsuna1 kanesada_echigo2
munemichi_kazusa ujishige_tegarayama kunikane_yamashiro korekazu_ishido1 morihisa_toren hirotaka_hoki takahira_kaga
kiyomitsu_gorozaemon_k kiyomitsu_katsubei tomoshige_o katsukuni_iyo kanefusa_seki kanetsune_y kanemoto_seiseki
ujifusa_wakasa sukemitsu_sue tadamitsu_y norimitsu_y iesuke2 morikage_omiya2 kunifusa_uda2 korekazu_unju sukekane_kokuho""".split())
A[:] = [r for r in A if r[0] not in DROP]
EDGES[:] = [e for e in EDGES if e[0] not in DROP and e[1] not in DROP and e != ["kanetomo_naoe","kanetomo_aizu","i"]]
EDGES += [["kanemoto_shodai","kanemoto","f"],["tsunatoshi","korekazu7","f"],["kanemichi","kinmichi","f"]]

# Kaihō Kenshaku ranks for smiths already in the database
RANK = {W_SJ: "kotetsu okimasa kanemoto_shodai kanemoto kunikane tadayoshi1 tadayoshi3 nagayuki sukehiro1 nosada kanemitsu motoshige",
 W_O: "kanewaka kunihiro kuniyasu_horikawa kunisada1 sukesada_yosozaemon sukesada_hikobei sukehiro tadahiro2 terukane nobuyoshi masakiyo morimitsu yasumitsu yasuyo katsukuni",
 W_Y: "kanefusa kanetsune kaneshige kunikane2 korekazu sukenao tadatsuna ikkanshi_tadayuki yasusada morikage sukemitsu_bizen tadamitsu norimitsu_oei ujifusa_seki",
 W_W: "kunimichi kunisuke1 shigeyoshi masatoshi yukihiro_hizen tadakuni masahiro_hizen kiyomitsu_bizen kinmichi nobutaka terushige shinkai masahiro_hojoji",
 "Kaihō Kenshaku wazamono (mixed rank)": "masakuni_dotanuki yasuharu masatsune_owari tameyasu"}

def main():
    sm = json.load(open('data/smiths.json'))
    sc = json.load(open('data/schools.json'))
    feats = {i[0] for g in json.load(open('data/features.json')) for i in g['items']}
    lin = json.load(open('data/lineage.json'))
    have_sc = {s['id'] for s in sc}
    n_sc0 = len(sc)
    for s in NEW_SCHOOLS:
        for code in (s['f'] + ' ' + s['x']).split():
            c = code.split(':')[0]
            assert c in feats, (s['id'], c)
        if s['id'] not in have_sc:
            sc.append(s); have_sc.add(s['id'])
    ids = {r[0] for r in sm}
    jps = {re.sub(r'\s|（.*?）|\(.*?\)', '', r[2]) for r in sm}
    added = skipped = 0
    for r in A:
        assert len(r) == 8, r
        r[7] = r[7].strip()
        assert r[3] in have_sc, r
        for code in r[6].split():
            assert code.split(':')[0] in feats, (r[0], code)
        if r[0] in ids:
            continue
        key = re.sub(r'\s|（.*?）|\(.*?\)', '', r[2])
        if key in jps and 'duplicate' in r[7]:
            skipped += 1; continue  # rank-only duplicates of an existing entry: skip
        sm.append(r); ids.add(r[0]); jps.add(key); added += 1
    byid = {r[0]: r for r in sm}
    for rank, idl in RANK.items():
        for i in idl.split():
            r = byid[i]
            r[7] = re.sub(r'\s*Ō-wazamono;?\s*', ' ', r[7]).strip() if rank == W_SJ else r[7]
            if 'azamono' not in r[7]:
                r[7] = (r[7].rstrip('.') + '. ' if r[7] else '') + rank + ' in the Kaihō Kenshaku.'
    have_e = {tuple(e[:2]) for e in lin['edges']}
    ne = 0
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if tuple(e[:2]) not in have_e:
            lin['edges'].append(e); ne += 1
    C = dict(ensure_ascii=False, separators=(',', ':'))
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in sm) + '\n]\n')
    if len(sc) != n_sc0:  # append new schools without reflowing the hand-formatted file
        txt = open('data/schools.json').read().rstrip()[:-1].rstrip()
        open('data/schools.json', 'w').write(txt + ',\n' + ',\n'.join(json.dumps(x, **C) for x in sc[n_sc0:]) + '\n]\n')
    open('data/lineage.json', 'w').write(json.dumps(lin, **C))
    print(f'smiths +{added} (skipped {skipped} dup) = {len(sm)}; schools = {len(sc)}; edges +{ne} = {len(lin["edges"])}')

if __name__ == '__main__':
    main()
