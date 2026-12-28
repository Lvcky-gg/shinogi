#!/usr/bin/env python3
"""Stories from public-domain books at the National Diet Library, read from the library's text layer, and from two web sources:
Takase Shinkyō (pen name Ukō), Tōken-dan, 1910: https://dl.ndl.go.jp/pid/854220
Kenwaroku, 1912, talks given from 1898 by Betsuyaku Nariyoshi (vol. 1) and Imamura Chōga (vol. 2): https://dl.ndl.go.jp/pid/854113 and 854114
Takase (pen name Ukō Inshi), Shōchū Tōken Meibutsu-chō, 1919, the annotated Kyōhō register of famous swords: https://dl.ndl.go.jp/pid/951684
Takase (Ukō Inshi), Eiyū to Haitō, 1912: https://dl.ndl.go.jp/pid/946231 and Tōken Isseki-wa, 1915: https://dl.ndl.go.jp/pid/955044
Nōshū Seki-den, 1939, pamphlet of the Nōshū Nihontō forge at Seki: https://dl.ndl.go.jp/pid/1097527
Further books (1905–1942) are listed in BOOK below.
Suekane Toshihiko on the Shimazu Masamune, Kyoto National Museum Bulletin 37 (ref k); Wikipedia (English), Masamune (ref e). Facts only, reworded.
New named swords live in tools/kenwa_new.tsv (kanji | romaji | smith id or @school:maker text | type | designation | holder | ref | a (1 unsigned or attributed, u not recorded) | lost), notes in tools/kenwa_notes.tsv. Run tools/add_named.py first if both are run. Every run removes what this script added before and adds the file again. Run from repo root: python3 tools/add_kenwa.py
"""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BOOK = {'t': ('tdn', 854220, 'Takase Shinkyō (pen name Ukō, 高瀨羽皐), Tōken-dan (刀劍談), 1910'),
        '1': ('kw1', 854113, 'Betsuyaku Nariyoshi, Kenwaroku (劍話錄), vol. 1, 1912'),
        '2': ('kw2', 854114, 'Imamura Chōga, Kenwaroku (劍話錄), vol. 2, 1912'),
        'm': ('mbk', 951684, 'Ukō Inshi (羽皐隠史), Shōchū Tōken Meibutsu-chō (詳註刀剣名物帳), 1919'),
        'h': ('eih', 946231, 'Ukō Inshi (羽皐隠史, Takase Shinkyō), Eiyū to Haitō (英雄と佩刀), 1912'),
        'w': ('tiw', 955044, 'Ukō Inshi (羽皐隠史, Takase Shinkyō), Tōken Isseki-wa (刀剣一夕話), 1915'),
        's': ('nsd', 1097527, 'Nōshū Seki-den (濃州関伝: 日本刀に就て), 1939'),
        'a': ('ssz', 1189019, 'Matsudaira Yorihira, Shūsō Zassan (秋霜雑纂), vol. 1, 1932, extracts from older books'),
        'b': ('uks', 1069185, 'Uchida Soten, Kinnō Nihontō no Kenkyū (勤皇日本刀の研究), 1942'),
        'c': ('hkj', 1123720, 'Heki Ken, Kanō Kyōdo Jii (加能郷土辞彙), 1942'),
        'd': ('hnt', 1125212, 'Hon’ami Kōson, Nihontō Taikan (日本刀大観), vol. 2, 1942'),
        'f': ('sjs', 909611, 'Satō Toratarō, Shinano Jinbutsu-shi (信濃人物志), 1922'),
        'g': ('szh', 959048, 'Ishikawa Jisan, Shōzen Hyakuwa (彰善百話), 1917'),
        'i': ('iwk', 1024213, 'Iwate-ken Meishi Shōzōroku (岩手県名士肖像録), 1930'),
        'j': ('tkj', 991117, 'Tokugawa Jikki (徳川実紀), Kokushi Taikei edition, vol. 10, 1905'),
        'l': ('thk', 1263478, 'Tokyo Imperial Household Museum, reopening catalogue no. 6, 1938'),
        'n': ('itz', 2563525, 'Itsukushima Zue (厳島図会)'),
        'o': ('chs', 784665, 'Ministry of Home Affairs, Chihō Gyōsei Shiryō Shōkan (地方行政史料小鑑), 1911'),
        'p': ('tsk', 967139, 'Okamoto Nobufuru (岡本信古), Tosa no Kuni Tōkō-den (土佐国刀工伝), in Tosa Bunko 2-1, 1916'),
        'q': ('nmt', 1235420, 'Maeda Toshiyasu (前田稔靖), Nihontō Monogatari (日本刀物語), 1935'),
        'r': ('nmk', 1053423, 'Kojima Mokukanjin (小島沐冠人), Nihontō Monogatari (日本刀物語), 1937'),
        'u': ('tzw', 1018779, 'Murotsu Geitarō (室津鯨太郎), Tōken Zatsuwa (刀剣雑話), 1925'),
        'fg': ('fsn', 1125196, 'Fujishiro Yoshio, Shintō-shū (新刀集), Tokyo, 1943'),
        'so': ('sot', 1174361, 'Uchida Soten and Kashima Isao, Shintō Oshigata-shū (新刀押象集), vol. 2, Osaka, 1935'),
        'v': ('sog', 1174337, 'Uchida Soten and Kashima Isao, Shintō Oshigata-shū (新刀押象集), vol. 1, Osaka, 1935'),
        'y': ('ksz', 1126926, 'Takase Shinkyō (ed.), Zoku Kantō Shūsei (續鑑刀集成), Tokyo, 1929; here Ōmura Kaboku, Tōken Hihō (刀劍秘寶), 1684, Ijichi Masayoshi, Tōshō Masayoshi Mondō (刀匠正良問答), 1775, and Wakabayashi Tōsui, Keichō irai Shintō Mondō (慶長以來新刀問答), 1799'),
        'kd': ('kdt', 1182300, 'Chūō Tōken-kai (ed.), Kudan Tōken Dansō (九段刀劍談叢), vol. 1, 1926; here the lectures of Imamura Chōga'),
        'kj': ('kjo', 1144559, 'Osaka Tōken-kai (ed.), Kajihei Shingi Oshigata (かぢ平真偽押形), 1936'),
        'tj': ('tjt', 936739, 'Shimizu Kitsuson (清水橘村), Tōken Jiten (刀剣辞典), 1915'),
        'op': ('opl', 1207670, 'Osaka Tōken-kai, Tōken Kakakuchō (刀剣価格帳), a price list of some 3,600 smiths, 1936'),
        'jj': ('djj', 969142, 'Dai Nihon Jinmei Jisho (大日本人名辞書), biographical dictionary, new edition, 1926'),
        'kk': ('htk', 954725, 'Hon’ami Kōson, Shūchin Tōken Kenkyū (袖珍刀剣研究), 1914'),
        'da': ('hno', 1125193, 'Hon’ami Kōson, Nihontō Taikan (日本刀大観), vol. 1, 1942'),
        'ty2': ('tsb', 1266644, 'Tsuchiya Harunao, Tsuchiya Oshigata (土屋押形), middle part, 1926'),
        'ty3': ('tsc', 1266646, 'Tsuchiya Harunao, Tsuchiya Oshigata (土屋押形), last part, 1926'),
        'kzo': ('koy', 1183668, "Hon'ami Kōzan, Kōzan Oshigata (光山押形), vol. Ken (printed 1917–18)"),
        'okn': ('okn', 772582, 'Kanzawa Tokō (神沢杜口), Okinagusa (翁草), late Edo miscellany, vol. 15 of the 1906 edition'),
        'hck': ('hck', 2563723, 'Kamata Natae, Honchō Kajikō (本朝鍛冶考), 1796, here the 1851 printing, part 2 of the library’s set'),
        'kz1': ('kz1', 2590754, 'Kotō Oshigata (古刀押形), scroll 1, unsigned drawings that count their dates to 1845'),
        'kz2': ('kz2', 2590755, 'Kotō Oshigata (古刀押形), scroll 2, unsigned drawings that count their dates to 1845'),
        'kz3': ('kz3', 2590756, 'Kotō Oshigata (古刀押形), scroll 3, unsigned drawings that count their dates to 1845'),
        'yma': ('yma', 2590576, 'Yamada Genroku Yoshisada, Tōken Oshigata (刀劔押形), vol. 1, rubbings of tangs, 1825'),
        'ymb': ('ymb', 2590577, 'Yamada Genroku Yoshisada, Tōken Oshigata (刀劔押形), vol. 2, rubbings of tangs, 1824–25'),
        'ymd': ('ymd', 2590579, 'Yamada family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 4, rubbings of tangs and notes on cutting tests, 1841–42'),
        'yme': ('yme', 2590580, 'Yamada family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 5, rubbings of tangs and notes on cutting tests, 1842–43'),
        'ymf': ('ymf', 2590581, 'Yamada family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 6, rubbings of tangs and notes on cutting tests, 1844'),
        'ymg': ('ymg', 2590582, 'Yamada family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 7, rubbings of tangs pasted in, 1840s'),
        'ymi': ('ymi', 2590584, 'Yamada family, Tōken Oshigata (刀劔押形), vol. 9, rubbings of tangs, 1840s–1852'),
        'ymj': ('ymj', 2590585, 'Yamada family, Tōken Oshigata (刀劔押形), vol. 10, rubbings of tangs and notes on cutting tests, 1846–1849'),
        'ymk': ('ymk', 2590586, 'Yamada family, Tōken Oshigata (刀劔押形), vol. 11, rubbings of tangs and notes on cutting tests, 1840s'),
        'yms': ('yms', 2590594, 'Yamada family, Tōken Oshigata (刀劔押形), vol. 19, notes on cutting tests with tangs drawn, 1848–52'),
        'ymt': ('ymt', 2590595, 'Yamada family, Tōken Oshigata (刀劔押形), vol. 20, rubbings of tangs pasted in'),
        'kbj': ('kbj', 926897, 'Kibi Kajikō Keifu (吉備鍛冶工系譜), genealogies of the Bizen, Bitchū and Bingo smiths, 1916'),
        'khs': ('kssh', 951154, "Hon'ami Kōho (attributed by the 1913 editor), Kūchūsai Hidensho (空中齋祕傳書), colophon dated 1653, printed in Ukō Inshi (ed.), Kantō Shūsei (鑑刀集成), 1913"),
        'umt': ('umt', 1183661, 'Umetada Meikan (埋忠銘鑑), tangs drawn by the Umetada workshop of Kyoto, mostly in the early 1600s, printed 1917'),
        'kgj': ('kgj', 1227836, 'Kagawa-ken Jinja-shi (香川県神社誌), vol. 1, 1938'),
        'kgk': ('kgk', 1043830, 'Sanuki Kagawa-gun Shi (讃岐香川郡志), 1944'),
        'skg': ('skg', 1177091, 'Kokon Sanuki Meishō Zue (古今讃岐名勝図絵), 1930'),
        'sjm': ('sjm', 1122060, 'Sanuki Jinmei Jisho (讃岐人名辞書), 1928'),
        'owr': ('owr', 764864, 'Owari-shi (尾張志), vol. 3, Atsuta, 1898 printing'),
        'khg': ('khg', 932924, 'Kotohira-gū Ki (金刀比羅宮記), 1922 printing'),
        'nkr': ('nkr', 1120017, 'Ministry of Education, Kokuhō Ryakusetsu (国宝略説) for 1934, printed 1935'),
        'chf': ('chf', 935900, 'Chōshū Fushi (張州府志), an Owari gazetteer of 1752, here the 1916 printing, vol. 1'),
        'isg': ('isg', 1075175, "Isonokami Jingū Hōmotsushi (石上神宮宝物誌), the shrine's own treasure catalogue, 1930"),
        'tsh': ('tsh', 1124953, 'Imperial Household Museum, Shinshūhin Mokuroku (帝室博物館新収品目録), 1942'),
        'tnp': ('tnp', 925348, 'Imperial Household Museums, annual report (帝室博物館年報) for 1925, printed 1926'),
        'nbk': ('nbk', 1120694, 'Nihon Bunka to Kyōto (日本文化と京都), exhibition catalogue, Kyoto, 1940'),
        'hgj': ('hgj', 969145, 'Haga Yaichi (芳賀矢一), Nihon Jinmei Jiten (日本人名辞典), 1914'),
        'kbg': ('kbg', 1912972, 'Kibi Gunsho Shūsei (吉備群書集成), old writings on Kibi, vol. 1, 1933'),
        'kbo': ('kbo', 1913045, 'Kibi Onko Hiroku (吉備温故秘録), in Kibi Gunsho Shūsei, vol. 7, 1931'),
        'fjs': ('fjs', 816035, 'Fujishima Jinja Hōmotsu Kinshachō (藤島神社宝物謹写帖), 1901'),
        'kkf': ('kkf', 2553888, 'Kikkawa Keifu (吉川系譜), in a manuscript of the Zoku Gunsho Ruijū, vols. 160–162'),
        'kru': ('kru', 1209642, 'Kurume-shi Shi (久留米市誌), part 2, 1932'),
        'itk': ('itk', 2563524, 'Itsukushima Zue (厳島図会), an illustrated book of Itsukushima, vol. 8, 1842'),
        'wkj': ('wkj', 952773, 'Wakasa Gunken-shi (若狭郡県志), an Edo-period gazetteer of Wakasa, in Shokoku Sōsho, Hokuriku vol. 1, 1917'),
        'mck': ('mck', 2571635, 'Machikata Kakiage (町方書上), reports from the Edo wards: Kameido, 1828'),
        'tds': ('tds', 981916, "Taishō Shinsai-shi (大正震災志), the Home Ministry's record of the 1923 earthquake, part 2, 1926"),
        'oka': ('oka', 1240738, 'Okazaki-shi Shi (岡崎市史), vol. 7, 1929'),
        'izo': ('izo', 963339, 'Senge Takatomi (千家尊福), Izumo Ōkami (出雲大神), 1921'),
        'sgz': ('sgz', 992133, 'Sangoku Meishō Zue (三国名勝図会), an Edo-period gazetteer of Satsuma, Ōsumi and Hyūga, 1905 printing, vols. 7–9'),
        'knc': ('knc', 993683, 'Imperial Kyoto Museum, list of exhibits (京都帝室博物館列品目録), 2nd, 1903'),
        'ktr': ('ktr', 763714, 'Katori-gun Meishō Annai (香取郡名勝案内), Chiba, 1911'),
        'ssk': ('ssk', 1123985, 'Ōta Akira (太田亮), Seishi Kakei Daijiten (姓氏家系大辞典), vol. 6, 1942–44'),
        'ksi': ('ksi', 2533694, 'Kotō Shin’ei (古刀真影), an unsigned Edo-period album of tang rubbings with the hamon drawn; its notes run to at least 1813'),
        'tkm': ('tkm', 2533693, 'Tōkei Meifu (刀茎銘譜), an unsigned album of tang rubbings; one is dated 1835'),
        'hcf': ('hcf', 2563722, 'Kamata Natae, Honchō Kajikō (本朝鍛冶考), 1796, here the 1851 printing, part 1 of the library’s set'),
        'tgh': ('tgh', 1190999, 'Tsuguhira Oshigata (継平押形), drawings finished in 1717, printed in 1928 with the drawings of Hon’ami Kōtoku and Hon’ami Kōon'),
        'dns': ('dns', 3450641, 'Dai Nihon Shiryō (大日本史料), part 12, vol. 8 with supplements, 1919'),
        'szz': ('szz', 1038121, 'Shōzan Zenshū (象山全集), the collected works of Sakuma Shōzan, 1935, letters'),
        'bkz': ('bkz', 773074, 'Bukō Zakki (武功雑記), printed 1903'),
        'gks': ('gks', 3441750, 'Geikō Sankashi (芸侯三家誌), in Kokushi Sōsho, 1918'),
        'hoa': ('hoa', 2552933, "Kotō (古刀), tangs copied by Hon'ami 忠皎, 18th head of the family, 1794, vol. 1"),
        'hoc': ('hoc', 2552935, "Kotō (古刀), tangs copied by Hon'ami 忠皎, 18th head of the family, 1794, vol. 3"),
        'hod': ('hod', 2552936, "Kotō (古刀), tangs copied by Hon'ami 忠皎, 18th head of the family, 1794, vol. 4"),
        'hoe': ('hoe', 2552937, "Kotō (古刀), tangs copied by Hon'ami 忠皎, 18th head of the family, 1794, vol. 5"),
        'hsg': ('hsg', 2540978, 'Tōken no Zu (刀剣の図), a scroll of sword drawings by Hasegawa Chūemon Naotsugu, dated the sixth month of 1620'),
        'mbn': ('mbn', 951683, 'Ukō Inshi (羽皐隠史), Shōchū Tōken Meibutsu-chō (詳註刀剣名物帳), first edition with tang drawings, 1913'),
        'ktb': ('ktb', 1139212, 'Kondō Kakudō (近藤鶴堂), Kantō Hikkei (鑑刀必携), 1941'),
        'mns': ('mns', 1139938, 'Takashimaya, Minase Jingū and Oki Jinja commemorative sword exhibition catalogue (昭和の御番鍛冶作刀展), 1941'),
        'yd1': ('yd1', 2553023, 'Yamada Asaemon family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 1, manuscript, about 1840–48'),
        'yd3': ('yd3', 2553025, 'Yamada Asaemon family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 3, manuscript, about 1840–48'),
        'yd5': ('yd5', 2553027, 'Yamada Asaemon family, Tōken Oshigata Zokuhen (刀剣押形続篇), vol. 5, manuscript, about 1840–48'),
        'gsk': ('gsk', 948831, 'Yano Tarō, ed., Geikō Sankeshi (芸侯三家誌), 1918'),
        'ckj': ('ckj', 985953, 'Kurokawa Mamichi, ed., Chōsen Seibatsuki (朝鮮征伐記), vol. 1, 1917'),
        'ikm': ('ikm', 1208455, 'Ishizaka Zenjirō, ed., Ikeda Mitsumasa-kō Den (池田光政公伝), vol. 1, 1932'),
        'jkk': ('jkk', 772999, 'Tokugawa Jikki (徳川実紀), vols 139–143, 1899 edition'),
        'ogi': ('ogi', 1069406, 'Mori Junzaburō (森潤三郎), Ōgai Mori Rintarō (鴎外森林太郎), 1942'),
        'mtr': ('mtr', 1880379, 'Matsura Akira-haku Den (松浦詮伯伝), chronology, 1927'),
        'heis': ('heis', 1716085, 'Ono Takeo (小野武夫), Nihon Heinō Shiron (日本兵農史論), 1942'),
        'kmt2': ('kmt2', 854131, 'Kotō Meizukushi Taizen (古刀銘尽大全), 1792, here the 1901 reprint, vol. 2'),
        'kmt': ('kmt', 854130, 'Kotō Meizukushi Taizen (古刀銘尽大全), 1792, here the 1901 reprint, vol. 1'),
        'kyk': ('kyk', 1183687, "Hon'ami Kōzan, Kōzan Oshigata (光山押形), vol. Kon (printed 1917–18)"),
        'srm': ('srm', 1917633, 'Sakamoto Ryōma Kankei Monjo (坂本龍馬関係文書), vol. 2, 1926'),
        'nnr': ('nnr', 2562008, 'Nenroku (年録), record of the shogunal government, vol. 328, for 1793'),
        'hks': ('hks', 1885085, 'Hōki-shi (伯耆志), a gazetteer of Hōki province, vol. 3 of the 1916 edition'),
        'kur': ('kur', 815086, 'Ijin Kurozumi Munetada (偉人黒住宗忠), 1908'),
        'krk': ('krk', 943480, 'Kurozumi Kyōso Ichidaiki (黒住教祖一代記), 1914'),
        'snb': ('snb', 1174646, 'Shinpan Nihon Adauchi (新版日本仇討), 1931'),
        'ts': ('tks', 977701, 'Hon’ami Kōson and Murotsu Geitarō (eds), Tōkō Sōran (刀工総覧), a directory of smiths, pocket edition, 1925'),
        'tg': ('tkg', 1110622, 'Tōken Kōgei-sha (ed.), Tōkō Gairan (刀工概覧), 1943: the 1825 index to Yamada Asaemon Yoshimutsu’s Kokon Kaji Bikō, and Uchida Soten’s list of shinshintō smiths'),
        'tzn': ('tkzn', 854218, 'Shimizu Kitsuson (清水橘村), Tōken Zensho (刀剣全書), main volume, 1911–12'),
        'tz': ('tkz', 854219, 'Shimizu Kitsuson (清水橘村), Zoku Tōken Zensho (続刀剣全書), 1912'),
        'hy': ('hyg', 1145914, 'Wakayama Kōzō (若山甲蔵), Hyūga Bunken Shiryō (日向文献史料), 1934; here Kamata Natae, Shintō Bengi (新刀弁疑), 1779, and local lives of Kunihiro and Shinkai'),
        'sz': ('szo', 1206966, 'Numadate Aizō (沼舘愛三), Swordsmiths of Tōtōmi, Suruga and Izu (遠駿豆三州に於ける刀鍛冶), in Shizuoka-ken Kyōdo Kenkyū 6, 1936'),
        'nr': ('nrj', 978732, 'City of Kagoshima, Kyū Nanrinji Yuisho Boshi (旧南林寺由緒墓誌), 1924'),
        'sd': ('mkd', 1112711, 'Miyagi-ken Kyōikukai, Kyōdo Jinbutsu-den (郷土人物伝), 1929'),
        'kkw': ('ksn', 1017613, "Hon'ami Kōson, Tōken Kantei Kōwa (刀剣鑑定講話), 1925"),
        'tkr': ('tkr', 854210, 'Takase Shinkyō (高瀬真卿), Tōken Kantei Bikō (刀剣鑑定備考), kotō volume, 1911'),
        'ym': ('ymz', 1143210, 'Imperial Gift Kyoto Museum, Yamashiro-mono Tōken Zufu (山城物刀剣図譜), 1946, from the exhibition of October 1943'),
        'ih': ('inh', 1143876, 'Inpaku Hibun-shū (因伯碑文集), 1937; text by Saeki Motokichi, 1919'),
        'ir': ('inr', 911014, 'Inpaku Risshi Jinbutsu (因伯立志人物), 1915'),
        'tu': ('thg', 992110, 'Saeki Motokichi (佐伯元吉), Tōhaku-gun Shi (東伯郡誌), vol. 2, 1907'),
        'kb': ('kbk', 964458, 'Kamata Haruo (鎌田春雄), Kinki Boseki-kō: Ōsaka (近畿墓跡考 大阪の部), 1922'),
        'mi': ('jsk', 1034578, 'Ōuchi (大内地山), Jōsō Kokon no Gaku to Jutsu to Hito (常総古今の学と術と人), 1935'),
        'ue': ('chg', 965787, 'Chiisagata-gun Shi (小県郡史), supplementary volume, 1923'),
        'wa': ('wkm', 1042093, 'Wakamatsu-shi Shi (若松市史), vol. 2, 1942'),
        'hk': ('skj', 987298, 'Tsuda (津田元貫), Sekijōshi (石城志), vols. 6–8, 1760s, printed 1921'),
        'tk': ('trz', 1217916, 'Kutaragi Giichirō (久多羅木儀一郎), Bungo Tsurusaki-chō Shi (豊後鶴崎町史), vol. 1, 1937'),
        'oi': ('oit', 1042256, 'Ōita-ken Shiyō: Bunka-hen (大分県史要 文化篇), 1941'),
        'mu': ('mfd', 1051351, 'Shinpen Musashi Fudoki-kō (新編武蔵風土記稿), 1830, in Dai Nihon Chishi Taikei, 1934'),
        'ku': ('kwn', 964343, 'Kuwana-gun Kyōikukai, Kuwana-gun Jinbutsu-shi (桑名郡人物誌), 1921'),
        'na': ('rsn', 1125964, 'Naruse Kanji (成瀬関次), Rinsen Tōjutsu (臨戦刀術), 1944'),
        'no': ('nhi', 978677, 'Gifu-ken Kyōikukai, Nōhi Ryōgoku Tsūshi (濃飛両国通史), vol. 1, 1924'),
        'te': ('tsi', 766509, 'Teraishi Masamichi (寺石正路), Tosa Ibunroku (土佐遺聞録), vol. 1, 1897'),
        'dt': ('thn', 1239888, 'Sakunami (作並清亮), Tōhan Shikō (東藩史稿), vol. 8, 1915'),
        'kz': ('kzk', 951549, 'Kanazawa City, Kōhon Kanazawa-shi Shi (稿本金沢市史), crafts volume, 1925'),
        'ik': ('isk', 1186805, 'Ishikawa-ken Shi (石川県史), vol. 3, 1929'),
        'hs': ('hkk', 1192402, 'Chūō Tōken-kai, Horikawa Kunihiro-kō (堀川国広考), studies by Ogura Sōemon and Kōzu Haku, 1927'),
        'sm': ('sjg', 948059, 'Yano Kenzō (矢野顕蔵), Sendai Hanso Jidai Jitsugyō Ippan (仙台藩祖時代実業一斑), vol. 1, 1914'),
        'gb': ('gbk', 1115022, 'Mitsuya Miyamatsu (三矢宮松), lecture on Go-Toba’s swords and his monthly smiths, Tokyo Imperial Household Museum Lectures 12, 1939'),
        'gm': ('gmo', 965734, 'Ōmi Gamō-gun Shi (近江蒲生郡志), vol. 5, 1922'),
        'tr': ('tts', 1042221, 'Tottori-shi Shi (鳥取市史), 1943'),
        'ta': ('tmn', 978645, 'Kumamoto-ken Tamana-gun Shi (熊本県玉名郡誌), 1923'),
        'kr': ('krs', 1209612, 'Kurume-shi Shi (久留米市誌), vol. 2, 1933'),
        'ou': ('okr', 1027898, 'Oku-gun Kyōdo Yomimono (邑久郡郷土読物), a local reader for schools, 1940'),
        'su': ('srs', 1192951, 'Nakamura Takahira (中村高平), Suruga Shiryō (駿河志料), vol. 1, 1861, printed 1930'),
        'kt': ('kry', 1043827, 'Kurayoshi-chō Shi (倉吉町誌), 1941'),
        'kg': ('nbt', 1041236, 'Kōda Shigetomo (幸田成友), “Nanban iron” (南蛮鉄), in Shiwa Minami to Kita (史話南と北), 1948'),
        'tm': ('tmt', 1176154, 'Tomata-gun Shi (苫田郡誌), 1927'),
        'km': ('kmg', 1042262, 'Kuma-gun Shi (球磨郡誌), 1941'),
        'mr': ('mrn', 1042066, 'Muroran-shi Shi (室蘭市史), vol. 2, 1941'),
        'kw': ('krt', 1020271, 'Ōmi Kurita-gun Shi (近江栗太郡志), vol. 4, 1926'),
        'og': ('ogn', 1224236, 'Ogasawara Naganari (小笠原長生), Omoide o Kataru (思ひ出を語る), 1929'),
        'rs': ('rsb', 1215483, 'Kokka Club, Risai Bijutsuhin Mokuroku (罹災美術品目録), art lost in the 1923 earthquake, 1933'),
        'ms': ('mss', 1222992, 'Santō-gun Shi (三島郡誌), Niigata, 1937'),
        'gj': ('gfi', 1232562, 'Gifu-ken Kyōdo Ijinden (岐阜県郷土偉人伝), 1933'),
        'iw': ('iwm', 1170495, 'Kimura Bansui, Iwami Monogatari (石見物語), 1932'),
        'tc': ('tkb', 978657, 'Tsukubo-gun Shi (都窪郡誌), Okayama, 1923'),
        'oj': ('okj', 1228764, 'Shimane Prefecture, Go-Toba-in to Oki no Seiseki (後鳥羽院と隠岐の聖蹟), 1936'),
        'mz': ('myz', 1107202, 'Miyazaki-ken Kyōdo Tokuhon (宮崎県郷土読本), school reader, 1933'),
        'mj': ('mjc', 1123653, 'Miyazaki Jingū Chōkokan, guide to the exhibits (宮崎神宮徴古館陳列品解説書), 1941'),
        'hz': ('hnz', 766288, 'Tsubokura Shikatarō, Hino-yama Zakura (日野山桜), Tottori, 1910'),
        'od': ('odm', 1085841, 'Ōita-ken Kyōdo Densetsu oyobi Min’yō (大分縣郷土傳説及び民謡), 1931'),
        'tq': ('tjk', 765808, 'Sakurai Shūzan, Tajima-kō (但馬考), printed 1894'),
        'sb': ('tms', 1175301, 'Amano Saichirō, Tama no Shiseki (多摩の史蹟), 1927'),
        'kn': ('kno', 932576, 'Utsuno Masatake, Kunōzan Tōshōgū Hōmotsu Kaidai (久能山東照宮宝物解題), 1915'),
        'iz': ('izn', 1101943, 'Sakurai Tsutomu, Izushi Nenpyō (出石年表), 1929'),
        'hi': ('hkn', 1033284, 'Hikone no Shiseki to Keishō (彦根の史蹟と景勝), 1941'),
        'mq': ('mkg', 952065, 'Miike-gun Shi (三池郡誌), 1914'),
        'kc': ('kkc', 960684, 'Kikuchi-gun Shi (菊池郡誌), 1919'),
        'aw': ('awb', 1186390, 'Matsuura Tokujirō, Awa Meika Boshoki (阿波名家墓所記), 1932'),
        'sa': ('stt', 1265423, 'Wada Shigeyuki, Satetsu to Nihontō (砂鉄と日本刀), 1944'),
        'th': ('tth', 1918542, 'Tottori-ken Kyōdo-shi (鳥取県郷土史), 1932'),
        'an': ('ang', 918302, 'Anō-gun Shi (安濃郡誌), Mie, 1924'),
        'kq': ('kqs', 802684, 'Kanazawa City, Kanazawa Kōgyō Enkaku Shiryō (金沢工業沿革誌料), 1905'),
        'ks': ('ksg', 951542, 'Kanazawa City, Kōhon Kanazawa-shi Shi (稿本金沢市史), streets volume 3, before 1925'),
        'pt': ('pth', 1876691, 'Takehito Shinnō Gyōjitsu (威仁親王行実), life of Prince Arisugawa Takehito, vol. 2, 1926'),
        'mt': ('mtx', 1234504, 'Shigakkai, catalogue of the exhibition held by the Mitsui family (三井家主催展覧会図録), 1935'),
        'hc': ('hkc', 1116602, 'Tominaga Tatetsu, Hōken Kōshō (宝剣攷証), vol. 1, 1936'),
        'bs': ('hbn', 766737, 'Matsumura Masanao, Tōken Wakumon (刀剣或問), 1797, with additions of 1813, in Higo Bunken Sōsho vol. 6, 1910'),
        'jl': ('jbl', 1080992, 'Ministry of Education, list of Jūyō Bijutsuhin (重要美術品等認定物件目録), as of March 1942, printed 1943'),
        'sn': ('snk', 1239918, 'Abe Masanobu, Sunkoku Zasshi (駿国雑志), 1843, printed edition'),
        'tw': ('tkw', 1901371, 'Takasaki-shi Shi (高崎市史) vol. 2, 1927'),
        'am': ('amr', 1020312, 'Aomori-ken Shi (青森県史) vol. 3, 1926'),
        'ty': ('tky', 766512, 'Tosa Kiyō (土佐紀要), Kōchi, 1908'),
        'ip': ('inp', 1185598, 'Narashiba Takezō, Inpaku Dainenpyō (因伯大年表), Tottori, 1917'),
        'ex': ('txp', 801790, 'Tokyo Industrial Exposition of 1907, jury reports (東京勧業博覧会審査報告) vol. 3, 1908'),
        'sy': ('sty', 987533, 'Sanseidō, Shōtoku Yobun (聖徳余聞), 1912'),
        'hg': ('hgi', 778595, 'Higo Sentetsu Iseki, continued (続肥後先哲偉蹟), 1911'),
        'mn': ('mng', 1111285, 'Minatogawa Shrine, Minatogawa Jinja Ryakushi (湊川神社略誌), 1934'),
        'ht': ('hts', 1150370, 'Hata-son Shi (八多村誌), Hyōgo, 1933'),
        'kh': ('khy', 1047543, 'Ministry of Railways, Seichi Ko-Hyūga (聖地古日向), 1940'),
        'ng': ('ngi', 1222560, 'Iwata Bonpei, report of 1912 on the deaths of General Nogi and his wife, printed 1936'),
        'cm': ('cym', 2539344, 'Chōkyō Meizukushi (長享銘尽), sword book of 1488, in the traced copy of 1940'),
        'cs': ('cks', 11891840, 'Shokoku Kaji Meitō-shū (諸国鍛冶名刀集), undated manuscript in Chūko Sōsho vol. 136'),
        'vk': ('kcz', 1288371, 'Kanchi-in Meizukushi (観智院本銘尽), copy of 1423 of older texts, the first of them dated 1316'),
        'vm': ('mtw', 2586654, 'Mitsuya Miyamatsu (三矢宮松), commentary to the facsimile of the Kanchi-in Meizukushi, 1939'),
        'jf': ('kfa', 2544318, 'Kokuan (黒庵), Kaifunki (解紛記), 1607, vol. 1'),
        'jg': ('kfb', 2544319, 'Kokuan (黒庵), Kaifunki (解紛記), 1607, vol. 2'),
        'jh': ('kfc', 2544320, 'Kokuan (黒庵), Kaifunki (解紛記), 1607, vol. 3'),
        'qa': ('kpa', 11038567, 'Suishinshi Masahide, Kenkō Hidenshi (剣工秘伝志), about 1803, manuscript copy, vol. 1'),
        'qb': ('kpb', 11038568, 'Suishinshi Masahide, Kenkō Hidenshi (剣工秘伝志), about 1803, manuscript copy, vol. 2'),
        'qc': ('kpc', 11038569, 'Suishinshi Masahide, Kenkō Hidenshi (剣工秘伝志), about 1803, manuscript copy, vol. 3'),
        'qd': ('kjk', 2563724, 'Kamata Natae (鎌田魚妙), Honchō Kajikō (本朝鍛冶考), foreword of 1796, printing of 1851, vol. 3'),
        'qe': ('mkn', 1912948, 'Matsuzaki Kōdō (松崎慊堂), Kōdō Nichireki (慊堂日歴), diary of 1823–44, in Nihon Geirin Sōsho vol. 12, 1929'),
        'qf': ('mkm', 1243533, 'Matsuzaki Kōdō (松崎慊堂), Kōdō Nichireki (慊堂日歴), diary of 1823–44, in Nihon Geirin Sōsho vol. 11, 1929'),
        'qg': ('fkg', 2560378, 'Komiyama Fūken (小宮山楓軒), Fūken Gūki (楓軒偶記), foreword of 1807, manuscript, vol. 1'),
        'qh': ('fkh', 2560379, 'Komiyama Fūken (小宮山楓軒), Fūken Gūki (楓軒偶記), foreword of 1807, manuscript, vol. 2'),
        'qi': ('sgk', 2549651, 'Sengoku Sakyō Ikken (仙石左京一件), papers of the Sengoku affair of 1835, manuscript, vol. 9'),
        'qj': ('sgm', 2549660, 'Sengoku Sakyō Ikken (仙石左京一件), papers of the Sengoku affair of 1835, manuscript, vol. 18'),
        'qk': ('nrs', 2553571, 'Nanroshi (南路志), history of Tosa, manuscript, vol. 115, quoting the Keinan Manroku (桂南漫録)'),
        'ql': ('nwj', 1240927, 'Okamoto Buzan (岡本撫山), Naniwa Jinbutsushi (浪華人物誌), vol. 3, 1920 printing'),
        'qm': ('fkk', 2577141, 'Komiyama Fūken (小宮山楓軒), Fūken Kidan (楓軒紀談), manuscript, vol. 5'),
        'qn': ('osz', 10301236, 'Ōshuku Zakki (鶯宿雑記), manuscript, vols. 507–508, copying a work of Komiyama Fūken'),
        'qo': ('tib', 766510, 'Teraishi Masamichi (寺石正路), Tosa Ibunroku (土佐遺聞録), part 2, 1897'),
        'qp': ('jdm', 2568105, 'Ōtani Kijundō (大谷木醇堂), Jundō Manpitsu (醇堂漫筆), manuscript, vol. 7'),
        'qq': ('gkr', 1098493, 'Kikuchi Kenjirō (菊池謙二郎), Gikō Ryakuden (義公略伝), 1928'),
        'qr': ('tkp', 1443710, 'Tokugawa Jidai Keisatsu Enkakushi (徳川時代警察沿革誌), part 2, 1927, printing papers on the Ōshio uprising of 1837'),
        'qs': ('ykd', 950662, 'Yokoyama Kendō (横山健堂), Jinbutsu Kenkyū to Shiron (人物研究と史論), 1913'),
        'qt': ('oug', 951646, 'Gunma-ken Ōra-gun Shi (群馬県邑楽郡誌), 1917'),
        'qu': ('khb', 1020181, 'Tokiyama Yahachi (時山弥八), Kanhasshū Meiboshi (関八州名墓誌), 1926'),
        'qv': ('nrt', 2553495, 'Nanroshi (南路志), history of Tosa, manuscript, vol. 34'),
        'qw': ('tbk', 2533666, 'Tōban Shōkan Kuketsu (刀盤賞鑑口訣), manuscript on sword guards, after 1716'),
        'qx': ('jrk', 2592444, 'Jinrin Kinmō Zui (人倫訓蒙図彙), 1690, vol. 6'),
        'qy': ('kpg', 815335, 'Kotohira-gū Shamusho (金刀比羅宮社務所), Kotohira-gū Ki (金刀比羅宮記), 1912 printing'),
        're': ('kks', 2532300, 'Kokon Meikaji no Keizu (古今名鍛冶之系図), manuscript, 1605'),
        'rf': ('kfk', 2553101, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 11'),
        'rg': ('kfi', 2553099, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 9'),
        'rh': ('kfj', 2553100, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 10'),
        'rt': ('kfr', 2553094, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 4'),
        'ru': ('kfs', 2553096, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 6'),
        'rv': ('kft', 2553097, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 7'),
        'rw': ('kfu', 2553098, 'Kaifunki (解紛記), manuscript signed by Hasegawa (長谷川), 1620, vol. 8'),
        'ri': ('hbz', 1131319, 'Hirata Atsutane, Kafunshū (平田篤胤歌文集), his collected poems and prose, modern edition'),
        'rj': ('mas', 2568627, 'Museki-shū (夢跡集), a collection of graves in Tokyo, vol. 24, 1900'),
        'rk': ('iwt', 1208597, 'Iwakura Tomomi Kō (岩倉具視公), 1932'),
        'rl': ('szt', 981382, 'Suzuki Shigetane no Shin Jinbutsu (鈴木重胤の真人物), 1925'),
        'rm': ('okg', 772585, 'Kanzawa Tokō, Okinagusa (翁草), vol. 18, 1906 printing'),
        'rn': ('sjy', 1233931, 'Ichijima Shunjō, Shunjō Daisuiroku (春城代酔録), 1933'),
        'ro': ('dmn', 964289, 'Daimyō Seikatsu no Naihi (大名生活の内秘), 1921'),
        'rp': ('rcs', 2533199, 'Rinchi Sōsho (輪池叢書), vol. 8, papers of Yashiro Hirokata'),
        'rq': ('dsj', 772928, 'Date Sōdō Jitsuroku (伊達騒動実録), vol. 2, 1909'),
        'rr': ('awg', 2561077, 'Awajigusa (淡路草), vol. 2, 1825'),
        'bj': ('bcs', 766285, 'Bitchū-shi (備中誌), Aga-gun, printed 1904'),
        'x': ('tkh', 1125197, 'Hon’ami Kōson, Tōken Kantei Hiwa (刀剣鑑定秘話), 1942')}
WEB = {'bnt': ('bnt', 'Agency for Cultural Affairs: tantō signed 吉光, with its koshigatana mounting (National Treasure)', 'https://online.bunka.go.jp/heritages/detail/125827'),
       'bns': ('bns', 'Agency for Cultural Affairs: ken signed 吉光, Shirayama Hime Shrine (National Treasure)', 'https://online.bunka.go.jp/heritages/detail/149921'),
       'bny': ('bny', 'Agency for Cultural Affairs: tantō signed 吉光, Yōmei Bunko (Important Cultural Property)', 'https://online.bunka.go.jp/heritages/detail/131424'),
       'bna': ('bna', 'Agency for Cultural Affairs: tantō signed 吉光, Aguchi Shrine (Important Cultural Property)', 'https://online.bunka.go.jp/heritages/detail/155388'),
       'bnm': ('bnm', 'Agency for Cultural Affairs: tantō signed 吉光, Maeda Ikutokukai (Important Cultural Property)', 'https://online.bunka.go.jp/heritages/detail/131274'),
       'cbt': ('cbt', 'Kyushu National Museum, tantō signed 吉光, F59 (ColBase)', 'https://colbase.nich.go.jp/collection_items/kyuhaku/F59'),
       'cbh': ('cbh', 'Tokyo National Museum, wakizashi by Echizen Yasutsugu, copy of Honebami Tōshirō, F-15802 (ColBase)', 'https://colbase.nich.go.jp/collection_items/tnm/F-15802'),
       'cbn': ('cbn', 'Tokyo National Museum, tantō signed 吉光, F-274 (ColBase)', 'https://colbase.nich.go.jp/collection_items/tnm/F-274'),
       'cbg': ('cbg', 'Tokyo National Museum, tantō signed 吉光, F-6 (ColBase)', 'https://colbase.nich.go.jp/collection_items/tnm/F-6'),
       'cbo': ('cbo', 'Tokyo National Museum, tantō “Okayama Tōshirō”, F-4-1 (ColBase)', 'https://colbase.nich.go.jp/collection_items/tnm/F-4-1'),
       'cbi': ('cbi', 'Tokyo National Museum, tantō “Iwakiri Natsuka Tōshirō”, F-20104 (ColBase)', 'https://colbase.nich.go.jp/collection_items/tnm/F-20104'),
       'cba': ('cba', 'Kyoto National Museum, tantō “Akita Tōshirō”, E甲459 (ColBase)', 'https://colbase.nich.go.jp/collection_items/kyohaku/E%E7%94%B2459'),
       'snd': ('snd', 'Sanada Treasures Museum, Nagano: tantō signed 吉光, given to Sanada Nobumasa', 'https://adeac.jp/nagano-city/catalog/sc00006036'),
       'snc': ('snc', 'Nagano City cultural properties: tantō signed 吉光 (Nagano Prefecture treasure, 1991)', 'https://adeac.jp/nagano-city/catalog/cc00004147'),
       'sny': ('sny', 'Sanada Treasures Museum, Nagano: tantō signed 吉光 of the Yazawa family', 'https://adeac.jp/nagano-city/catalog/sc00008762'),
       'snp': ('snp', 'ADEAC, Shinshū regional history: basic sources on the Sanada family (PDF)', 'https://adeac.jp/viewitem/shinshu-chiiki/viewer/viewer/pf05-05/data/pf05-05.pdf'),
       'fkr': ('fkr', 'Fukuoka City Museum: rubbing, “Higo scroll”, 1998B00351', 'https://jmapps.ne.jp/fukuokacity/det.html?data_id=128531'),
       'clb': ('clb', 'Robert Cole, Sho-shin: Ko-Bizen, the Tomonari school', 'https://www.sho-shin.com/biz2.htm'),
       'ryd': ('ryd', 'Sakamoto Ryōma Tabi Shinbun (ryomado.com), “腰の秋水”, on the swords of Sakamoto Ryōma, retrieved 17 Dec 2026', 'http://ryomado.com/Sakaryo/SRanec/saryo_anec02-03.html'),
       'k': ('knm', 'Suekane Toshihiko, “Meibutsu Shimazu Masamune ni tsuite” (名物「島津正宗」について), Kyoto National Museum Bulletin 37', 'https://www.kyohaku.go.jp/jp/learn/assets/publications/knm-bulletin/37/037_sakuhin_a.pdf'),
       'e': ('ewk', 'Wikipedia (English), “Masamune”, retrieved 15 Dec 2026', 'https://en.wikipedia.org/wiki/Masamune')}
# Short quotations from the NBTHK's Jūyō entries, as quoted on NihontoWatch: ref nj:<artist page>/<session>-<item>. Quote briefly, link the page; its own profiles are not copied, and its terms bar scripted reading.
NJ = {'HID81': 'hidemitsu-HID81', 'HID79': 'hidemitsu-HID79', 'MOR1081': 'moromitsu-MOR1081', 'NAR12': 'nariie-NAR12', 'IYE136': 'iemori-IYE136', 'MOR287': 'morisuke-MOR287'}
PRE = '|'.join(sorted({b[0] for b in [*BOOK.values(), *WEB.values()]} | {'nbj'}))   # from the lists above: a code left out here would repeat its notes on every run
MINE = re.compile(rf'\[\[({PRE})-[\d-]+\]\]$')
def main():
    raw = open('data/stories.json').read(); D = json.loads(raw)
    ids = {r[0] for r in json.load(open('data/smiths.json'))}; sch = {x['id'] for x in json.load(open('data/schools.json'))}
    new = [[c.strip() for c in l.rstrip('\n').split('|')] for l in open('tools/kenwa_new.tsv') if l.strip() and l[0] != '#']
    D['named'] = [x for x in D['named'] if x['jp'] not in {c[0] for c in new}]
    for v in [*D['smith'].values(), *D['school'].values(), *D['named']]:
        for f in ('k', 'p'):
            if f in v: v[f] = [t for t in v[f] if not MINE.search(t)]
    for x in D['named']:
        if x.get('p') == []: del x['p']
    old = {k: v for k, v in D['src'].items() if re.match(rf'({PRE})-[\d-]+$', k)}
    for k in old: del D['src'][k]
    codes = re.findall(r"^(?:BOOK = \{| {8})'(\w+)': \('\w+', \d+,", open('tools/add_kenwa.py').read(), re.M)
    assert len(codes) == len(set(codes)), ('book code used twice', [c for c in codes if codes.count(c) > 1])
    def src(ref):
        b, fr = ref.split(':')
        if b == 'nj':
            pg, no = fr.split('/'); k = f'nbj-{no}'; a, c = no.split('-')
            D['src'][k] = [f'NBTHK, Jūyō Tōken entry, session {a}, no. {c}, as quoted on NihontoWatch', f'https://nihontowatch.com/artists/{NJ[pg]}']; return k
        if b in WEB: pre, name, url = WEB[b]; k = f'{pre}-{fr}'; D['src'][k] = [name, url]
        else: pre, pid, name = BOOK[b]; k = f'{pre}-{fr}'; D['src'][k] = [f'{name}, National Diet Library, frame {fr}', f'https://dl.ndl.go.jp/pid/{pid}/1/{fr}']
        return k
    for c in new:
        assert len(c) == 9, c
        jp, nm, sid, t, d, h, ref, a, lost = c; x = {'jp': jp, 'n': nm, 's': src(ref), 't': t}
        if sid.startswith('@'):
            sc, x['mk'] = sid[1:].split(':', 1)
            if sc: assert sc in sch, sc
            if sc: x['sc'] = sc
        else: assert sid in ids, sid; x['id'] = sid
        if d: x['d'] = d
        if h: x['h'] = h
        if a: x['u' if a == 'u' else 'a'] = 1
        if lost: x['lost'] = 1
        D['named'].append(x)
    named = {x['jp']: x for x in D['named']}; assert len(named) == len(D['named'])
    n = 0; bad = []
    for i, l in enumerate(open('tools/kenwa_notes.tsv'), 1):
        if l.startswith('#') or not l.strip(): continue
        kind, who, ref, t = [x.strip() for x in l.rstrip('\n').split('|', 3)]
        if who not in (named if kind == 'n' else sch if kind[0] == 's' else ids): bad.append((i, who)); continue
        t += f' [[{src(ref)}]]'
        if kind == 'n': named[who].setdefault('p', []).append(t)
        else: D['school' if kind[0] == 's' else 'smith'].setdefault(who, {'k': [], 'p': []}).setdefault(kind[-1], []).append(t)
        n += 1
    assert not bad, bad
    text = json.dumps(D, ensure_ascii=False); D['src'].update({k: v for k, v in old.items() if k not in D['src'] and re.search(rf'\b{k}\b', text)})   # still cited by a note that this file does not hold
    open('data/stories.json', 'w').write(json.dumps(D, ensure_ascii=False, indent=0) + ('\n' if raw.endswith('\n') else ''))
    print(len(new), 'new named swords,', n, 'notes')
main()
