"""Batch 7: every smith the Nihonto Club swordsmith index (Hawley-based, https://nihontoclub.com/smiths/<ID>)
lists as Kanesada, Kunihiro, Sukesada or Tadayoshi, any kanji, scanned 2026-12-08.
Entries already in the atlas were matched by hand and skipped. Where the index gives no school, the smith is filed
by province and period and the note says so; entries that could not be placed safely were left out.
Lineage: a same-name teacher or father is linked to the nearest earlier smith of that name and province.
Each note ends with the Hawley ID. Run from repo root: python3 tools/add_names_6.py  (idempotent).
"""
import json

ROWS = [
 ["tadayoshi_bizen_koji", "Bizen Tadayoshi (Kōji)", "備州長船忠吉", "suebizen", "ML", "c. 1555–1558", "", "Signed 備州長船忠吉. The index gives no school; filed with Sue-Bizen by province and period. Hawley TAD281."],
 ["tadayoshi_bizen_koji_tad282", "Bizen Tadayoshi (Kōji, TAD282)", "備州長船忠吉", "suebizen", "ML", "c. 1555–1558", "", "Signed 備州長船忠吉. The index gives no school; filed with Sue-Bizen by province and period. Hawley TAD282."],
 ["tadayoshi_hizen_shogen", "Hizen Shōgen Tadayoshi", "肥前國将監忠吉", "hizen", "SH", "c. 1639–1688", "", "Signed 肥前國将監忠吉. Also worked in Choshū. The index gives no school; filed with Hizen by province and period. Hawley TAD291."],
 ["tadayoshi_hizen_omi_no_kami", "Hizen Tadayoshi (6th)", "肥前國忠吉", "hizen", "SS", "c. 1789–1801", "", "Signed 肥前國忠吉, 肥前國住近江守藤原忠吉, 近江守忠吉. Son and pupil of Tadayoshi. Fujishiro chūjō-saku. Tōkō Taikan ¥2.2M. Index school: Hizen Tadayoshi. Hawley TAD293."],
 ["tadayoshi_hizen_omi_daijo", "Hizen Tadayoshi (7th)", "近江大掾忠吉", "hizen", "SS", "c. 1801–1818", "", "Signed 近江大掾忠吉, 近江守忠吉, 肥前國忠吉. Son and pupil of Tadayoshi. Fujishiro chūjō-saku. Tōkō Taikan ¥2.2M. Index school: Hizen Tadayoshi. Hawley TAD294."],
 ["tadayoshi_hizen_meiji", "Hizen Tadayoshi (9th)", "肥前忠吉", "hizen", "SS GD", "c. 1868–1912", "", "Son and pupil of Tadayoshi. Index school: Hizen Tadayoshi. Hawley TAD296."],
 ["tadayoshi_hizen_meiji_tad297", "Hizen Tadayoshi (Meiji)", "肥前忠吉", "hizen", "SS GD", "c. 1868–1912", "", "Pupil of Tadayoshi. Index school: Hizen Tadayoshi. Hawley TAD297."],
 ["tadayoshi_kaga_kanei", "Kaga Tadayoshi (Kanei)", "加州忠吉", "kaga", "SH", "c. 1624–1648", "", "Pupil of Ietada. The index gives no school; filed with Kaga (Kiyomitsu / Kanewaka) by province and period. Hawley TAD298."],
 ["tadayoshi_kaga_enpo", "Kaga Tadayoshi (Enpō)", "加州忠吉", "kaga", "SH", "c. 1673–1684", "", "Pupil of Tadayoshi. The index gives no school; filed with Kaga (Kiyomitsu / Kanewaka) by province and period. Hawley TAD299."],
 ["tadayoshi_yamashiro_kencho", "Awataguchi Tadayoshi", "山城忠吉", "awataguchi", "KE KM", "c. 1249–1256", "", "Pupil of Hisakuni. Hawley TAD300."],
 ["tadayoshi_yamashiro_kenmu", "Ayanokōji Tadayoshi", "山城忠吉", "ayanokoji", "NB", "c. 1334–1338", "", "Index school: Ayanokōji. Hawley TAD301."],
 ["tadayoshi_mutsu_tenpo", "Mutsu Tadayoshi (忠良)", "陸州住藤原忠良", "aizu", "SS", "c. 1839–1844", "", "Signed 陸州住藤原忠良, 白石住忠良. The index gives no school; filed with Aizu by province and period. Hawley TAD302."],
 ["tadayoshi_izumo_showa", "Izumo Tadayoshi (忠善, Shōwa)", "雲州忠善", "gendai", "GD", "c. 1940–1989", "", "Signed 出雲國三成住川島忠善作. The index gives no school; filed with Gendaitō masters by province and period. Hawley TAD305."],
 ["tadayoshi_izumo_showa_tad306", "Izumo Tadayoshi (忠善, Shōwa, TAD306)", "雲州忠善鍛造之", "gendai", "GD", "c. 1943–1989", "", "Signed 雲州忠善鍛造之. The index gives no school; filed with Gendaitō masters by province and period. Hawley TAD306."],
 ["tadayoshi_izumo_showa_tad303", "Izumo Tadayoshi (忠善, Shōwa, TAD303)", "雲州川島忠善造之", "gendai", "GD", "c. 1966–1989", "", "Signed 雲州川島忠善造之. The index gives no school; filed with Gendaitō masters by province and period. Hawley TAD303."],
 ["tadayoshi_mino_wakasa_no_kami", "Mino Tadayoshi (忠善, Wakasa no Kami)", "美濃忠善", "owari", "SH", "c. 1688–1704", "", "Signed 若狭守藤原忠善於尾州作之. Also worked in Owari. The index gives no school; filed with Owari by province and period. Hawley TAD304."],
 ["tadayoshi_buzen_bunka", "Buzen Tadayoshi (忠恕)", "忠恕水心子", "suishinshi", "SS", "c. 1804–1818", "", "Signed 忠恕水心子. Index school: Suishinshi Masahide. Hawley TAD307."],
 ["tadayoshi_mino_juei", "Mino Tadayoshi (忠義)", "美濃忠義", "senjuin", "H", "c. 1182–1184", "", "Hawley TAD309."],
 ["tadayoshi_satsuma_shinshinto", "Satsuma Tadayoshi (忠義)", "薩摩忠義", "satsuma_ss", "SS GD", "c. 1781–1912", "", "Index school: Shimatsu. Hawley TAD311."],
 ["tadayoshi_owari_wakasa_no_kami", "Owari Tadayoshi (忠義, Wakasa no Kami)", "尾張忠義", "owari", "SH", "c. 1688–1704", "", "Signed 若狭守藤原忠義於尾州作之. The index notes he is the same smith as TAD304?. The index gives no school; filed with Owari by province and period. Hawley TAD312."],
 ["tadayoshi_yamato_juei", "Yamato Tadayoshi (忠義)", "大和忠義", "senjuin", "H", "c. 1182–1184", "", "Hawley TAD316."],
 ["kunihiro_chikuzen_kenmu", "Chikuzen Kunihiro (國弘)", "筑前住國弘", "sa", "NB", "c. 1334–1338", "", "Signed 筑前住國弘. The index gives no school; filed with Sa (Samonji) by province and period. Hawley KUN169."],
 ["kunihiro_etchu_oei", "Etchū Kunihiro (國弘)", "宇多國弘", "uda", "MO", "c. 1394–1466", "", "Signed 宇多國弘. Son and pupil of Kunifusa. Fujishiro jō-saku. Tōkō Taikan ¥3.8M. Hawley KUN172."],
 ["kunihiro_aomori_showa", "Aomori Kunihiro", "津輕住國廣", "gendai", "GD", "c. 1960–1989", "", "Signed 津輕住國廣. The index gives no school; filed with Gendaitō masters by province and period. Hawley KUN180."],
 ["kunihiro_echizen_yamashiro_no_kami", "Echizen Kunihiro (Yamashiro no Kami)", "山城守藤原國廣", "shimosaka", "SH", "c. 1624–1661", "", "Signed 山城守藤原國廣. Tōkō Taikan ¥2.5M. The index gives no school; filed with Echizen Shimosaka by province and period. Hawley KUN187."],
 ["kunihiro_fukuoka_showa", "Fukuoka Kunihiro", "柳川住國廣作", "gendai", "GD", "c. 1926–1989", "", "Signed 柳川住國廣作. The index gives no school; filed with Gendaitō masters by province and period. Hawley KUN189."],
 ["kunihiro_hizen_shoho", "Hizen Kunihiro", "肥前國住藤原國廣", "hizen", "SH", "c. 1644–1648", "", "Signed 肥前國住藤原國廣. Son and pupil of Hirosada. Fujishiro chūjō-saku. Tōkō Taikan ¥2.5M. Index school: Hizen Tadayoshi. Hawley KUN195."],
 ["kunihiro_kozuke_genna", "Kunihiro (Genna)", "國廣", "umetada", "SH", "c. 1615–1624", "", "Pupil of Kunihiro. Hawley KUN204."],
 ["kunihiro_sagami_showa", "Ema Kunihiro", "江間藤源次太夫國廣", "soshu", "KL", "c. 1313–1317", "", "Signed 江間藤源次太夫國廣. The index notes he is the same smith as Kunihiro 國弘. The index gives no school; filed with Sōshū (Kamakura) by province and period. Hawley KUN219."],
 ["kunihiro_sagami_genko", "Hasebe Kunihiro", "相州國廣", "hasebe", "KL NB", "c. 1331–1336", "", "Signed 相模國鎌倉住人長谷部國廣. Son of Kunimitsu 國光. Fujishiro sai-jō saku. Tōkō Taikan ¥10M. Hawley KUN220."],
 ["kunihiro_echizen_enpo", "Echizen Kunihiro (國博)", "越前住下坂國博", "shimosaka", "SH", "c. 1673–1681", "", "Signed 越前住下坂國博. Tōkō Taikan ¥2M. The index gives no school; filed with Echizen Shimosaka by province and period. Hawley KUN239."],
 ["sukesada_yamashiro_ryakuo", "Yamashiro Sukesada (助定)", "山城助定", "ayanokoji", "NB", "c. 1338–1342", "", "Index school: Ayanokōji. Hawley SUK434."],
 ["sukesada_bizen_kencho", "Bizen Sukesada (助貞)", "助貞", "kobizen", "KE KM KL", "c. 1249–1299", "", "Signed 助貞. Son of Sukezane. Tōkō Taikan ¥8M. Hawley SUK437."],
 ["sukesada_bizen_meitoku", "Bizen Sukesada (Meitoku)", "備前國住長船藤原祐定", "kozori", "NB MO", "c. 1390–1394", "", "Signed 備前國住長船藤原祐定, 備州長船祐定. Tōkō Taikan ¥4.5M. Hawley SUK779."],
 ["sukesada_bizen_oei", "Bizen Sukesada (Ōei)", "備前國住長船藤原祐定", "oei", "MO", "c. 1394–1429", "", "Signed 備前國住長船藤原祐定, 備州長船祐定. Tōkō Taikan ¥5M. The index gives no school; filed with Ōei Bizen by province and period. Hawley SUK780."],
 ["sukesada_bizen_choroku", "Bizen Sukesada (Chōroku)", "備州長船住祐定", "oei", "MO ML", "c. 1457–1487", "", "Signed 備州長船住祐定, 備前國住長船祐定. Tōkō Taikan ¥4.5M. The index gives no school; filed with Ōei Bizen by province and period. Hawley SUK781."],
 ["sukesada_bizen_sanzaemon", "Bizen Sukesada (Sanzaemon)", "備前祐定", "suebizen", "ML", "c. 1528–1532", "", "Signed 備前國住長船三左衛門尉祐定. Tōkō Taikan ¥6.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK799."],
 ["sukesada_bizen_sanzaemon_suk800", "Bizen Sukesada (Sanzaemon, SUK800)", "備前祐定", "suebizen", "ML", "c. 1528–1532", "", "Signed 備州長船三左衛門尉祐定, 備前國住長船左衛門尉祐定, 備前國住長船祐定. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK800."],
 ["sukesada_bizen_gorozaemon", "Bizen Sukesada (Gorōzaemon)", "備前祐定", "suebizen", "ML", "c. 1528–1532", "", "Signed 備前國長船住五郎左衛門尉祐定, 備州長船祐定. Tōkō Taikan ¥4M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK805."],
 ["sukesada_bizen_hachirojiro", "Bizen Sukesada (Hachirōjirō)", "備前祐定", "suebizen", "ML", "c. 1532–1555", "", "Signed 備前國住長船八郎次郎祐定作, 備前國住長船祐定. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK806."],
 ["sukesada_bizen_jirokuro", "Bizen Sukesada (Jirokurō)", "備前祐定", "suebizen", "ML", "c. 1532–1555", "", "Signed 備前國長船次郎九郎祐定作, 備前國長船祐定, 備州長船祐定. Fujishiro sai-jō saku. Tōkō Taikan ¥10M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK808."],
 ["sukesada_bizen_jinzaburo", "Bizen Sukesada (Jinzaburō)", "備前祐定", "suebizen", "ML", "c. 1532–1550", "", "Signed 備前國住長船神三郎祐定作, 備前國住長船祐定. Fujishiro K609. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK813."],
 ["sukesada_bizen_shichibei", "Bizen Sukesada (Shichibei)", "備前祐定", "suebizen", "ML", "c. 1532–1555", "", "Signed 備前國長船高木七兵衛尉祐定. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK814."],
 ["sukesada_bizen_hikobei", "Bizen Sukesada (Hikobei)", "備前祐定", "suebizen", "ML", "c. 1532–1555", "", "Signed 備前國住長船彦兵衛尉祐定, 備前國住長船祐定, 備州長船祐定. Tōkō Taikan ¥6.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK827."],
 ["sukesada_bizen_hachiro", "Bizen Sukesada (Hachirō)", "備前祐定", "suebizen", "ML", "c. 1534–1555", "", "Signed 備前國福岡八郎尉祐定作. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK818."],
 ["sukesada_bizen_yozaemon", "Bizen Sukesada (Yozaemon)", "備前祐定", "suebizen", "ML", "c. 1558–1563", "", "Signed 備前國住長船輿左衛門尉祐定, 備前國住長船祐定, 備州長船祐定. Fujishiro K605. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK835."],
 ["sukesada_bizen_yosozaemon", "Bizen Sukesada (Yosōzaemon)", "備前祐定", "suebizen", "ML", "c. 1570–1573", "", "Signed 備前國住長船輿三左衛門尉祐定. The index notes he is the same smith as Sukemitsu 祐光. Tōkō Taikan ¥7M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK843."],
 ["sukesada_bizen_shichiroemon", "Bizen Sukesada (Shichirōemon)", "備前祐定", "suebizen", "ML", "c. 1573–1592", "", "Signed 備前國住長船七郎衛門尉祐定作, 備前國住長船祐定, 備前國長船中川七郎衛門尉祐定作. Tōkō Taikan ¥3.8M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK844."],
 ["sukesada_bizen_shichiroemon_suk846", "Bizen Sukesada (Shichirōemon, SUK846)", "備前祐定", "suebizen", "ML", "c. 1573–1592", "", "Signed 備前國住長船七郎右衛門尉祐定, 備前國住長船祐定. Tōkō Taikan ¥4.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK846."],
 ["sukesada_bizen_shinjuro", "Bizen Sukesada (Shinjūrō)", "備前祐定", "suebizen", "ML", "c. 1573–1585", "", "Signed 備前國住長船新十郎祐定, 備州長船新十郎祐定作. Fujishiro jō-saku. Tōkō Taikan ¥5.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK847."],
 ["sukesada_bizen_toshiro", "Bizen Sukesada (Tōshirō)", "備前國長船藤四郎祐定", "suebizen", "ML", "c. 1573–1592", "", "Signed 備前國長船藤四郎祐定, 備前國住長船祐定, 備州長船祐定. Tōkō Taikan ¥5.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK848."],
 ["sukesada_bizen_yosozaemon_suk851", "Bizen Sukesada (Yosōzaemon, SUK851)", "備前祐定", "suebizen", "ML", "c. 1573–1592", "", "Signed 備前國長船住輿三左衛門尉祐定. Fujishiro K604. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK851."],
 ["sukesada_bizen_jirokuro_suk859", "Bizen Sukesada (Jirokurō, SUK859)", "備前祐定", "suebizen", "ML", "c. 1590–1592", "", "Signed 備前國長船祐定次郎九郎作之, 備州長船祐定. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK859."],
 ["sukesada_bizen_hikobei_suk860", "Bizen Sukesada (Hikobei, SUK860)", "備前祐定", "suebizen", "ML", "c. 1590–1592", "", "Signed 備前國住長船彦兵衛尉祐定於阿州三好郡作之. Tōkō Taikan ¥4.5M. The index gives no school; filed with Sue-Bizen by province and period. Hawley SUK860."],
 ["sukesada_bizen_jirosaburo", "Bizen Sukesada (Jirōsaburō)", "備前祐定", "ishido", "SH", "c. 1596–1615", "", "Signed 備前國長船住次郎三郎源祐定, 備前國住人長船源次郎三郎尉祐定作. Tōkō Taikan ¥3M. The index gives no school; filed with Ishidō by province and period. Hawley SUK871."],
 ["sukesada_bizen_jirosaburo_suk875", "Bizen Sukesada (Jirōsaburō, SUK875)", "備前祐定", "ishido", "SH", "c. 1596–1615", "", "Signed 備前國住人長船源次郎三郎尉祐定作. The index gives no school; filed with Ishidō by province and period. Hawley SUK875."],
 ["sukesada_bizen_shichibei_suk887", "Bizen Sukesada (Shichibei, SUK887)", "備前祐定", "ishido", "SH", "c. 1615–1644", "", "Signed 備前國長船住七兵衛尉祐定作, 備前國住長船七兵衛尉祐定作, 備前國住長船祐定作. Fujishiro jō-saku. Tōkō Taikan ¥3.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK887."],
 ["sukesada_bizen_shichibei_suk879", "Bizen Sukesada (Shichibei, SUK879)", "備前祐定", "ishido", "SH", "c. 1624–1644", "", "Signed 備前國住長船七兵衛尉祐定作. The index gives no school; filed with Ishidō by province and period. Hawley SUK879."],
 ["sukesada_bizen_genbei", "Bizen Sukesada (Genbei)", "備前祐定", "ishido", "SH", "c. 1624–1648", "", "Signed 備前國住長船住源兵衛尉祐定. Tōkō Taikan ¥3.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK882."],
 ["sukesada_bizen_genzaemon", "Bizen Sukesada (Genzaemon)", "備前祐定", "ishido", "SH", "c. 1624–1652", "", "Signed 備前國長船住源左衛門尉祐定作, 備州長船住横山源左衛門尉祐定, 備前國長船住祐定. Fujishiro jō-saku. Tōkō Taikan ¥3.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK885."],
 ["sukesada_bizen_keian", "Bizen Sukesada (Keian)", "備前祐定", "ishido", "SH", "c. 1648–1652", "", "Fujishiro chūjō-saku. Tōkō Taikan ¥3M. The index gives no school; filed with Ishidō by province and period. Hawley SUK886."],
 ["sukesada_bizen_yozaemon_suk888", "Bizen Sukesada (Yozaemon, SUK888)", "備前祐定", "ishido", "SH", "c. 1661–1673", "", "Signed 永正九代末葉備前國長船住輿左衛門尉祐定, 備前國長船輿三左衛門尉祐定, 備州長船祐定於姫路造之. Tōkō Taikan ¥3M. The index gives no school; filed with Ishidō by province and period. Hawley SUK888."],
 ["sukesada_bizen_heizaemon", "Bizen Sukesada (Heizaemon)", "備前祐定", "ishido", "SH", "c. 1661–1673", "", "Signed 備前國長船住横山平左衛門祐定. Son of Gensaemon Sukesada 源左衛門祐定. Tōkō Taikan ¥2.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK892."],
 ["sukesada_bizen_kozuke_daijo", "Bizen Sukesada (Kōzuke Daijō)", "備前祐定", "ishido", "SH", "c. 1661–1673", "", "Signed 備前國長船住横山上野大掾藤原祐定, 横山上野大掾藤原祐定, 備前國長船住横山藤原祐定. Son of Sukesada. Fujishiro jō-saku. Tōkō Taikan ¥3M. The index gives no school; filed with Ishidō by province and period. Hawley SUK893."],
 ["sukesada_bizen_kawachi_no_kami", "Bizen Sukesada (Kawachi no Kami)", "河内守源祐定", "ishido", "SH", "c. 1688–1704", "", "Signed 河内守源祐定, 備前國住長船河内守源祐定, (菊紋 一) 河内守祐定. Son of Sozoemon no Jō. Fujishiro jō-saku. Tōkō Taikan ¥3.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK899."],
 ["sukesada_bizen_kawachi_no_kami_suk902", "Bizen Sukesada (Kawachi no Kami, SUK902)", "河内守源祐定", "ishido", "SH", "c. 1688–1704", "", "Signed 河内守源祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK902."],
 ["sukesada_bizen_genbei_suk903", "Bizen Sukesada (Genbei, SUK903)", "備前祐定", "ishido", "SH", "c. 1688–1704", "", "Signed 備州長船住人横山源兵衛尉祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK903."],
 ["sukesada_bizen_yamato_daijo", "Bizen Sukesada (Yamato Daijō)", "大和大掾藤原祐定", "ishido", "SH", "c. 1711–1716", "", "Signed 大和大掾藤原祐定, 備前國長船住祐定, 備前國長船住鍛冶正統大和大掾藤原祐定. The index notes he is the same smith as Sukenobu 祐信. Tōkō Taikan ¥2.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK910."],
 ["sukesada_bizen_genpachiro", "Bizen Sukesada (Genpachirō)", "備前祐定", "ishido", "SH", "c. 1716–1736", "", "Signed 備前國長船住横山源八郎藤原祐定作, 備前國住横山祐定. Tōkō Taikan ¥2M. The index gives no school; filed with Ishidō by province and period. Hawley SUK912."],
 ["sukesada_bizen_hachiroemon", "Bizen Sukesada (Hachirōemon)", "備前國長船住祐定", "ishido", "SH", "c. 1716–1736", "", "Signed 備前國長船住祐定, 横山八郎右衛門尉祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK916."],
 ["sukesada_bizen_gennoshin", "Bizen Sukesada (Gennoshin)", "備前祐定", "ishido", "SH", "c. 1716–1736", "", "Signed 備前長船住横山源之進祐定, 備前國長船住横山源左衛門祐定, 備州長船住横山源之進藤原祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK918."],
 ["sukesada_bizen_kawachi_no_kami_suk919", "Bizen Sukesada (Kawachi no Kami, SUK919)", "備前祐定", "ishido", "SH", "c. 1736–1741", "", "Signed 河内守祐定備前國長船住. Tōkō Taikan ¥2M. The index gives no school; filed with Ishidō by province and period. Hawley SUK919."],
 ["sukesada_bizen_chunoshin", "Bizen Sukesada (Chūnoshin)", "備前祐定", "ishido", "SH", "c. 1736–1741", "", "Signed 備前國長船住忠之進藤原祐定. Tōkō Taikan ¥2.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK921."],
 ["sukesada_bizen_horeki", "Bizen Sukesada (Hōreki)", "備前國長船住人祐定", "ishido", "SH", "c. 1751–1764", "", "Signed 備前國長船住人祐定, 備前國長船住祐定, 備前國長船住藤原祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK920."],
 ["sukesada_bizen_horeki_suk926", "Bizen Sukesada (Hōreki, SUK926)", "備州長船住祐定", "ishido", "SH", "c. 1751–1764", "", "Signed 備州長船住祐定. The index notes he is the same smith as Toshitsugu 壽次. The index gives no school; filed with Ishidō by province and period. Hawley SUK926."],
 ["sukesada_bizen_horeki_suk927", "Bizen Sukesada (Hōreki, SUK927)", "備前國長船住祐定", "ishido", "SH", "c. 1751–1764", "", "Signed 備前國長船住祐定. The index notes he is the same smith as Toshimitsu 壽光. Tōkō Taikan ¥2.5M. The index gives no school; filed with Ishidō by province and period. Hawley SUK927."],
 ["sukesada_bizen_yasujiro", "Bizen Sukesada (Yasujirō)", "備前祐定", "ishido", "SH", "c. 1751–1764", "", "Signed 備前國住横山安次郎藤原祐定. Tōkō Taikan ¥2M. The index gives no school; filed with Ishidō by province and period. Hawley SUK933."],
 ["sukesada_bizen_shichibei_suk924", "Bizen Sukesada (Shichibei, SUK924)", "備前國長船住横山祐定", "ishido", "SH SS", "c. 1772–1781", "", "Signed 備前國長船住横山祐定, 備州長船住横山七兵衛祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK924."],
 ["sukesada_bizen_anei", "Bizen Sukesada (Anei)", "備前國長船住祐定", "ishido", "SH SS", "c. 1772–1804", "", "Signed 備前國長船住祐定, 備州國長船住祐定. The index gives no school; filed with Ishidō by province and period. Hawley SUK932."],
 ["sukesada_bizen_genpachiro_suk913", "Bizen Sukesada (Genpachirō, SUK913)", "備前祐定", "suishinshi", "SS", "c. 1781–1789", "", "Signed 備前國住横山源八郎祐定. The index gives no school; filed with Suishinshi by province and period. Hawley SUK913."],
 ["sukesada_bizen_shichibei_suk944", "Bizen Sukesada (Shichibei, SUK944)", "備前祐定", "suishinshi", "SS", "c. 1789–1818", "", "Signed 備前國長船住七兵衛祐定. The index gives no school; filed with Suishinshi by province and period. Hawley SUK944."],
 ["sukesada_bizen_bunka", "Bizen Sukesada (Bunka)", "備前國長船住祐定", "suishinshi", "SS", "c. 1804–1818", "", "Signed 備前國長船住祐定. Tōkō Taikan ¥2.8M. The index gives no school; filed with Suishinshi by province and period. Hawley SUK940."],
 ["sukesada_bizen_bunka_suk942", "Bizen Sukesada (Bunka, SUK942)", "備前國長船住祐定", "suishinshi", "SS", "c. 1804–1818", "", "Signed 備前國長船住祐定. The index gives no school; filed with Suishinshi by province and period. Hawley SUK942."],
 ["sukesada_bizen_yasunoshin", "Bizen Sukesada (Yasunoshin)", "備前祐定", "suishinshi", "SS", "c. 1818–1830", "", "Signed 備前國長船住安之進祐定. The index notes he is the same smith as Norinaga 則長. The index gives no school; filed with Suishinshi by province and period. Hawley SUK936."],
 ["sukesada_bizen_ansei", "Bizen Sukesada (Ansei)", "備前祐定", "suishinshi", "SS", "c. 1854–1860", "", "Signed 友成五十六孫横山祐定作. Son of Sukehira 祐平. The index gives no school; filed with Suishinshi by province and period. Hawley SUK939."],
 ["sukesada_bizen_ansei_suk945", "Bizen Sukesada (Ansei, SUK945)", "備前長船住祐定", "suishinshi", "SS", "c. 1854–1860", "", "Signed 備前長船住祐定. The index notes he is the same smith as Sukenaga 祐永. Son of Sukehira. Fujishiro S491. The index gives no school; filed with Suishinshi by province and period. Hawley SUK945."],
 ["sukesada_bizen_senryushi", "Bizen Sukesada (Senryūshi)", "備前長船潜龍子祐定", "gendai", "GD", "c. 1921–1926", "", "Signed 備前長船潜龍子祐定, 備陽長船鍛冶正統横山元之進祐定. The index notes he is the same smith as Suketada 祐忠. The index gives no school; filed with Gendaitō masters by province and period. Hawley SUK946."],
 ["kanesada_yamato_eitoku", "Yamato Kanesada (包定, Eitoku)", "大和包定", "tegai", "NB", "c. 1381–1384", "", "Tōkō Taikan ¥4.5M. Hawley KAN265."],
 ["kanesada_yamato_oei", "Yamato Kanesada (包定, Ōei)", "大和包定", "tegai", "MO", "c. 1394–1428", "", "Hawley KAN266."],
 ["kanesada_yamato_kakitsu", "Yamato Kanesada (包定, Kakitsu)", "大和住包定作", "tegai", "MO", "c. 1441–1444", "", "Signed 大和住包定作. Hawley KAN267."],
 ["kanesada_yamato_eisho", "Yamato Kanesada (包定, Eishō)", "大和國南都住藤原包定", "tegai", "ML", "c. 1504–1521", "", "Signed 大和國南都住藤原包定, 和州住包定. Tōkō Taikan ¥3.5M. Hawley KAN269."],
 ["kanesada_bizen_eikyo", "Bizen Kanesada (包貞, Eikyō)", "備前國包貞", "oei", "MO ML", "c. 1429–1467", "", "Signed 備前國包貞. The index gives no school; filed with Ōei Bizen by province and period. Hawley KAN274."],
 ["kanesada_bizen_kyoroku", "Bizen Kanesada (包貞, Kyōroku)", "備州長船包貞", "suebizen", "ML", "c. 1528–1532", "", "Signed 備州長船包貞. The index gives no school; filed with Sue-Bizen by province and period. Hawley KAN275."],
 ["kanesada_mino_tenmon", "Mino Kanesada (包貞)", "濃州関住包貞", "sueseki", "ML", "c. 1532–1555", "", "Signed 濃州関住包貞. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN279."],
 ["kanesada_settsu_echigo_no_kami", "Settsu Kanesada (包貞, Echigo no Kami)", "越後守藤原包貞", "osaka", "SH", "c. 1648–1673", "", "Signed 越後守藤原包貞, 攝州大阪住越後守包貞, 攝州住藤原包貞. Pupil of Kanemichi. Tōkō Taikan ¥4M. The index gives no school; filed with Osaka shintō by province and period. Hawley KAN280."],
 ["kanesada_settsu_echigo_no_kami_kan281", "Settsu Kanesada (包貞, Echigo no Kami, KAN281)", "越後守包貞", "osaka", "SH", "c. 1673–1684", "", "Signed 越後守包貞, 越後守包貞, 越後守包貞. Pupil of Kaneyasu 包保. Tōkō Taikan ¥8.5M. The index gives no school; filed with Osaka shintō by province and period. Hawley KAN281."],
 ["kanesada_settsu_echigo_no_kami_kan282", "Settsu Kanesada (包貞, Echigo no Kami, KAN282)", "越後守包貞", "osaka", "SH", "c. 1684–1688", "", "Signed 越後守包貞. The index gives no school; filed with Osaka shintō by province and period. Hawley KAN282."],
 ["kanesada_yamato_genko", "Yamato Kanesada (包貞, Genkō)", "大和國住包貞", "tegai", "KL NB", "c. 1321–1361", "", "Signed 大和國住包貞. Tōkō Taikan ¥5.5M. Hawley KAN284."],
 ["kanesada_yamato_choroku", "Yamato Kanesada (包貞, Chōroku)", "大和包貞", "tegai", "MO", "c. 1459–1460", "", "Tōkō Taikan ¥5M. Hawley KAN285."],
 ["kanesada_yamato_bunmei", "Yamato Kanesada (包貞, Bunmei)", "南都住藤原包貞", "tegai", "ML", "c. 1469–1501", "", "Signed 南都住藤原包貞, 大和國藤原包貞. Fujishiro jō-saku. Hawley KAN286."],
 ["kanesada_mino_kyoho", "Mino Kanesada (金定)", "野田五郎藤原金定", "owari", "SH", "c. 1716–1736", "", "Signed 野田五郎藤原金定. The index notes he is the same smith as Kinmichi KIN41. The index gives no school; filed with Owari by province and period. Hawley KAN533."],
 ["kanesada_bungo_tensho", "Bungo Kanesada (金貞)", "高田金貞", "takada", "ML", "c. 1574–1592", "", "Signed 高田金貞. Hawley KAN534."],
 ["kanesada_echizen_enpo", "Echizen Kanesada", "上野守藤原兼定", "shimosaka", "SH", "c. 1673–1681", "", "Signed 上野守藤原兼定. Fujishiro chūjō-saku. Tōkō Taikan ¥1.8M. The index gives no school; filed with Echizen Shimosaka by province and period. Hawley KAN2010."],
 ["kanesada_mino_izumi_no_kami", "Kanesada (1st, Oya-Kanesada)", "濃州關住兼定", "sueseki", "ML", "c. 1469–1487", "", "Signed 濃州關住兼定, 兼定作, 和泉守藤原兼定. Fujishiro jō-saku. Tōkō Taikan ¥5M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2022."],
 ["kanesada_mino_tenmon_kan2040", "Mino Kanesada (Tenmon)", "濃州關住兼定", "sueseki", "ML", "c. 1532–1555", "", "Signed 濃州關住兼定. The index notes he is the same smith as Toshitaka 利隆. Fujishiro jōjō-saku. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2040."],
 ["kanesada_mino_izumi_no_kami_kan2041", "Mino Kanesada (Izumi no Kami)", "濃州清水住和泉守兼定", "sueseki", "ML", "c. 1555–1573", "", "Signed 濃州清水住和泉守兼定, 濃州関住兼定作, 濃州関住兼定三品角左衛門尉作之. Tōkō Taikan ¥3M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2041."],
 ["kanesada_mino_eiroku", "Mino Kanesada (Eiroku)", "赤坂住兼定", "sueseki", "ML", "c. 1558–1570", "", "Signed 赤坂住兼定. Tōkō Taikan ¥2M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2044."],
 ["kanesada_mino_eiroku_kan2025", "Ōshū Kanesada (Eiroku)", "奥州住兼定", "sueseki", "ML", "c. 1560–1570", "", "Signed 奥州住兼定. Also worked in Iwashiro. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2025."],
 ["kanesada_mino_tensho", "Mino Kanesada (Tensho)", "美濃兼定", "sueseki", "ML", "c. 1573–1592", "", "Tōkō Taikan ¥2M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2048."],
 ["kanesada_mino_izumi_no_kami_kan2049", "Mino Kanesada (Izumi no Kami, KAN2049)", "濃州清水住兼定", "owari", "SH", "c. 1596–1624", "", "Signed 濃州清水住兼定, 濃州清水住和泉守兼定. Tōkō Taikan ¥2M. The index gives no school; filed with Owari by province and period. Hawley KAN2049."],
 ["kanesada_mutsu_omi_daijo", "Aizu Kanesada (Ōmi Daijō)", "奥州会津住兼定", "aizu", "SH", "c. 1624–1644", "", "Signed 奥州会津住兼定, 近江大掾藤原兼定. Tōkō Taikan ¥2M. The index gives no school; filed with Aizu by province and period. Hawley KAN2027."],
 ["kanesada_mutsu_kanei", "Aizu Kanesada (Kan’ei)", "奥州会津住兼定作", "aizu", "SH", "c. 1627–1644", "", "Signed 奥州会津住兼定作. Pupil of Kanesada. Fujishiro S62. The index gives no school; filed with Aizu by province and period. Hawley KAN2028."],
 ["kanesada_mutsu_omi_daijo_kan2030", "Aizu Kanesada (Ōmi Daijō nyūdō)", "奥州兼定", "aizu", "SH", "c. 1661–1704", "", "Signed 奥州会津住近江大掾藤原兼定入道, 近江大掾藤原兼定, 奥州住兼定. Pupil of Kanesada. Fujishiro chūjō-saku. Tōkō Taikan ¥2.5M. Index school: Seki. Hawley KAN2030."],
 ["kanesada_mutsu_izumo_no_kami", "Aizu Kanesada (Izumo no Kami)", "奥州兼定", "aizu", "SS GD", "c. 1854–1885", "", "Signed 会津住古河出雲守守兼定, 陸奥会津住兼定, 奥州住兼定. Fujishiro jō-saku. Tōkō Taikan ¥3.8M. The index gives no school; filed with Aizu by province and period. Hawley KAN2036."],
 ["kanesada_mino_uemon", "Mino Kanesada (兼貞, Uemon)", "美濃兼貞", "sueseki", "MO", "c. 1414–1444", "", "Signed 美濃國住人右衛門尉兼貞. Pupil of Masamitsu. Tōkō Taikan ¥3.5M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2080."],
 ["kanesada_mino_bunmei", "Mino Kanesada (兼貞, Bunmei)", "兼貞", "sueseki", "ML", "c. 1469–1487", "", "Signed 兼貞. Tōkō Taikan ¥3.5M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2083."],
 ["kanesada_mino_eisho", "Mino Kanesada (兼貞, Eishō)", "兼貞", "sueseki", "ML", "c. 1504–1521", "", "Signed 兼貞. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2086."],
 ["kanesada_mino_izumi_no_kami_kan2088", "Mino Kanesada (兼貞, Izumi no Kami)", "和泉守兼貞作", "sueseki", "ML", "c. 1504–1532", "", "Signed 和泉守兼貞作, 関兼貞作, 濃州住兼貞. Pupil of Kanesada. Tōkō Taikan ¥3M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2088."],
 ["kanesada_mino_taiei", "Mino Kanesada (兼貞, Taiei)", "濃州住兼貞", "sueseki", "ML", "c. 1521–1528", "", "Signed 濃州住兼貞. Pupil of Kanesada. Tōkō Taikan ¥3.5M. The index gives no school; filed with Sue-Seki by province and period. Hawley KAN2087."],
 ["kanesada_mino_kanei", "Mino Kanesada (兼貞, Kanei)", "濃州関住兼貞", "owari", "SH", "c. 1624–1644", "", "Signed 濃州関住兼貞. Tōkō Taikan ¥2M. The index gives no school; filed with Owari by province and period. Hawley KAN2094."]
]

