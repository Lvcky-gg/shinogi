#!/usr/bin/env python3
"""Batch: signed blades on record, official descriptions and Sho-shin notes for thin smith cards.

Sources
- tools/blades.tsv: signed blades from the Agency for Cultural Affairs (Bunka Isan Online) and the
  National Museums (ColBase), read through Japan Search and matched to smiths by name, date, province,
  title and the record's own text. Records that still fitted two smiths were left out or placed by hand
  from their description. A name shared by generations is why some famous blades are missing.
- OFF: paraphrased from the official descriptions of those records (keys bk-…, cb-…).
- MORE: Fred Weissberg's articles on nihonto.com (copyright: facts only), Mabuchi Takashi's paper on Mino
  swords for the Gifu Prefectural Museum (1980), two museum records and Nihonto Club.
- COLE: Robert Cole's Sho-shin charts (keys ss-…). His text is copyright: facts only, reworded and cited.
  His charts are romanised, so only smiths already carded are used, where name, school and dates agree.
Idempotent: run again after editing. Writes data/stories.json, data/lineage.json and two corrected rows in data/smiths.json.
"""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
C = dict(ensure_ascii=False, separators=(',', ':'))
SS = {'yam2': 'Yamato Senjuin', 'yam5': 'Yamato Taima', 'yam8': 'Yamato Tegai, early', 'YAM9': 'Yamato Tegai, Kanenaga line', 'YAM10': 'Yamato Tegai, later Kanenaga', 'yam11': 'Yamato Sue-Tegai', 'yam12': 'Yamato Hōshō',
      'sanyo2': 'Bitchū Katayama Ichimonji', 'sanyo5': 'Bitchū Ko-Aoe', 'sanyo7': 'Bitchū Aoe', 'sanyo8': 'Bitchū Aoe, later', 'sanyo13': 'Bingo Mihara', 'sanyo15': 'Bingo Hokke', 'sanyo16': 'Bingo Sue-Mihara', 'sanyo20': 'Aki Sa', 'sanyo23': 'Nagato Niō',
      'chogi': 'Bizen Chōgi', 'sue2': 'Sue-Bizen Katsumitsu', 'sue5': 'Sue-Bizen Sukesada', 'soshu': 'Sue-Sōshū', 'sag2': 'Sagami Yamanouchi', 'sai1': 'Chikuzen Sa', 'sai2': 'Chikuzen Sa, later', 'sai7': 'Buzen', 'sai12': 'Bungo Takada', 'sai16': 'Higo Enju', 'sai23': 'Satsuma Sue-Naminohira',
      'naoe': 'Mino Naoe Shizu', 'zenjo': 'Mino Zenjō', 'tokuei': 'Mino Tokuin', 'sanami': 'Mino Sannami', 'akasaka-senjuin': 'Mino Akasaka Senjuin', 'shinto-mino': 'Mino shintō', 'shinto-kaga': 'Kaga shintō', 'hoku14': 'Etchū Uda, Kunimitsu line', 'hoku15': 'Etchū Uda, Kunifusa line', 'hoku16': 'Etchū Uda, later', 'tokai8': 'Musashi Shitahara',
      'fuk2': 'Fukuoka Ichimonji, Sukehide line', 'fuk3': 'Fukuoka Ichimonji, Norifusa and Yoshikane lines', 'fuk6': 'Fukuoka Ichimonji, Nobufusa and Muneyori lines', 'fuk8': 'Fukuoka Ichimonji, later', 'hatakeda': 'Bizen Hatakeda', 'biz3': 'Ko-Bizen', 'edo-nagasone1': 'Edo Nagasone', 'edo-echizen': 'Edo Echizen', '2nd-son': 'Awataguchi, Hisakuni line', 'ayakoji': 'Ayanokōji', 'heianjo2': 'Heianjō'}
HTML = set('naoe sanami akasaka-senjuin shinto-mino shinto-kaga edo-nagasone1 edo-echizen heianjo2 zenjo tokuei soshu sag2'.split())

