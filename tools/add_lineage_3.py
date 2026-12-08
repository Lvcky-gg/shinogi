"""Batch 4: lineage links for smiths that had none.
Only relationships given in the smith notes or in the standard references are added (Fujishiro,
Hawley, the NBTHK school write-ups). 'f' and 's' are for documented links; where a link rests on
school tradition or the sources disagree, the edge is 't'; a stylistic debt with no known teaching
link is 'i'. Run from repo root: python3 tools/add_lineage_3.py  (idempotent).
"""
import json

EDGES = [
 # Yamashiro / Kyō
 ["sadatoshi","sadayoshi_aya","t"],
 ["nobukuni_oei","yoshimitsu_heianjo","t"],["nobukuni_oei","yoshimitsu_buzen","t"],
 ["nagayoshi_kyo","mitsuhira_kyo","t"],
 ["kinmichi","kinmichi_izumi","f"],["kinmichi","hisamichi","t"],["hisamichi","hisamichi_kinshiro","f"],
 ["yoshimichi_kyo","yoshimichi_kyo2","f"],["kanemichi","naomichi_tango","t"],
 ["myoju","teruhiro_higo","s"],
 # Yamato
 ["yukinobu","shigehiro_senjuin","t"],["yoshimitsu_yamato2","yoshimitsu_yamato_ryakuo","t"],
 ["kanenaga_tegai","kanenaga_ko","f"],["kanenaga_tegai","kanemitsu_tegai","t"],["kanenaga_tegai","kanesada_tegai","t"],
 ["kanekiyo","kanekiyo_sue","t"],["kanekiyo","suetegai","t"],
 ["sadayoshi_hosho","sadamitsu_hosho","t"],["sadayoshi_hosho","norikatsu","i"],
 # Bizen / Bitchū
 ["norimune","muneyoshi_ichi","t"],["nagamitsu","sanemitsu","t"],
 ["hidemitsu_kozori","hidemitsu2","f"],
 ["iesuke","iesuke_sue","t"],["tsuneie","tsuneie_sue","t"],
 ["sukesada_yosozaemon","sukesada_hikobei","t"],["sukesada_yosozaemon","sukesada_toshiro","t"],
 ["norimitsu","norimitsu_sukeemon","t"],["norimitsu","sukesada_norisada","t"],
 ["kagenori","ujinori_yoshii","t"],["kagenori","tamenori_yoshii","t"],
 ["yoshitsugu_aoe","tsuguyoshi","t"],["naotsugu","tsugunao","t"],
 ["kunishige_mizuta","kunishige_oyogo","t"],
 # Sōshū
 ["hiromasa","hirotsugu_soshu","t"],["tsunahiro","tsunaie_soshu","t"],
 # Mino and Mino-descended
 ["kanefusa","ujifusa_seki","f"],["kanetsune","kanetsune_shinto","t"],
 ["kuninaga_akasaka","hironaga_senjuin","t"],["kuninaga_akasaka","morikuni_senjuin","t"],
 ["nobutaka","nobutaka_hoki2","f"],["masatsune_owari","masatsune_sagami2","f"],
 # Hokuriku / provinces
 ["kunitoshi_rai","tomoshige","t"],["tomoshige","yukimitsu_fuji","t"],
 ["kiyomitsu_kaga","kiyomitsu_harima","f"],["yoshiie_darani","katsukuni","t"],
 ["kunimitsu_uda","kunimune_uda","t"],["kunimune_uda","kunitsugu_uda","t"],
 ["masaie","masaie4","f"],["kiyonaga_nio","kiyozane_nio","t"],
 ["tomoyuki_takada","nagamori_takada","t"],["yoshisuke_shimada","sukemune_shimada","t"],
 ["gassan_ko","sadayoshi_gassan","t"],
 ["yasuyuki","yukiyasu","t"],["yasuyuki","yasuhira_nami","t"],["yasuyuki","shigeyoshi_nami","t"],["yasuyuki","hiroyasu_nami","t"],
 ["yoshisada_bungo","yukihira","t"],
 ["tadayoshi1","munetsugu_hizen","t"],
 ["masanaga_oshu","nagamichi","f"],
 # Osaka / Edo / Echizen shintō
 ["sukehiro","sukezane_osaka","s"],["sukehiro","terukane","i"],
 ["kunisada1","kuniyasu_higo","s"],["korekazu","nagayuki","i"],
 ["yoshimichi_osaka","yoshimichi_osaka2","f"],["yoshimichi_osaka","kunimasa_osaka","f"],
 ["kunitsuna_osaka","ikkanshi_tadayuki","t"],["nobuyoshi","nobuyoshi_takai","t"],
 ["yasutsugu2","tsuguhira","s"],["yasutsugu1","sadakuni_echizen","t"],["yasutsugu1","yasusada","t"],
 ["masahiro_hojoji","kunimasa_hojoji","t"],["masahiro_hojoji","sadakuni_hojoji","t"],["masahiro_hojoji","kuniyoshi_hojoji","t"],
 ["korekazu","mitsuhira_ishido","s"],
 ["masafusa","masakiyo","t"],["masakiyo","masayoshi_satsuma","t"],
 # Shinshintō and gendai
 ["masahide","sukemasa","s"],["sukemasa","masaaki","s"],
 ["masayoshi_hosokawa","yukihide","t"],["yukihide","tomotaka","s"],
 ["yoshikuni_tosa","yoshikuni_onizuka","t"],
 ["akihide_kurihara","akitsugu","s"],["akihide_kurihara","shigetsugu","i"],
 ["akihira","kiyohira_miyairi","s"],["akihira","kunihira","s"],["akihira","masahira_fujiyasu","s"],
 ["sadatsugu_gd","sadayoshi_enomoto","t"],
]

def main():
    S = json.load(open('data/smiths.json'))
    ids = {r[0] for r in S}
    L = json.load(open('data/lineage.json'))
    have = {(a, b) for a, b, _ in L['edges']}
    bad = [e for e in EDGES if e[0] not in ids or e[1] not in ids]
    assert not bad, bad
    new = [e for e in EDGES if (e[0], e[1]) not in have and (e[1], e[0]) not in have]
    L['edges'] += new
    open('data/lineage.json', 'w').write(json.dumps(L, ensure_ascii=False, separators=(',', ':')))
    print('added', len(new), 'edges; total', len(L['edges']))

main()