EDGES = [
 ["tadayoshi5", "tadayoshi_hizen_omi_no_kami", "f"],
 ["tadayoshi_hizen_omi_no_kami", "tadayoshi_hizen_omi_daijo", "f"],
 ["tadayoshi8", "tadayoshi_hizen_meiji", "f"],
 ["tadayoshi8", "tadayoshi_hizen_meiji_tad297", "s"],
 ["tadayoshi_kaga_kanei", "tadayoshi_kaga_enpo", "s"],
 ["sukesada_bizen_keian", "sukesada_bizen_kozuke_daijo", "f"],
 ["kanesada_mutsu_omi_daijo", "kanesada_mutsu_kanei", "s"],
 ["kanesada_shinto", "kanesada_mutsu_omi_daijo_kan2030", "s"],
 ["kanesada_hachiya", "kanesada_mino_izumi_no_kami_kan2088", "s"],
 ["kanesada_mino_izumi_no_kami_kan2088", "kanesada_mino_taiei", "s"],
 ["kanesada_mino_izumi_no_kami", "nosada", "f"]
]

def main():
    C = dict(ensure_ascii=False, separators=(',', ':'))
    S = json.load(open('data/smiths.json')); ids = {r[0] for r in S}
    sch = {c['id'] for c in json.load(open('data/schools.json'))}
    L = json.load(open('data/lineage.json')); have = {frozenset(e[:2]) for e in L['edges']}
    n = 0
    for r in ROWS:
        assert len(r) == 8 and r[3] in sch, r
        if r[0] not in ids: S.append(r); ids.add(r[0]); n += 1
    ne = 0
    for e in EDGES:
        assert e[0] in ids and e[1] in ids, e
        if frozenset(e[:2]) not in have: L['edges'].append(e); have.add(frozenset(e[:2])); ne += 1
    open('data/smiths.json', 'w').write('[\n' + ',\n'.join(json.dumps(r, **C) for r in S) + '\n]\n')
    open('data/lineage.json', 'w').write(json.dumps(L, **C))
    print(f'smiths +{n} = {len(S)}; edges +{ne} = {len(L["edges"])}')

main()