OFF = {
'iesuke': {'k': ["The official note on his tachi dated the second month of Ōei 21 (1414) praises its well-ordered shape, forging and carving, and ranks it among the best work of the Muromachi period. [[bk-131574]]"]},
'kanetsugu_koaoe': {'p': ["One official description makes him a pupil of Moritsugu, working at the start of the Kamakura period, and says few of his blades survive. [[bk-195196]]"],
  'k': ["Two signed tachi agree on small kissaki, high koshizori, itame mixed with mokume, patches of jifu and ji-nie, a suguha-based ko-midare in ko-nie, and ō-sujikai file marks. [[bk-156121,bk-195196]]", "On one the tang is kijimomo, with a large, thick two-character signature on the reverse, below the mekugi-ana. [[bk-195196]]"]},
'katsumitsu_jirozaemon': {'p': ["An Important Cultural Property katana is signed jointly by Jirozaemon no Jō Katsumitsu and his son Jirobei no Jō Harumitsu, made for Sasaki Iyo no Kami. [[bk-155631]]"],
  'k': ["That katana has itame, a notare hamon with ashi, an ichimai bōshi, and an ubu tang with kurijiri and sujikai file marks. [[bk-155631]]"]},
'katsumitsu_ukyo': {'k': ["The 1487 joint wakizashi with Munemitsu, made at Kusakabe in Bitchū, has itame, small midare and a crumbled (kuzure) bōshi, with paired grooves and a sankozuka-ken carved on the front. [[bk-183592]]"]},
'kunisuke_enju': {'k': ["The official note calls his Important Cultural Property tachi a masterpiece by a fine Enju smith of the end of the Kamakura period: tight ko-itame with fine ji-nie, medium suguha with ko-midare and many small ashi, deep nioi, and a bōshi that waves slightly into ko-maru. [[bk-198253]]"]},
'kuniyuki_taima': {'k': ["Signed Kuniyuki are rare. The National Treasure tachi has a narrow, high shinogi, itame that flows toward masame, notare with gunome, sunagashi and kinsuji, a nijūba feeling in the lower half, and a hakikake bōshi. [[bk-125837]]"]},
'masahiro_horikawa': {'p': ["The note on his katana of 1606 calls him a pupil and probably a relative of Horikawa Kunihiro, one of those who made blades in the master's name, and the closest of the group to his style. Only Arikichi of the Horikawa smiths received a title earlier. [[bk-184262]]"]},
'masayoshi_satsuma': {'k': ["Kyushu National Museum on the katana he made at 75 (1807), from the Shimazu family: wide and thick with a slightly long chū-kissaki, tight ko-itame with thick ji-nie, notare with gunome in deep nie with sunagashi and kinsuji, and a bōshi that turns back in ko-maru on the front and is yakizume on the back. [[cb-173012]]"],
  'p': ["He began work in 1772 signing Masayoshi (正良) like his father and grandfather. On becoming Hōki no Kami in 1789 he passed that name to his heir and signed 正幸. [[cb-173012]]"]},
'moritoshi_aoe': {'p': ["Moritoshi worked in the Ko-Aoe group at the start of the Kamakura period, and very few signed blades survive. [[bk-131804]]"],
  'k': ["The official description of his tachi: itame with mokume, ji-nie and plentiful jifu; ko-midare with chōji, small ashi and yō, sunagashi and strong ko-nie, close to nijūba near the monouchi; a pointed, swept bōshi; ō-sujikai file marks. [[bk-131804]]"]},
'moritsugu_aoe': {'k': ["A typical Ko-Aoe tachi by him has ko-itame with patches of sumigane and chikei, a medium suguha in ko-nie with ko-midare and kuichigai, a bōshi that waves slightly into ō-maru, a broad deep groove set to one side, and ō-sujikai file marks. [[bk-203110]]"]},
'nagamoto': {'p': ["A pupil of Osafune Nagamitsu. Few of his blades survive. [[bk-154488]]"],
  'k': ["His signed tachi is slender with a short ko-kissaki, tight ko-itame with midare-utsuri, and a hamon of small chōji, gunome and midare in a tight nioiguchi, which the official note says is unusual for him. The bōshi sags slightly before turning back in ko-maru. [[bk-154488]]"]},
'nagashige': {'p': ["His National Treasure tantō bears the cyclical date kinoe-inu, read as 1334. It is said to have been the personal dagger of Hon'ami Kōtoku, Hideyoshi's sword judge. [[bk-197460]]"],
  'k': ["That tantō, officially called Sōshū-den technique at its highest: hira-zukuri, mitsu-mune and uchizori; itame with thick ji-nie, chikei and faint utsuri; notare with gunome, sunagashi and kinsuji; a bōshi that thrusts up to a point and returns long on the back. [[bk-197460]]"]},
'nagayoshi_senjuin': {'p': ["Tradition says Emperor Go-Murakami dedicated the great tachi of 1366 to Ōyamazumi Shrine. The official note holds it up as the model of the nodachi fashionable in the Nanbokuchō period. [[bk-148488]]"],
  'k': ["Its details: saki-zori and ō-kissaki; flowing itame near masame with jifu; small gunome and midare with many ashi and yō in a tight nioiguchi with ko-nie; a pointed midare-komi bōshi; an ubu tang with katte-sagari file marks. [[bk-148488]]"]},
'naotsugu': {'k': ["The official note takes his tachi of 1335 as the first generation's best work and a model of Chū-Aoe: tight ko-itame with jifu and utsuri; small midare and chōji slanting backwards (saka) with many ashi and yō, deep nioi and ko-nie; a pointed bōshi; ō-sujikai file marks. [[bk-131897]]"]},
'nariie_kozori': {'k': ["The 1365 tachi is wide, with tight ko-itame and clear midare-utsuri, a chōji and gunome hamon that slants backwards in a tight nioiguchi, and a midare-komi bōshi ending in ko-maru. [[bk-209819]]"]},
'nobuyoshi_ryumon': {'p': ["The official note reports him as a Senjuin smith who lived at Ryūmon in Yoshino, Yamato. One of his tachi is said to have belonged to Emperor Go-Mizunoo. [[bk-159305]]"],
  'k': ["That tachi has a high shinogi, torii-like curve with funbari and a small kissaki; tight ko-itame with ji-nie; ko-midare with ashi and yō that widens in the upper half; a bōshi in ko-maru on the front and yakizume on the back. [[bk-159305]]"]},
'norifusa': {'k': ["His National Treasure tachi, once owned by the Tokugawa shoguns, has ikubi-kissaki, tight ko-itame with midare-utsuri, large and clustered (jūka) chōji with some slanting backwards, and a big, thickly cut signature at the end of the tang. [[bk-148468]]"]},
'norimitsu_oei': {'p': ["His tachi of 1459 was ordered by Takatori Yasusuke, a landholder of Takatori-no-shō in Mimasaka. The long signature names the place it was forged. The official note calls it the finest of his blades. [[bk-613703]]"],
  'k': ["Its features: rather slender, tight ko-itame with fine ji-nie, gunome with small notare in a tight, bright nioiguchi, paired grooves with bonji and gomabashi, and katte-sagari file marks. [[bk-613703]]"]},
'sadatsugu': {'k': ["The National Treasure tachi, described as probably by the Ko-Aoe Sadatsugu of the goban-kaji tradition, has a small kissaki and high koshizori, tight ko-itame with jifu in the silk-crepe chirimen-hada, medium suguha with chōji and ko-midare, frequent kinsuji in the lower half, and ō-sujikai file marks. [[bk-203729]]"]},
'sadatsugu_chuaoe': {'k': ["Kyushu National Museum on his tantō dated Shōhei 12 (1357): hira-zukuri with mitsu-mune, standing itame with mokume and faint utsuri, wide suguha with a few small chōji, yaki-otoshi at the base, a pointed bōshi with a long return, and ō-sujikai file marks. It serves as a reference piece because it is dated. [[cb-175506]]"]},
'sadayoshi_hosho': {'p': ["Sadayoshi was the son of Kunimitsu, with whom the Hōshō group of Takaichi district begins. Several of his blades name his home and the year. The tantō Kuwayama Hōshō, dated 1324, takes its name from its owner Kuwayama Motoharu and later passed to the Maeda. [[bk-148548]]"],
  'k': ["The Kuwayama Hōshō is thick and straight, in even masame with slight vertical openings. Its notare widens and its nie strengthens toward the point, ending in a heavily swept yakizume bōshi. The file marks are higaki. [[bk-148548]]"]},
'sairen_kobungo': {'k': ["A tantō signed Kuniyoshi is officially given to Sairen Kuniyoshi and called one of very few survivors: thick, itame near masame with a whitish look, medium suguha with slight hotsure and ko-nie, and a ko-maru bōshi lightly swept. [[bk-155981]]"]},
'sanemitsu': {'k': ["Two signed tachi show chōji with gunome over itame with utsuri, close to Nagamitsu. The National Treasure is livelier on the back than the front and has koshiba and a pointed bōshi; file marks are katte-sagari. [[bk-192603,bk-198713]]"]},
'sukehisa_fukuoka': {'p': ["His signed tachi in the Kyoto National Museum was given by Emperor Taishō to Prince Takamatsu. [[cb-2925]]"],
  'k': ["Kyoto National Museum: an old Ko-Bizen shape with small kissaki and strong koshizori, but mid-Kamakura workmanship, with white midare-utsuri on itame and a showy hamon mixing jūka-chōji. [[cb-2925]]"]},
'sukenari_ichi': {'k': ["An Important Cultural Property tachi signed “Ichi Sukenari” is thin with koshizori, in medium suguha with ko-midare, many small ashi and yō, mainly ko-nie with kinsuji, a ko-maru bōshi and sujikai file marks. [[bk-131564]]"]},
'tamekiyo_fukuoka': {'k': ["The official note dates him to the mid-Kamakura Ichimonji and calls his signed tachi outstanding: ko-itame with midare-utsuri, chōji-midare in deep nioi, a large koshiba on both sides with nie above it, and a straight bōshi with a short return. [[bk-155691]]"]},
'tametsugu': {'k': ["Kitsunegasaki itself: short kissaki, full niku and funbari; tight ko-itame in chirimen-hada with thick ji-nie and midare-utsuri; ko-midare with dense ashi and yō, a slightly subdued nioiguchi and deep ko-nie; ō-sujikai file marks and a small signature on the reverse. [[bk-177952]]"]},
'toshitsune_kobizen': {'p': ["Toshitsune belonged to the Masatsune branch of Ko-Bizen at the end of the Heian period, and little of his work survives. The official note reckons that his shortened tachi first measured over three shaku, larger than Ō-Kanehira. [[bk-131854]]"],
  'k': ["That tachi has itame with a trace of utsuri and a ko-midare in ko-nie mixed with chōji. [[bk-131854]]"]},
'tsugunao': {'k': ["His signed katana, cut down from an ōdachi of some three shaku six sun, is wide with tight ko-itame, jifu and midare-utsuri, and a hamon of small chōji, midare and gunome with many backward-slanting ashi in a tight nioiguchi. [[bk-131887]]"]},
'tsunaie_soshu': {'p': ["In 1538 Hōjō Ujitsuna dedicated three long tachi to Tsurugaoka Hachimangū in Kamakura, ordered from Tsunahiro, Tsunaie and Yasukuni. [[bk-184292]]"],
  'k': ["Tsunaie's tachi of the three has flowing itame with ji-nie, gunome and chōji with pointed elements and so many tobiyaki that it becomes hitatsura, sunagashi and kinsuji, and a pointed, swept bōshi. [[bk-184292]]"]},
'tsunahiro': {'k': ["His tachi of 1538 for Tsurugaoka Hachimangū is wide with high saki-zori and ō-kissaki, in slightly standing itame, with a hitatsura of gunome and tobiyaki in uneven nie and a pointed midare-komi bōshi. [[bk-184292]]"]},
'yasuie_hoki': {'p': ["Yasuie was of Yasutsuna's group in Hōki. Very few of his blades survive, and the official note ranks this National Treasure tachi as his best. [[bk-150011]]"],
  'k': ["It has a small kissaki, high koshizori and funbari; ko-itame with strong ji-nie, jifu and chikei; ko-midare with chōji and kinsuji, livelier in the upper half; a lightly swept ko-maru bōshi; and shallow katte-sagari file marks. [[bk-150011]]"]},
'yoshikage_osafune': {'k': ["His signed tachi, officially classed as Sōden-Bizen, has shallow sori and ō-kissaki, slightly standing itame with midare-utsuri, notare with gunome in a subdued nioiguchi, and a midare-komi bōshi that is yakizume on both sides. [[bk-203540]]"]},
'yoshikane_kobizen': {'k': ["Blades by Ko-Bizen Yoshikane are fairly numerous, but few keep their original tang. One that does has itame standing slightly, small midare and chōji in a subdued nioiguchi with good ko-nie, koshiba on both sides and katte-sagari file marks. [[bk-154618]]"]},
'yoshisada_bungo': {'p': ["Sadahide is the oldest Bungo smith with signed work, and the teacher of Yukihira. Old sword books describe him as a scholar-monk of the mountain temples of Hikosan. [[cb-175635]]"],
  'k': ["His signed tachi has a small kissaki and strong koshizori, flowing ko-itame with masame, and a thin suguha in ko-nie that breaks into ko-midare above the monouchi. The hamon begins at the notch, where Yukihira usually starts it higher (yaki-otoshi). [[cb-175635]]"]},
'yoshitsugu_aoe': {'k': ["Kyushu National Museum on his two-character tachi: slender with high sori, standing itame with ji-nie, suguha mixed with notare in a tight nioiguchi, a ko-maru bōshi, ō-sujikai file marks, and the signature on the reverse. [[cb-175639]]"]},
'yukihide_kobizen': {'k': ["Few of his blades survive. The Important Cultural Property tachi has high koshizori, slightly standing itame, chōji with gunome and pointed elements, kinsuji here and there, and a bōshi that returns with a slight point. [[bk-131724]]"]},
'yukihiro_sa': {'k': ["The National Treasure tantō, perhaps his only dated blade (1350): uchizori, itame with a flowing grain, notare with gunome that slants backwards near the point, a bright nioiguchi with kinsuji, and a bōshi that thrusts up to a point in the Sa manner. [[bk-148588]]"]},
}

