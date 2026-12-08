"""Batch 5: smith-level feature overrides for smiths that only inherited their school profile.
Each entry is a standard kantei point for that smith: from his own note, or from the usual
references (Nihontō Kōza, Fujishiro, NBTHK jūyō setsumei). Weights 1–3 as in schools.json.
Only smiths with no overrides are touched. Run from repo root: python3 tools/add_overrides_4.py
(idempotent).
"""
import json

OV = {
 # Yamashiro / Kyō shintō
 "kuniyasu_horikawa": "j_zanguri:3 h_onotare:2 h_gunomemidare:2 a_nie:3",
 "shigeyoshi": "h_notare:2 r_bohi:1",
 "sadayoshi_aya": "h_komidare:2 h_kochoji:2 a_nie:2",
 "kinmichi_izumi": "b_mishina:3 h_notare:2",
 "hisamichi": "b_mishina:2 h_notare:2",
 "hisamichi_kinshiro": "b_mishina:2",
 "naomichi_tango": "b_mishina:2",
 "yoshimichi_kyo2": "h_sudare:3 b_mishina:2",
 "yoshimichi_osaka2": "h_sudare:3 b_mishina:2 y_osaka:1",
 # Yamato
 "kuniyuki_taima": "h_suguha:3 a_kinsuji:3 a_inazuma:2 a_hotsure:2 b_hakikake:2",
 "tomokiyo": "h_suguha:2 a_kinsuji:2 a_hotsure:2",
 "kanekiyo": "h_suguha:3 h_kuichigai:3 j_masame:2",
 "suetegai": "z_unokubi:3",
 "norinaga": "h_notare:2 h_komidare:2 a_hotsure:2",
 "nagayoshi_senjuin": "z_naginata:2",
 # Bizen / Bitchū
 "yoshioka_sukeyoshi": "h_kawazuko:2 h_choji:2",
 "yoshioka_sukemitsu": "h_kawazuko:3 h_choji:2",
 "yoshioka_sukeshige": "h_kawazuko:2 h_choji:2",
 "norizane": "h_sakachoji:3",
 "tadamitsu": "h_suguha:2",
 "sukesada_hikobei": "h_fukushiki:2 h_gunomemidare:2",
 "sukesada_genbei": "h_fukushiki:2 h_gunomemidare:2",
 "sukesada_toshiro": "h_fukushiki:2 h_gunomemidare:2",
 "katsumitsu_jirozaemon": "h_fukushiki:2 h_gunomemidare:2",
 "tamenori_yoshii": "h_gunome:3 a_nie:1",
 "tsugunao": "h_hososugu:3 a_sakaashi:2",
 "naotsugu": "h_suguha:2 a_sakaashi:2 u_dan:2",
 "yoshitsugu_aoe": "h_suguha:2 a_sakaashi:2 u_dan:2",
 "tsuguyoshi": "h_sakachoji:2 a_sakaashi:2",
 # Sōshū
 "hiromitsu": "h_hitatsura:3 a_tobiyaki:3 s_nanboku:2 p_wide:3 s_hira:2",
 "akihiro": "h_hitatsura:3 a_tobiyaki:3 s_nanboku:2 p_wide:2 s_hira:2",
 "hiromasa": "h_hitatsura:2 a_tobiyaki:2",
 "tsunahiro": "h_hitatsura:2 a_tobiyaki:2",
 "hirotsugu_soshu": "h_hitatsura:3 t_tanto:2",
 # Mino, Hokuriku, provinces
 "kaneuji": "h_gunome:3 a_kinsuji:2 b_midarekomi:2",
 "masakuni_dotanuki": "p_thick:3 p_wide:2",
 "kiyokuni_higo": "p_thick:2 p_wide:2",
 "terushige": "j_mokume:3",
 "yasushige": "j_mokume:3",
 "yasushige_shitahara1": "j_mokume:3",
 "kunikane": "j_masame:3 h_suguha:2 a_hotsure:2",
 "kunikane2": "j_masame:2 h_suguha:2",
 # Ishidō, Osaka, Edo, Echizen shintō
 "korekazu": "h_choji:3 h_juka:2 u_midare:2",
 "tameyasu": "h_choji:2",
 "moritsugu_fukuoka": "h_choji:3 h_juka:2 u_midare:2",
 "koretsugu": "h_choji:3 h_juka:2 u_midare:2",
 "yasuhiro_bitchu": "h_choji:2",
 "kunisada2": "h_notare:2 h_onotare:2 a_nie:3",
 "shinkai2": "h_notare:2 a_nie:2",
 "sukehiro3": "h_toranba:2 y_osaka:2",
 "sukehiro_maru": "h_toranba:3 y_osaka:2",
 "sukenao_tsuda": "h_toranba:3 y_osaka:2",
 "okinao": "h_juzuba:2 h_notare:1",
 "kaneshige": "h_notare:2 h_gunome:2",
 "yasutsugu2": "h_notare:2 a_nie:2 mei_aoi:3",
 "yasutsugu3": "h_notare:2 a_nie:2 mei_aoi:3",
 # Satsuma
 "masafusa": "a_imozuru:3 a_ara:2 h_notare:2",
 "motohira": "a_imozuru:3 h_notare:2 a_nie:3",
 "masayoshi_satsuma": "a_imozuru:2 h_notare:2 a_nie:2",
 # Shinshintō and gendai
 "kiyomaro": "h_gunome:2 a_nie:3 a_kinsuji:3 a_inazuma:2 p_wide:2 k_o:2",
 "kiyondo": "h_gunome:2 a_nie:2",
 "kanetora": "h_gunome:2 a_nie:2 a_kinsuji:2",
 "masayoshi_hosokawa": "h_choji:2 h_gunome:2 a_nioi:2 u_midare:1",
 "munetsugu": "h_choji:2 h_gunome:1",
 "naokatsu": "h_choji:2",
 "yukihide": "h_notare:2 h_gunome:2 a_nie:3 a_ara:2 a_kinsuji:2",
 "kanesada_aizu": "h_notare:2 h_gunome:2 a_nie:2 t_katana:2",
 "sadayoshi_gassan": "j_ayasugi:3",
 "sadakatsu": "j_ayasugi:2 r_elaborate:1",
 "sadaichi": "j_ayasugi:2 r_elaborate:2",
 "shigetsugu": "h_choji:2 h_gunome:2 u_midare:1",
}

def main():
    F = json.load(open('data/features.json'))
    codes = {i[0] for g in F for i in g['items']}
    S = json.load(open('data/smiths.json'))
    by = {r[0]: r for r in S}
    for k, v in OV.items():
        assert k in by, k
        for t in v.split():
            c, w = t.split(':')
            assert c in codes and w in '123', (k, t)
    n = 0
    for k, v in OV.items():
        if not by[k][6]:
            by[k][6] = v; n += 1
    with open('data/smiths.json', 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in S) + '\n]\n')
    print('overrides set on', n, 'smiths; now', sum(1 for r in S if r[6]), 'of', len(S))

main()
