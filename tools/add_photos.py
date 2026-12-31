#!/usr/bin/env python3
"""Add the photos listed in tools/photos.tsv to data/images.json (local copies, credited to the source). Idempotent."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = {'tnm': 'Tokyo National Museum', 'kyohaku': 'Kyoto National Museum', 'kyuhaku': 'Kyushu National Museum', 'narahaku': 'Nara National Museum'}
KOZ = "Hon'ami Kōzan, 1634–1714; printed 1917–18"
OSH = {'tsuchiya1': ('Tsuchiya Harunao', 'Tsuchiya', 'tracing of the tang · Tsuchiya Oshigata, first part (1926)'),
       'tsuchiya2': ('Tsuchiya Harunao', 'Tsuchiya', 'tracing of the tang · Tsuchiya Oshigata, middle part (1926)'),
       'tsuchiya3': ('Tsuchiya Harunao', 'Tsuchiya', 'tracing of the tang · Tsuchiya Oshigata, last part (1926)'),
       'kozan1': ("Hon'ami Kōzan", 'Kōzan', f'tang · Kōzan Oshigata, vol. Ken ({KOZ})'),
       'kozan2': ("Hon'ami Kōzan", 'Kōzan', f'tang · Kōzan Oshigata, vol. Kon ({KOZ})'),
       'tsuguhira': ('Ōmi-no-kami Tsuguhira', 'Tsuguhira', 'tang · Tsuguhira Oshigata, Edo-period rubbings by Ōmi-no-kami Tsuguhira, printed 1928'),
       'fujishiro1': ('Fujishiro Yoshio', 'Fujishiro', 'rubbing of the tang · Nihon Tōkō Jiten, shintō volume (1937)'),
       'fujishiro2': ('Fujishiro Yoshio', 'Fujishiro', 'rubbing of the tang · Nihon Tōkō Jiten, kotō volume (1938)'),
       'kotozu1': ('Unsigned scroll', 'Kotō', 'drawing of the blades and tangs · Kotō Oshigata, scroll 1, which counts its dates to 1845'),
       'kotozu2': ('Unsigned scroll', 'Kotō', 'drawing of the blades and tangs · Kotō Oshigata, scroll 2, which counts its dates to 1845'),
       'kotozu3': ('Unsigned scroll', 'Kotō', 'drawing of the blades and tangs · Kotō Oshigata, scroll 3, which counts its dates to 1845'),
       'yamada1': ('Yamada Genroku Yoshisada', 'Yamada', 'rubbing of the tang · Yamada Yoshisada, 1825'),
       'yamada2': ('Yamada Genroku Yoshisada', 'Yamada', 'rubbing of the tang · Yamada Yoshisada, 1824–25'),
       'yamada4': ('Yamada family', 'Yamada', 'rubbing of the tang with the hamon sketched · Yamada family, about 1842'),
       'yamada5': ('Yamada family', 'Yamada', 'rubbing of the tang with the hamon and bōshi sketched · Yamada family, about 1843'),
       'yamada6': ('Yamada family', 'Yamada', 'rubbing of the tang with the hamon sketched · Yamada family, 1844'),
       'yamada7': ('Yamada family', 'Yamada', 'rubbing of the tang · Yamada family, 1840s'),
       'yamada9': ('Yamada family', 'Yamada', 'rubbing of the tang with the hamon sketched · Yamada family, 1840s–1852'),
       'yamada10': ('Yamada family', 'Yamada', 'rubbing of the tang · Yamada family, 1846–1849'),
       'yamada11': ('Yamada family', 'Yamada', 'rubbing of the tang · Yamada family, 1840s'),
       'yamada20': ('Yamada family', 'Yamada', 'rubbing of the tang · Yamada family scrapbook'),
       'umetada': ('Umetada workshop', 'Umetada', 'drawing of the tang · Umetada Meikan, made mostly in the early 1600s, printed 1917'),
       'teihaku': ('Imperial Household Museums', 'Teihaku', 'plate in the annual report of the Imperial Household Museums for 1925 (1926)'),
       'itsukushima': ('Yamano Shunpōsai and others', 'Itsukushima', 'rubbing of the tang and drawing of the blade · Itsukushima Zue, vol. 8 (1842)'),
       'shinei': ('Unsigned album', 'Shin’ei', 'rubbing of the tang, blade drawn · Kotō Shin’ei, Edo-period album'),
       'meifu': ('Unsigned album', 'Meifu', 'rubbing of the tang · Tōkei Meifu, Edo-period album'),
       'koto1': ('Hon’ami 忠皎', 'Hon’ami 1794', 'copy of the tang · Kotō, vol. 1, by the 18th head of the Hon’ami, 1794'),
       'kajiko': ('Kamata Natae', 'Kajikō', 'woodcut · Honchō Kajikō (1796, printing of 1851)'),
       'nagane': ('Sugawara Nagane', 'Naj', 'printed list of signatures · Kōsei Kotō Meikan (1830)'),
       'bikou': ('Yamada Asaemon Yoshimutsu', 'Bikō', 'woodcut · Kokon Kaji Bikō (1830)'),
       'kanei': ('Unknown', 'Kan’ei', 'drawing in a sword book · 1625'),
       'banzuke': ('Unknown', 'Ichiran', 'one-sheet ranking of swordsmiths · 1896'),
       'ojaku': ('Unknown', 'Ōjakushō', 'drawing of the tang · Ōjakushō, preface of 1519'),
       'ryuzoji': ('Unknown', 'Saga', 'manuscript of about 1351 · Meizukushi, Ryūzōji copy'),
       'koto2': ('Hon’ami 忠皎', 'Hon’ami 1794', 'copy of the tang · Kotō, vol. 2, by the 18th head of the Hon’ami, 1794'),
       'koto3': ('Hon’ami 忠皎', 'Hon’ami 1794', 'copy of the tang · Kotō, vol. 3, by the 18th head of the Hon’ami, 1794'),
       'koto4': ('Hon’ami 忠皎', 'Hon’ami 1794', 'copy of the tang · Kotō, vol. 4, by the 18th head of the Hon’ami, 1794'),
       'koto5': ('Hon’ami 忠皎', 'Hon’ami 1794', 'copy of the tang · Kotō, vol. 5, by the 18th head of the Hon’ami, 1794'),
       'hasegawa': ('Hasegawa Naotsugu', 'Hasegawa 1620', 'drawing · Tōken no Zu, a scroll by Hasegawa Chūemon Naotsugu, 1620'),
       'meibutsu': ('Ukō Inshi', 'Meibutsu-chō 1913', 'woodcut of the tang and point · appendix to the Shōchū Tōken Meibutsu-chō, 1913'),
       'minase': ('Takashimaya', 'Minase', 'photo from the catalogue of the Minase Shrine memorial exhibition, 1941'),
       'nanroshi': ('Mutō Munekazu', 'Nanroshi', 'page of a manuscript copy · Nanroshi, vol. 47'),
       'shuko': ('Matsudaira Sadanobu, ed.', 'Shūko', 'drawing · Shūko Jisshu, about 1800 (1900 printing)'),
       'meizukushi': ('Unknown', 'Meizukushi', 'page of a sword book · Honchō Kokon Meizukushi, 1596–1615'),
       'fujizukan': ('Fujishiro Yoshio', 'Zukan', 'blade and rubbing of the tang · Fujishiro Meitō Zukan (1935)'),
       'kajibiko': ('Unknown', 'Midashi', 'woodblock index to the Kokon Kaji Bikō'),
       'shashin': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'kanteisho': ('Unknown', 'Kanteisho', 'page of a manuscript on judging swords'),
       'scroll6': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll7': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll10': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll1': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll2': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll4': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll9': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'scroll11': ('Unknown', 'Shashin', 'life-size tracing · Edo-period scrolls Tōken Shashin'),
       'mz1828': ('Ōnishi Yoshikata', 'Naj', 'woodcut · Kokon Tōken Meizukushi (1828)'),
       'kmd1792': ('Ōgi Hirokuni', 'Naj', 'printed copy of the mei · Kotō Meizukushi Taizen (1792)'),
       'hmd1849': ('Ozeki Nagatomi', 'Naj', 'printed entry · Kokon Kaji Mei Hayamidashi (1849)'),
       'mzk': ('Unknown', 'Naj', 'woodcut · an undated Meizukushi'),
       'yamada': ('Yamada Asaemon family', 'Yamada', 'rubbing of the tang · register of the Yamada sword testers, about 1840–48'),
       'honami': ('Hon’ami Kōtoku and Kōon', 'Hon’ami 1928', 'drawing of the blade and tang · Hon’ami drawings printed with the Tsuguhira Oshigata, 1928'),
       'imamura1': ('Imamura Chōga', 'Imamura', 'Imamura Oshigata vol. 1 (1927)')}
raw = open('data/images.json').read(); I = json.loads(raw); n = 0
for ln in open('tools/photos.tsv'):
    if ln.startswith('#') or not ln.strip(): continue
    sid, t, m, u, f = ln.rstrip('\n').split('\t')
    ws = I.setdefault(sid, [])
    if any(w['u'] == u for w in ws): continue
    if u.startswith('img/osh/'):
        by, bk, tail = OSH[u.split('/')[2].split('-')[0]]
        ws.append({'c': t, 'm': m + ' · ' + tail, 'u': u, 'f': f, 'lic': 'Public domain', 'by': by, 'src': 'National Diet Library (' + ('Fujishiro, Nihon Tōkō Jiten' if bk == 'Fujishiro' else 'Umetada Meikan' if bk == 'Umetada' else 'Imperial Household Museums, annual report' if bk == 'Teihaku' else 'Itsukushima Zue' if bk == 'Itsukushima' else 'Minase Shrine exhibition catalogue, 1941' if bk == 'Minase' else 'Hon’ami drawings, 1928' if bk == 'Hon’ami 1928' else 'Kotō Shin’ei' if bk == 'Shin’ei' else 'Tōkei Meifu' if bk == 'Meifu' else 'Honchō Kokon Meizukushi' if bk == 'Meizukushi' else 'Fujishiro Meitō Zukan' if bk == 'Zukan' else 'Kokon Kaji Bikō Midashi' if bk == 'Midashi' else 'Tōken Shashin' if bk == 'Shashin' else 'Tōken Kanteisho' if bk == 'Kanteisho' else 'Shūko Jisshu, 1900' if bk == 'Shūko' else 'Nanroshi, vol. 47' if bk == 'Nanroshi' else bk + ' Oshigata') + ')'}); ws[-1]['src'] = 'National Archives of Japan (' + tail.split(' · ')[-1] + ')' if bk == 'Naj' else 'Saga Prefectural Library (Ryūzōji family papers, no. 277)' if bk == 'Saga' else 'National Diet Library (Ōjakushō)' if bk == 'Ōjakushō' else 'National Diet Library (Honchō Kajikō)' if bk == 'Kajikō' else 'National Diet Library (Shintō Kotō Meizukushi Ichiran)' if bk == 'Ichiran' else 'National Institute of Japanese Literature (Kokon Kaji Bikō)' if bk == 'Bikō' else 'National Institute of Japanese Literature (Tōkensho, 1625)' if bk == 'Kan’ei' else ws[-1]['src']; n += 1; continue
    ws.append({'c': t, 'm': m, 'u': u, 'f': f, 'lic': 'CC BY 4.0', 'by': '', 'src': SRC[f.split('/')[4]]}); n += 1
one = '\n' not in raw.strip()
open('data/images.json', 'w').write((json.dumps(I, ensure_ascii=False, separators=(',', ':')) if one else json.dumps(I, ensure_ascii=False, indent=0)) + ('\n' if raw.endswith('\n') else ''))
print(n, 'photos added;', len(I), 'smiths with photos')