COLE = {
'tomokiyo': {'p': ["Cole makes him a son of the second Kuniyuki, working from 1319 to 1338. [[ss-yam5]]"], 'k': ["Cole: a high, wide shinogi and thick kasane; fine ko-masame with ji-nie; suguha and notare with gunome, hotsure, kuichigai and nijūba, and sunagashi. [[ss-yam5]]"]},
'tomotsuna_taima': {'p': ["Cole lists him as Tomokiyo's son, called Sabei no Jō, active 1334–1362. [[ss-yam5]]"], 'k': ["Cole: suguha with rough nie, kuichigai, gunome with ashi, sunagashi and kinsuji. [[ss-yam5]]"]},
'tomonaga_taima': {'p': ["Cole lists two Tomonaga in these years: Tomokiyo's son, who signed as a resident of Soekami district, and a later Yahei. [[ss-yam5]]"], 'k': ["Cole: masame, with suguha, notare and small gunome and sunagashi. [[ss-yam5]]"]},
'kanekiyo': {'p': ["Cole dates the first Kanekiyo from 1326 and makes him a son of the first Kanenaga. [[ss-yam8]]"], 'k': ["Cole on his tantō: hira-zukuri, mitsu-mune and uchizori; flowing masame with ji-nie and chikei; shallow notare with small gunome, sunagashi and kinsuji; a pointed, swept bōshi; higaki file marks. [[ss-yam8]]"]},
'kanetoshi_tegai': {'p': ["Cole separates two early Tegai Kanetoshi: a pupil of the second Kanenaga, active 1362–1368, and a pupil of Kaneyuki who wrote “toshi” with another character, active 1381–1394. [[ss-YAM9]]"], 'k': ["Cole gives the earlier man a high, wide shinogi, ko-masame and a nie-laden suguha with kuichigai, nijūba and hotsure, and the later one thick blades in whitish masame with shallow notare. [[ss-YAM9]]"]},
'kanenaga_ko': {'p': ["Cole's chart has a second Kanenaga, Heijirō, active 1326–1345, and a third, Heishirō, with signed work from 1356 to 1362. [[ss-YAM9,ss-YAM10]]"], 'k': ["Cole: the second signs large and has strong nie, brightest in the monouchi and point; the third signs small and shows masame, medium suguha with kuichigai and nijūba, and a pointed, swept bōshi with a long return. [[ss-YAM9,ss-YAM10]]"]},
'kanesada_tegai': {'p': ["Cole makes the first Kanesada the second son of the second Kanenaga, active 1345–1361. A second followed in Ōei, and he counts the later ones as Sue-Tegai. [[ss-YAM9]]"], 'k': ["Cole on the first: slender with shallow sori, whitish ko-masame, small notare and gunome with nijūba and uchinoke, and a pointed, swept bōshi with a deep return. The second has mokume with bright bō-utsuri. [[ss-YAM9]]"]},
'kanekiyo_sue': {'k': ["Cole on the Kanekiyo of Meiō and Eishō (about 1492–1521): thick blades, small-nie gunome-midare with a deep bōshi return in the earlier, suguha and sometimes hitatsura in the later. [[ss-yam11]]"]},
'sadamitsu_hosho': {'p': ["Cole lists him as a son of Sadayoshi working around 1352, followed by a second Sadamitsu around 1375. He signed “Fujiwara Sadamitsu” or as a resident of Yamato. [[ss-yam12]]"], 'k': ["Cole: even masame with ji-nie, a nie-based suguha with ko-midare, nijūba and hotsure, and a swept yakizume bōshi. [[ss-yam12]]"]},
'norizane': {'p': ["Cole lists a Norizane of about 1259, brother of Noritaka, and repeats the tradition that he was one of the twenty-four goban-kaji, for the twelfth month. The date is too late for Go-Toba's own rota. [[ss-sanyo2]]"], 'k': ["Cole: small kissaki and funbari, ko-itame with chirimen-hada and ji-nie, suguha with ko-midare in ko-nie, kinsuji and sunagashi. [[ss-sanyo2]]"]},
'sadatsuna_koaoe': {'p': ["Cole places him in Ko-Aoe Sadatsugu's line, and sees Ko-Bizen roots in his work. [[ss-sanyo7]]"], 'k': ["Cole: itame with mokume and an overlapping chōji-midare. [[ss-sanyo7]]"]},
'tsunetsugu_chuaoe': {'p': ["Cole calls him Sabei no Jō, son of Yukitsugu, active 1312–1329. [[ss-sanyo8]]"], 'k': ["Cole: itame with large grain and dappled ji-nie; backward-slanting midare, or suguha in shallow notare with chōji, ashi and yō in nioi and ko-nie; a ko-maru bōshi. [[ss-sanyo8]]"]},
'masahiro_mihara': {'p': ["Cole calls the first Masahiro Saemon no Jō, son of Masaie, with work starting in Karyaku (1326–29). [[ss-sanyo13]]"], 'k': ["Cole: whitish ko-itame with ji-nie, shallow notare and ko-midare with ashi and yō, small gunome and chōji, sunagashi, and a smooth suguha bōshi in ko-maru with a deep return. [[ss-sanyo13]]"]},
'kaneyasu_hokke': {'p': ["Cole puts him in a second line from Kokubunji Sukekuni, as Kaneyuki's son and Sukekuni's grandson. [[ss-sanyo15]]"], 'k': ["Cole: wide, long tantō in itame and ko-mokume, with suguha and ko-midare in tight nioi. [[ss-sanyo15]]"]},
'masachika_mihara': {'p': ["Cole lists two: one of Kinashi around 1469 and Kuroda Sukeroku around 1532. [[ss-sanyo16]]"], 'k': ["Cole: suguha and ko-midare, with gunome-midare in the later man. [[ss-sanyo16]]"]},
'kiyonaga_nio': {'p': ["Cole's Kiyonaga line worked in Nagato from Ōei, with blades into Eishō. He notes their crowded carving, including the Niō guardians in a frame and the crane and tortoise. [[ss-sanyo23]]"], 'k': ["Cole: itame with masame, suguha-based small gunome and chōji with ashi. [[ss-sanyo23]]"]},
'kanenaga_chogi': {'p': ["Cole sets out two theories: one Kanenaga who worked until Ōei, or two, the second a pupil of Chōgi with work from 1384. [[ss-chogi]]"], 'k': ["Cole: the early blades are wide and thin with sakizori; later ones are the straight, slightly long tantō typical of Ōei. [[ss-chogi]]"]},
'katsumitsu_jirozaemon': {'p': ["Cole makes him the son of Ukyō no Suke Katsumitsu, with work from 1487 to 1532, some of it in Mimasaka with the circle of Akamatsu Masanori. [[ss-sue2]]"]},
'sukesada_bizen_choroku': {'p': ["Cole has a Sukesada active from about 1455 to 1469 as the father of Hikobei no Jō Sukesada. [[ss-sue5]]"], 'k': ["Cole: suguha, ko-midare and chōji. [[ss-sue5]]"]},
'fusamune': {'p': ["Cole's second Fusamune dates from about 1504 and works in the Odawara Sōshū style. [[ss-soshu]]"], 'k': ["Cole: itame with ji-nie, gunome and arrow-notch (yahazu) midare in a tight nioiguchi with tobiyaki, or hitatsura; crowded carving; a boat-shaped tang and a thickly cut signature. [[ss-soshu]]"]},
'kunihiro_sagami_showa': {'p': ["An Important Cultural Property wakizashi signed 国広鎌倉住人 is dated Bunpō 2 (1318), and a tantō with the same signature Genkō 4 (1324). [[bk-198896,bk-209679]] Cole makes Kunihiro a son of Sukezane at Yamanouchi and says he also wrote “hiro” with the character 弘. [[ss-sag2]]"]},
'yoshisada_sa': {'k': ["Cole: tachi exist; tantō are wide with little sori, in flowing itame with large chikei; shallow notare with gunome and chōji, sunagashi; a bōshi that thrusts up, with a deep return. [[ss-sai1]]"]},
'yoshihiro_sa': {'k': ["Cole: flowing itame with chikei, and notare with gunome, broken nie, kinsuji and sunagashi. [[ss-sai1]]"]},
'sadayoshi_sa': {'k': ["Cole: large gunome with deep valleys, and gunome-midare with pointed elements. [[ss-sai2]]"]},
'kunihiro_chikuzen_kenmu': {'p': ["Cole makes him a son of Sadayuki and a pupil of Ō-Sa, working until after 1356, and connects him with the Sa smiths of Aki. [[ss-sai2,ss-sanyo20]]"], 'k': ["Cole: wide, shallow-curved tantō in flowing, whitish itame, nie-based notare with gunome and pointed elements, and the pointed Sa bōshi. [[ss-sai2]]"]},
'tomoyuki_takada': {'p': ["Cole gives 1334–1352 for his work. He sets aside the old view that he studied under Sōshū Sadamune and ties him to the Sa school instead. [[ss-sai12]]"], 'k': ["Cole: few tachi and many tantō; wide blades in standing, whitish, flowing itame, with a waving gunome-chōji. [[ss-sai12]]"]},
'kunisuke_enju': {'p': ["Cole separates a first Kunisuke, son of Kunimura, of about 1326, from a second, son of Kuniyasu, of Shōhei (1346–70). [[ss-sai16]]"], 'k': ["Cole's point for judging the first is an evenly flowing, whitish ko-itame under a Rai-like shape and medium suguha. [[ss-sai16]]"]},
'shigeyoshi_nami': {'p': ["Cole has him as the lay monk Shigeyoshi of Eiroku (1558–70), working in Ōsumi and Bingo. [[ss-sai23]]"], 'k': ["Cole: wakizashi and tantō with mitsu-mune, ayasugi-hada, small gunome in nie with sunagashi, and a long, uneven bōshi return. [[ss-sai23]]"]},
'yoshimitsu_buzen': {'k': ["Cole: whitish flowing itame, with a nioi-based suguha and nijūba. [[ss-sai7]]"]},
'kanenobu_naoe': {'p': ["Cole calls him Saemonjirō, son of Kaneuji and pupil of Kanetsugu, active 1368–1381. [[ss-naoe]]"], 'k': ["Cole: wide, thin tantō and hira-zukuri wakizashi; standing itame with masame and shirake; gunome-midare with pointed elements in ko-nie; a shallow midare bōshi, pointed or Jizō-shaped. [[ss-naoe]]"]},
'kanesaki': {'p': ["Cole calls him Uemonshirō, around 1501, of an Akasaka Senjuin family that moved to Seki and joined the Zenjō line. He signed “Nōshū Seki-jū Kanesaki”. [[ss-zenjo]]"], 'k': ["Cole: suguha and gunome-midare. [[ss-zenjo]]"]},
'kanetomo_seki': {'p': ["Cole puts him in the Tokuin group around 1492 as Kanetsuna's son, and says he worked for Hōjō Sōun at Odawara. [[ss-tokuei]]"], 'k': ["Cole: ko-itame with masame along the edge, a nioi-based suguha with a few pointed elements and small knotted gunome, and a Jizō-like bōshi. [[ss-tokuei]]"]},
'kanekuni_seki': {'p': ["Cole lists several Kanekuni of the Sannami group at Seki: Seijirō from 1455, then Matashirō and Jinhachirō from 1492. [[ss-sanami]]"], 'k': ["Cole: shallow notare with gunome-midare and sunagashi. [[ss-sanami]]"]},
'kaneoto': {'p': ["Cole's second Kaneoto, Hikoshirō, worked around 1521 at Seki as a pupil of Sannami Kanekuni. [[ss-sanami]]"]},
'hironaga_senjuin': {'p': ["Cole dates him from Bunmei to Meiō (1469–1501) and links him with the smiths of Kusadojima. [[ss-akasaka-senjuin]]"], 'k': ["Cole: strongly standing large itame that flows to masame, with ji-nie and chikei, and suguha with ko-midare and small pointed elements. [[ss-akasaka-senjuin]]"]},
'kanemoto_shinto': {'p': ["Cole has an Akasaka Kanemoto of Kan'ei (1624–44), called the fourth generation of Magoroku. He signed Nōshū-jū Fujiwara Kanemoto, and also with the name Tashiro Gen'ichi. [[ss-shinto-mino]]"], 'k': ["Cole: sanbonsugi in ko-nie. [[ss-shinto-mino]]"]},
'kanemaki': {'p': ["Cole's Goroemon Kanemaki came from a Mino family of the Kanesada school and worked at Kanazawa. His son Seizō worked at Komatsu for the Maeda from Kan'ei to 1652. [[ss-shinto-kaga]]"], 'k': ["Cole on Seizō: mostly long swords, ko-itame with masame, medium suguha with ashi, and notare with kuichigai and nijūba. [[ss-shinto-kaga]]"]},
'kunifusa_uda': {'p': ["Cole makes the first Kunifusa a son of Kunimitsu and brother of Kunimune, and the mainstay of the Uda school up to Ōei. The second, Hachirō, worked in Ōei. [[ss-hoku15,ss-hoku16]]"], 'k': ["Cole on the second: straight hira-zukuri tantō, ko-itame with mokume and clear bō-utsuri, small gunome inside a shallow notare with hotsure, kinsuji and sunagashi. He compares it to Ōei-Bizen. [[ss-hoku16]]"]},
'kunitsugu_uda': {'p': ["Cole's first Kunitsugu is the third son of Ko-Nyūdō Kunimitsu, around 1356. A second worked from 1384 and a third, Kunifusa's son, from 1429. [[ss-hoku14,ss-hoku16]]"], 'k': ["Cole on the third: tantō in ko-mokume with masame, small gunome in ko-nie within a shallow notare. [[ss-hoku16]]"]},
'kunihiro_etchu_oei': {'p': ["Cole calls him Koshichirō, a pupil of Kunifusa who lived at Yanase village. [[ss-hoku15]]"], 'k': ["Cole: tachi and straight tantō of about nine sun, mokume with masame and ji-nie, and small gunome with ashi in a notare line. [[ss-hoku15]]"]},
'terushige': {'p': ["Cole gives the first Terushige as Yamamoto Genjirō of Eiroku (1558–70). He signed Chikashige until Hōjō Ujiteru granted him the character “teru”. The second worked in Keichō. [[ss-tokai8]]"], 'k': ["Cole on the first: wide with a long kissaki, standing mokume in ring-shaped whorls, and gunome-midare in tight nioi with patches of uneven nie. [[ss-tokai8]]"]},
'yasushige_shitahara1': {'p': ["Cole's Yamamoto Tōemon Yasushige worked from 1573 to 1596 and counts as the second of the name in his chart. [[ss-tokai8]]"], 'k': ["Cole: evenly spaced whorled mokume that stands, gunome with ashi in ko-nie, a ko-maru or pointed bōshi, and a swelling tang with kurijiri. [[ss-tokai8]]"]},
'yoshikane_ichi': {'p': ["Cole calls him Sakon Shōgen, son of Sukefusa and pupil of Sukekane, and ranks him with the best of the Ichimonji. [[ss-fuk3]]"], 'k': ["Cole: itame, with ko-chōji-midare in nioi. [[ss-fuk3]]"]},
'sanetoshi_fukuoka': {'p': ["Cole dates him 1234–1260. He believes Norifusa adopted him, and that he followed Norifusa to Katayama. An Important Cultural Property tachi is signed 備前国長船真利造. [[ss-fuk3,bk-131777]]"], 'k': ["Cole: mokume with ji-nie and a ko-chōji-midare in ko-nie. [[ss-fuk3]]"]},
'nobukane_fukuoka': {'p': ["Cole calls him Sakon Shōgen, a son of Nobufusa, around 1219. [[ss-fuk6]]"], 'k': ["Cole: ko-midare of small chōji in ko-nie. [[ss-fuk6]]"]},
'tamekiyo_fukuoka': {'p': ["Cole makes him a son of Muneyori and sees two phases: an early one in ko-midare with much ko-nie and a small signature, and a later one in ko-chōji with clear utsuri and a large signature. [[ss-fuk6]]"]},
'yoshimitsu_ichimonji': {'p': ["Cole says he moved to Yamanouchi in Sagami. [[ss-fuk2]]"], 'k': ["Cole: chōji-midare in ko-nie. [[ss-fuk2]]"]},
'sukeyori_fukuoka': {'p': ["Cole has him as a son of Noriyori and notes that he signed on the tachi side. [[ss-fuk8]]"]},
'mitsumori_hatakeda': {'p': ["Cole lists him as a pupil of the first Moriie, around 1293, signing Mitsumori or Mitsumori tsukuru. [[ss-hatakeda]]"], 'k': ["Cole: tasselled chōji with kawazu-no-ko like Moriie's, and a midare bōshi in ko-maru. [[ss-hatakeda]]"]},
'tsunekiyo_kobizen': {'k': ["Cole: suguha with small ashi. [[ss-biz3]]"]},
'tsuneto_koaoe': {'p': ["Cole lists a Tsunetō of about 1238 as Masatsune's son. [[ss-biz3]]"], 'k': ["Cole: standing itame with large grain and ji-nie; an even ko-midare with sunagashi and kinsuji. [[ss-biz3]]"]},
'tadayoshi_yamashiro_kencho': {'p': ["Cole makes him Yoshimasa's son and Hisakuni's pupil. [[ss-2nd-son]] A Kamakura tachi signed with the same two characters, 忠吉, is an Important Cultural Property; its record does not name his school. [[bk-183772]]"]},
'sadanari_ayanokoji2': {'p': ["Cole lists him as the first Sadanari's son, active from 1312 to 1324. [[ss-ayakoji]]"], 'k': ["Cole: ko-midare, sometimes with small chōji. [[ss-ayakoji]]"]},
'yoshimitsu_heianjo': {'k': ["Cole: mokume, with gunome-midare and ko-midare. [[ss-heianjo2]]"]},
'okinao': {'p': ["Cole describes Okinao as Kotetsu's assistant at the forge, who carried on his refined late style around 1673. He signed “Nagasone Okinao”. [[ss-edo-nagasone1]]"], 'k': ["Cole: a straight yakidashi leading to small notare and gunome with small ashi, in a tight nioiguchi. [[ss-edo-nagasone1]]"]},
'kanenaka_musashi': {'p': ["Cole says he moved from Echizen to Edo, and compares his work with Harima Daijō Shigetaka. His signature often gives Echizen as his home. [[ss-edo-echizen]]"], 'k': ["Cole: gunome-midare. [[ss-edo-echizen]]"]},
}
EDGES = [['samonji', 'kunihiro_chikuzen_kenmu', 't'], ['kunimura', 'kunisuke_enju', 't'], ['kunifusa_uda', 'kunihiro_etchu_oei', 't'], ['hisakuni', 'tadayoshi_yamashiro_kencho', 't'], ['moriie', 'mitsumori_hatakeda', 't'],
         ['sukezane', 'kunihiro_sagami_showa', 't'], ['nobufusa_kobizen', 'nobukane_fukuoka', 't'], ['tomokiyo', 'tomotsuna_taima', 't'], ['tomokiyo', 'tomonaga_taima', 't'],
         ['kanenaga_ko', 'kanesada_tegai', 't'], ['kanenaga_ko', 'kanetoshi_tegai', 't'], ['norifusa', 'sanetoshi_fukuoka', 't'], ['kunitoshi_rai', 'mitsukane', 't'], ['kanekuni_seki', 'kaneoto', 't'], ['moritsugu_aoe', 'kanetsugu_koaoe', 't'],
         ['yasunaga_kawachi', 'nagayuki', 's'], ['sukesada_bizen_shichibei_suk887', 'sukesada_bizen_kozuke_daijo', 'f'], ['sukesada_bizen_kozuke_daijo', 'sukesada_bizen_yamato_daijo', 'f'],
         ['sukesada_bizen_toshiro', 'sukesada_bizen_shichibei_suk887', 'f'], ['sukesada_bizen_toshiro', 'sukesada_bizen_genzaemon', 'f'], ['sukesada_bizen_toshiro', 'sukesada_bizen_keian', 'f'], ['sadakatsu', 'sadayoshi_enomoto', 's']]
# Fred Weissberg (nihonto.com, copyright: facts only, reworded), a Gifu Prefectural Museum paper, two museum records, Nihonto Club
# wrong edges taken out: SUK886 is Sōzaemon, Kōzuke Daijō's uncle; Enomoto's teacher was Gassan Sadakatsu
DROP = [['sukesada_bizen_keian', 'sukesada_bizen_kozuke_daijo'], ['sadatsugu_gd', 'sadayoshi_enomoto']]
ROWS = {'sadayoshi_enomoto': (5, '1922–1999', '1908–2000'), 'sukesada_bizen_keian': (1, 'Bizen Sukesada (Keian)', 'Bizen Sukesada (Sōzaemon)')}
NOTES = {'sadayoshi_enomoto': ('Gendai smith; Sōshū-den.', 'Pupil of Gassan Sadakatsu; ayasugi-hada and Sōshū-den. Mishima.')}
MORE = {
'kunimasa_hojoji': {"p": ["Weissberg: the Edo Hōjōji school goes back to Masahiro, who moved from Tajima to Edo. It shares little but the name with the Nanbokuchō school of Kunimitsu, and the work suggests some tie to Kotetsu's school. [[nt-hojoji]]"]},
'sadakuni_hojoji': {"p": ["Weissberg: the Edo Hōjōji school goes back to Masahiro, who moved from Tajima to Edo. It shares little but the name with the Nanbokuchō school of Kunimitsu, and the work suggests some tie to Kotetsu's school. [[nt-hojoji]]"]},
'kuniyoshi_hojoji': {"p": ["Weissberg: the Edo Hōjōji school goes back to Masahiro, who moved from Tajima to Edo. It shares little but the name with the Nanbokuchō school of Kunimitsu, and the work suggests some tie to Kotetsu's school. [[nt-hojoji]]"]},
'masahiro_hojoji': {"p": ["Weissberg: the Edo Hōjōji school goes back to Masahiro, who moved from Tajima to Edo. It shares little but the name with the Nanbokuchō school of Kunimitsu, and the work suggests some tie to Kotetsu's school. [[nt-hojoji]]"]},
'tsuguhiro_shimosaka': {"p": ["Weissberg lists him in the Echizen Seki group, smiths who came from Seki in Mino and were busiest from 1658 to 1680. [[nt-tsuguhiro]]", "He worked around Kanbun (1661) and also made blades in Edo and Ōmi. [[nt-tsuguhiro]]"], "k": ["Mostly suguha, with gunome-midare at times, over a pronounced mokume. [[nt-tsuguhiro]]", "He is one of the Echizen smiths of the Kanbun era who often cut no province on the front and put 越前住 on the back. [[nt-tsuguhiro]]", "On the Echizen Seki group in general, Weissberg gives hard, tight steel in mokume with some masame, a wide hamon with at least one pointed togariba, and a pointed ko-maru bōshi with a long return. [[nt-tsuguhiro]]"]},
'shigetaka_harima': {"p": ["Weissberg lists him in the Echizen Seki group, smiths who came from Seki in Mino and were busiest from 1658 to 1680. [[nt-tsuguhiro]]"], "k": ["He is one of the Echizen smiths of the Kanbun era who often cut no province on the front and put 越前住 on the back. [[nt-tsuguhiro]]", "On the Echizen Seki group in general, Weissberg gives hard, tight steel in mokume with some masame, a wide hamon with at least one pointed togariba, and a pointed ko-maru bōshi with a long return. [[nt-tsuguhiro]]"]},
'kanenaka_musashi': {"p": ["Weissberg lists him in the Echizen Seki group, smiths who came from Seki in Mino and were busiest from 1658 to 1680. [[nt-tsuguhiro]]"], "k": ["He is one of the Echizen smiths of the Kanbun era who often cut no province on the front and put 越前住 on the back. [[nt-tsuguhiro]]", "On the Echizen Seki group in general, Weissberg gives hard, tight steel in mokume with some masame, a wide hamon with at least one pointed togariba, and a pointed ko-maru bōshi with a long return. [[nt-tsuguhiro]]"]},
'kanetane_echizen': {"p": ["Weissberg lists him in the Echizen Seki group, smiths who came from Seki in Mino and were busiest from 1658 to 1680. [[nt-tsuguhiro]]"], "k": ["On the Echizen Seki group in general, Weissberg gives hard, tight steel in mokume with some masame, a wide hamon with at least one pointed togariba, and a pointed ko-maru bōshi with a long return. [[nt-tsuguhiro]]"]},
'yasuhiro_bitchu': {"p": ["Weissberg: the Kii Ishidō group worked at Wakayama under Tameyasu and later moved to Ōsaka. Yasuhiro was the younger brother of the second Tameyasu, and his line ran for three generations. [[nt-yasuhiro,nt-tameyasu]]"], "k": ["The first generation often cut a lone kiku mon on the back of the tang. [[nt-yasuhiro]]", "For the group: ko-itame with larger grain tending to masame, utsuri at times, chōji mixed with koshi-no-hiraita midare, mostly in nioi, and a ko-maru or small midare-komi bōshi. [[nt-yasuhiro]]"]},
'yasunaga_kawachi': {"p": ["Weissberg: the Kii Ishidō group worked at Wakayama under Tameyasu and later moved to Ōsaka. Yasunaga belonged to it and taught Tatara Nagayuki. [[nt-yasuhiro]]"]},
'tameyasu': {"p": ["Weissberg: the first Tameyasu, Tosa Shōgen, led the Kii Ishidō smiths from Wakayama to Ōsaka. His son, the second, worked around 1661 as Mutsu no Kami and was the elder brother of Bitchū no Kami Yasuhiro. [[nt-tameyasu,nt-yasuhiro]]"], "k": ["Masame in the shinogi-ji separates Ishidō work from old Ichimonji, where it would be itame; the bōshi is also quieter than the hamon below it. [[nt-tameyasu]]"]},
'sukesada_norisada': {"p": ["Weissberg: son of Sukezaemon Norimitsu, born around 1407. A blade dated 1477 gives his age as 72, and another is dated 1478. He also made joint works with Katsumitsu. [[nt-gorozaemon]]", "He is commonly called the ablest of the Norimitsu smiths who began in the Eikyō era, and made many blades to special order. [[nt-gorozaemon]]"], "k": ["Mostly short katana, wakizashi and sun-nobi tantō: thick kasane with little hira-niku, very fine itame with mokume, usually bō-utsuri. The midare opens into wide valleys; the nioiguchi is narrow. [[nt-gorozaemon]]"]},
'masahiro_hizen': {"p": ["Weissberg: elder brother of Dewa no Kami Yukihiro by about ten years, and son of Hashimoto Yashichibei Yoshinobu. He died in 1665. [[nt-yukihiro]]"]},
'tadakuni': {"p": ["Weissberg: he is said to have studied the Bizen Ichimonji manner with Yukihiro under the Edo Ishidō smith Shirobei Noriyoshi. [[nt-yukihiro]]"]},
'yukihiro_hizen': {"p": ["Weissberg: born in 1617, the younger brother of Kawachi Daijō Masahiro. His first dated work is from 1639. He is said to have gone to Nagasaki in 1650 to study Dutch forging, and many tangs say 以阿蘭陀鍛. [[nt-yukihiro]]", "The second generation signed Yukinaga (行永) at first and became Dewa no Kami in 1684. [[nt-yukihiro]]"], "k": ["The hada is slightly coarser and darker than in the main Tadayoshi line. The midare includes yahazu shapes stretched sideways, which Weissberg calls peculiar to this line. [[nt-yukihiro]]", "The first generation cut his mei close to the back edge of the tang. The second usually cut it in the middle, in large characters, except on early work. A 一 above the mei is common. [[nt-yukihiro]]"]},
'sadakuni_echizen': {"p": ["Weissberg gives the competing accounts: younger brother of Dōtanuki Masakuni, younger brother of the first Yasutsugu, or Yasutsugu himself. He is also said to have taught Kotetsu carving. [[nt-sadakuni]]"], "k": ["Katana are rare. Most blades are hira-zukuri wakizashi, often sun-nobi, and tantō, many with very fine carving. [[nt-sadakuni]]"]},
'chikakage': {"k": ["The horizontal strokes of his mei are cut from the opposite end (saka-tagane), as on Morikage and Yoshikage. The ji is a little coarser than Kagemitsu's and the utsuri fainter. [[nt-chikakage]]"], "p": ["Weissberg: some Kagemitsu blades dated Bunpō (1317–19) look to have been signed for him by Chikakage. [[nt-chikakage]]"]},
'tamenori_yoshii': {"p": ["Weissberg: Tamenori is said to have founded the Yoshii school, which began near Osafune in the Nanbokuchō period. Later generations reused the names. [[nt-yoshii]]"], "k": ["For the school: an even run of ko-gunome the whole length, with ko-nie in the valleys, over fine itame with midare-utsuri. [[nt-yoshii]]"]},
'kuniyoshi_enju': {"p": ["Weissberg names a Kuniyoshi among Kunimura's pupils and again among the middle Enju smiths of the Nanbokuchō period, so the name may cover more than one smith. [[nt-enju]]"], "k": ["For middle Enju work: suguha with nijūba and hotsure, less nie and activity than Rai, an unclear nioiguchi, and longer signatures and dates than before. [[nt-enju]]"]},
'sukesada_bizen_shichibei_suk887': {"p": ["Weissberg: Shichibei no Jō was born in 1577 and died in 1674 at 98. He called himself fifth in line from Yosōzaemon, and his dated blades begin in 1616. He is usually credited with carrying Osafune work over from Sue-Bizen into shintō. [[nt-sukesada]]"]},
'sukesada_bizen_kozuke_daijo': {"p": ["Weissberg: son of Shichibei no Jō, born in 1633, died in 1721 at 89. He became Kōzuke Daijō in 1664, the first Osafune smith of the Edo period to hold a title, and is regarded as the best of them. Earlier he made many blades in his father's name. [[nt-sukesada]]"], "k": ["His own gunome runs in groups of four, each really two pairs, with a wide valley between groups. Neither his father nor his successor used it. [[nt-sukesada]]"]},
'sukesada_bizen_yamato_daijo': {"p": ["Weissberg: he was Shichinoshin Sukenobu, younger brother of Kōzuke Daijō Sukesada, who adopted him as heir. He became Yamato Daijō in 1716. Because that came so late, blades in his own name are rare. [[nt-sukesada]]"]},
'kanetomo_naoe': {"p": ["The Gifu museum paper lists Kanetomo among the smiths of Kaneuji's school who moved from Shizu to Naoe. They flourished in the Nanbokuchō period and later moved on to Seki and Akasaka. [[gifu-mino]]"]},
'kanenobu_naoe': {"p": ["The Gifu museum paper lists Kanenobu among the smiths of Kaneuji's school who moved from Shizu to Naoe. They flourished in the Nanbokuchō period and later moved on to Seki and Akasaka. [[gifu-mino]]"]},
'kanemitsu_tegai': {"p": ["The Gifu museum paper: a son of Tegai Kanenaga who signed 包光, moved to Seki around 1381–94, changed his name to 兼光 and led the smiths there. [[gifu-mino]]"]},
'kanenori_seki': {"p": ["The Gifu museum paper names a Kanenori as head of Sannami, one of the seven Seki schools. Several smiths used the name. [[gifu-mino]]"]},
'kanemoto_shinto': {"p": ["The Gifu museum paper names Tashiro Kanemoto among the smiths still working at Seki in the Edo period. [[gifu-mino]]"]},
'kanenobu_mino': {"p": ["The Gifu museum paper names a Kanenobu, with Tashiro Kanemoto, among the smiths still working at Seki in the Edo period. [[gifu-mino]]"]},
'chikamura_sanjo': {"p": ["Tokyo National Museum has a 12th-century tachi by him. Its mei first read 近村上; someone later added 宗 to pass it off as the work of Munechika, the older master of the same school. [[tnm-f13]]"]},
'chikakane_kobizen': {"p": ["A tachi signed 近包, dated to the Heian period in the official record and held by the Hayashibara Museum of Art, has been an Important Cultural Property since 1957. [[bk-184192]]"]},
'sukesada_bizen_toshiro': {"p": ["Weissberg: Yokoyama Tōshirō Sukesada and his sons Shichibei, Genzaemon and Sōzaemon brought sword making at Osafune back in the Genna era (1615–24), and the sons' lines lasted through the Edo period. [[nt-sukesada]]"]},
'sukesada_bizen_genzaemon': {"p": ["Weissberg: Yokoyama Tōshirō Sukesada and his sons Shichibei, Genzaemon and Sōzaemon brought sword making at Osafune back in the Genna era (1615–24), and the sons' lines lasted through the Edo period. [[nt-sukesada]]"]},
'sukesada_bizen_keian': {"p": ["The index entry behind this card, SUK886, is Sōzaemon Sukesada, first generation. [[nc-SUK886]]", "Weissberg: Yokoyama Tōshirō Sukesada and his sons Shichibei, Genzaemon and Sōzaemon brought sword making at Osafune back in the Genna era (1615–24), and the sons' lines lasted through the Edo period. [[nt-sukesada]]"]},
'sadayoshi_enomoto': {"p": ["Born Enomoto Yoshiichi in Tokushima in 1908, he studied under Gassan Sadakatsu for ten years from 1928 and moved to Mishima in 1943. He was licensed in 1966, became mukansa in 1996 and died in 2000. His sons Tatsuyoshi and Sadahito trained with him. [[nc-SAD840]]"], "k": ["Known for Gassan ayasugi-hada, and for Sōshū-den work. [[nc-SAD840]]"]},
'kunimichi': {"p": ["Weissberg: a blade dated 1650 gives his age as 75, so he was born in 1576; the last known date is 1662. His earliest dated piece, a tantō of 1608, spells the name 国道. [[nt-kunimichi]]"]},
}


def main():
    ids = {r[0] for r in json.load(open('data/smiths.json'))}
    raw = open('data/stories.json').read(); D = json.loads(raw); src = D['src']
    blades, title = {}, {}
    for ln in open('tools/blades.tsv'):
        if ln.startswith('#') or not ln.strip(): continue
        sid, t, mei, y, L, X, des, mus, u = ln.rstrip('\n').split('\t'); assert sid in ids, sid
        n = lambda v: float(v) if v else 0
        blades.setdefault(sid, []).append([t, mei, int(y or 0), n(L), n(X), des, mus, u]); title[u] = (t, mei)
    D['blades'] = blades
    import re
    CB = {'cb-173012': ('Kyushu National Museum (ColBase): 刀 銘 伯耆守平朝臣正幸', 'kyuhaku'), 'cb-175506': ('Kyushu National Museum (ColBase): 短刀 銘 備中国住大隈権介平貞次', 'kyuhaku'), 'cb-2925': ('Kyoto National Museum (ColBase): 太刀 銘助久', 'kyohaku'),
          'cb-175635': ('Kyushu National Museum (ColBase): 太刀 銘 豊後国定秀作', 'kyuhaku'), 'cb-175639': ('Kyushu National Museum (ColBase): 太刀 銘 吉次', 'kyuhaku')}
    for part in (OFF, COLE, MORE):
        for sid, v in part.items():
            assert sid in ids, sid
            e = D['smith'].setdefault(sid, {'k': [], 'p': []})
            for g in ('p', 'k'):
                have = e.setdefault(g, [])
                for t in v.get(g, []):
                    for ks in re.findall(r'\[\[([^\]]+)\]\]', t):
                        for k in ks.split(','):
                            if k in src: continue
                            if k in SRC: src[k] = SRC[k]
                            elif k.startswith('ss-'): p = k[3:]; src[k] = [f'Robert Cole, Sho-shin: {SS[p]}', f'https://www.sho-shin.com/{p}.' + ('html' if p in HTML else 'htm')]
                            elif k.startswith('bk-'): a = title['bk:' + k[3:]]; src[k] = [f'Bunka Isan Online (Agency for Cultural Affairs): {a[0]}, signed {a[1]}', f'https://online.bunka.go.jp/heritages/detail/{k[3:]}']
                            elif k.startswith('cb-'): src[k] = [CB[k][0], COLB[k]]
                            else: raise KeyError(k)
                    if t not in have: have.append(t)
    for t in (e := D['smith']['sukesada_bizen_keian'])['p']: e['p'][e['p'].index(t)] = t.replace('Bizen Sukesada (Keian)', 'Bizen Sukesada (Sōzaemon)')
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    L = json.load(open('data/lineage.json')); L['edges'] = [e for e in L['edges'] if e[:2] not in DROP]; have = {frozenset(e[:2]) for e in L['edges']}
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if frozenset(e[:2]) not in have: L['edges'].append(e)
    s = open('data/smiths.json').read()
    for sid, (_, a, b) in list(ROWS.items()) + [(k, (7, *v)) for k, v in NOTES.items()]:
        i = s.index(f'["{sid}"'); j = s.index('\n', i); s = s[:i] + s[i:j].replace(f'"{a}"', f'"{b}"') + s[j:]
    open('data/smiths.json', 'w').write(s)
    open('data/lineage.json', 'w').write(json.dumps(L, **C))
    print(len(blades), 'smiths with blades,', sum(map(len, blades.values())), 'blades;', len(L['edges']), 'edges')


COLB = {
'cb-173012': "https://colbase.nich.go.jp/collection_items/kyuhaku/F62",
'cb-175506': "https://colbase.nich.go.jp/collection_items/kyuhaku/F82",
'cb-2925': "https://colbase.nich.go.jp/collection_items/kyohaku/E%E7%94%B2184",
'cb-175635': "https://colbase.nich.go.jp/collection_items/kyuhaku/F72",
'cb-175639': "https://colbase.nich.go.jp/collection_items/kyuhaku/F76",
}
SRC = {
'bk-183772': ['Bunka Isan Online (Agency for Cultural Affairs): 太刀, signed 忠吉', 'https://online.bunka.go.jp/heritages/detail/183772'],
'nc-SUK886': ['Nihonto Club: Sukesada (SUK886)', 'https://nihontoclub.com/smiths/SUK886'],
'nt-hojoji': ["Fred Weissberg, nihonto.com: The Hōjōji school", "https://nihonto.com/hojoji/"],
'nt-yasuhiro': ["Fred Weissberg, nihonto.com: Bitchū no Kami Yasuhiro and the Kii Ishidō school", "https://nihonto.com/bitchu-no-kami-yasuhiro/"],
'nt-tameyasu': ["Fred Weissberg, nihonto.com: Mutsu no Kami Tachibana Tameyasu and the Ishidō school", "https://nihonto.com/tameyasu-the-ishido-school/"],
'nt-tsuguhiro': ["Fred Weissberg, nihonto.com: Ōmi no Kami Tsuguhiro and the Echizen Seki school", "https://nihonto.com/echizen-tsuguhiro/"],
'nt-gorozaemon': ["Fred Weissberg, nihonto.com: Bizen Gorozaemon no Jō Norimitsu", "https://nihonto.com/bizen-gorosaemon-no-jo-norimitsu-%e5%82%99%e5%89%8d%e4%ba%94%e9%83%8e%e5%b7%a6%e8%a1%9b%e9%96%80%e5%b0%89%e5%89%87%e5%85%89/"],
'nt-yukihiro': ["Fred Weissberg, nihonto.com: The Yukihiro line", "https://nihonto.com/the-hizen-yukihiro-ha-%e8%82%a5%e5%89%8d%e8%a1%8c%e5%bb%a3%e6%b4%be/"],
'nt-chikakage': ["Fred Weissberg, nihonto.com: Bizen Osafune Chikakage", "https://nihonto.com/bizen-chikakage/"],
'nt-yoshii': ["Fred Weissberg, nihonto.com: The Bizen Yoshii school", "https://nihonto.com/bizen-yoshii-school/"],
'nt-enju': ["Fred Weissberg, nihonto.com: The Enju school", "https://nihonto.com/enju-school/"],
'nt-sukesada': ["Fred Weissberg, nihonto.com: Kōzuke Daijō Sukesada", "https://nihonto.com/sukesada/"],
'nt-kunitake': ["Fred Weissberg, nihonto.com: Horikawa Kunitake", "https://nihonto.com/horikawa-kunitake/"],
'nt-kunimichi': ["Fred Weissberg, nihonto.com: Dewa Daijō Kunimichi", "https://nihonto.com/kunimichi/"],
'nt-sadakuni': ["Fred Weissberg, nihonto.com: Higo Daijō Sadakuni", "https://nihonto.com/higo-sadakuni/"],
'gifu-mino': ["馬渕隆「美濃の刀剣」, Gifu Prefectural Museum research report 1 (1980)", "https://www.gifu-kenpaku.jp/wp-content/uploads/2022/10/%E5%B2%90%E9%98%9C%E7%9C%8C%E5%8D%9A%E7%89%A9%E9%A4%A8_%E8%AA%BF%E6%9F%BB%E7%A0%94%E7%A9%B6%E5%A0%B1%E5%91%8A_%E7%AC%AC1%E5%8F%B7%EF%BC%881980%EF%BC%89_%E9%A6%AC%E6%B8%95%E9%9A%86_%E7%BE%8E%E6%BF%83%E3%81%AE%E5%88%80%E5%89%A3.pdf"],
'tnm-f13': ["Tokyo National Museum (ColBase F-13): tachi by Chikamura", "https://colbase.nich.go.jp/collection_items/tnm/F-13"],
'bk-184192': ["Bunka Isan Online (Agency for Cultural Affairs): 太刀, signed 近包", "https://online.bunka.go.jp/heritages/detail/184192"],
'nc-SAD840': ["Nihonto Club: Enomoto Sadayoshi (SAD840)", "https://nihontoclub.com/smiths/SAD840"],
}
main()
