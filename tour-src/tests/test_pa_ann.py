# -*- coding: utf-8 -*-
"""恒常テスト(ブラウザ不要): 空港アナウンス ― 環境音に、その国の言葉の場内放送が入っている。
  キングの依頼(2026-12-17): 空港は何回も出てくる大切な場面。環境音に現地語のアナウンスを入れる。実際の空港のように、現地語と英語が一緒に入る。
    ・国ごとに現地語を分ける(アテネ=ギリシャ語、ローマ=イタリア語、チューリッヒ=ドイツ語、ロンドン=英語、リスボン=ポルトガル語、バンコク=タイ語、シンガポール=英語)
    ・環境音として小さめ。会話の邪魔にならない
    ・搭乗案内・最終案内。便名・時刻は架空(実在の便名は使わない)
    ・チャイム(ピンポーン)も入れる
    ・空港の場面すべて(到着・出発・荷物受取・ゲート)
  T 台本: 対象の音(terminal 系 13 本＋駅 4 本)が全部あり、言語が決まりどおり。現地語の行はその言語の文字、英語は英語。現地語と英語は同じ数字(便・ゲート・ホーム)
  F 架空: 航空会社の名前・記号(KL123 のような形)・時刻が台本に無い
  P 場面: 各都市の到着・荷物受取・出発・ゲートの全部の場所が、放送の入った音に当たる(amb236_data の PLACE)
  M 実物: 書き出した mp3 を読み直し、放送の窓が bed(ざわめきだけの窓)より声の帯域で +1.5〜+9 dB 大きい(聞こえるが小さめ)・どの瞬間も -14 dBFS 以下・
     放送の記録(pa_ann_metrics.json)が今の台本の合成と合っている(台本を直して mp3 を作り直し忘れていない)
  C チャイム: 放送のたびにチャイムが先に鳴り、現地語 → 英語の順。放送どうしが重ならず、1周(60秒)に収まる
  実際の聞こえ方(合成音声の自然さ・各言語の言い回し・iPhone の消音スイッチ)は実機・ネイティブの耳で確認する(ここでは確かめられない)。
  実行: python3 -I -B tour-src/tests/test_pa_ann.py(合成の確認には pip install espeakng-loader と ffmpeg。無ければその項目だけ SKIP と出す)"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import amb236_data as AD
import pa_ann_data as PA
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

AMBDIR = os.path.join(ROOT, 'tour', 'assets', 'amb')
# ---- T: 台本の表 ----
want = sorted(k for k, v in AD.SOUNDS.items() if v[1].startswith('terminal') or v[1].startswith('station'))
ok(len(want) == 17, 'T 空港(terminal 系)13 本＋駅(station 系)4 本の音がある', len(want))
ok(sorted(PA.ANN) == want, 'T 台本の表(ANN)が、その 17 本ぜんぶにあり、余分なものが無い', sorted(set(PA.ANN) ^ set(want)))
LANG = {'ath-terminal': 'el', 'rom-terminal': 'it', 'zur-station': 'de', 'fra-station': 'de', 'lon-terminal': 'en', 'lis-terminal': 'pt',
        'bkk-terminal': 'th', 'sin-terminal': 'en', 'hnd-terminal': 'ja', 'nbo-terminal': 'sw', 'doh-terminal': 'ar', 'rvn-terminal': 'fi',
        'syd-terminal': 'en', 'nyc-terminal': 'en', 'hnl-terminal': 'en', 'rom-station': 'it', 'lon-station': 'en'}
for k, lg in sorted(LANG.items()):
    ok(PA.ANN[k]['lang'] == lg, 'T %s の放送の言語は %s' % (k, lg), PA.ANN[k]['lang'])
    evs = PA.ANN[k]['events']
    ok([e['t'] for e in evs] == ['boarding', 'final'], 'T %s は 搭乗(乗車)案内 → 最終案内 の 2 回' % k, [e['t'] for e in evs])
    for e in evs:
        if lg == 'en':
            ok(e['loc'] is None, 'T %s %s: 英語圏は英語だけ(現地語の行なし)' % (k, e['t']))
        else:
            ok(e['loc'] is not None and re.search(PA.SCRIPT_RE[lg], e['loc'][1]) is not None and e['loc'][0].split('+')[0].split('-')[0] == lg,
               'T %s %s: 現地語の行は %s の文字で、声も %s' % (k, e['t'], lg, lg), e['loc'])
            ok(re.findall(r'\d+', e['loc'][1]) == re.findall(r'\d+', e['en'][1]),
               'T %s %s: 現地語と英語で同じ数字を言う' % (k, e['t']), (re.findall(r'\d+', e['loc'][1]), re.findall(r'\d+', e['en'][1])))
        en = e['en'][1]
        ok(re.fullmatch(r"[A-Za-z0-9 .,:'-]+", en) is not None and e['en'][0].startswith('en'), 'T %s %s: 英語の行は英語の文字と英語の声' % (k, e['t']), e['en'])
        ok(re.search(r'\b(flight|train)\b', en, re.I) is not None, 'T %s %s: 英語の行が便か列車の案内' % (k, e['t']), en)
    kind = PA.ANN[k]['kind']
    ok((kind == 'rail') == (AD.SOUNDS[k][1].startswith('station')), 'T %s: 駅の音は列車、空港の音は便の案内' % k)
# ---- F: 架空 ----
BAD_WORDS = r'Airlines?|Airways?|\bAir\b|Lufthansa|Emirates|Qatar|Qantas|Finnair|Aegean|Swiss|\bTAP\b|\bITA\b|\bANA\b|\bJAL\b|Delta|United|American|Hawaiian|Jetstar|Eurostar|Thalys|\bICE\b|\bSBB\b|Trenitalia'
for k, v in PA.ANN.items():
    for e in v['events']:
        for nm in ('loc', 'en'):
            if not e[nm]: continue
            t = e[nm][1]
            ok(re.search(r'\b([A-Z]{2,3}|[A-Z]\d|\d[A-Z])\s?\d{1,4}\b', t) is None and re.search(BAD_WORDS, t) is None,
               'F %s %s %s: 航空会社の名前・便名の記号が無い(数字だけの架空の便)' % (k, e['t'], nm), t)
            ok(re.search(r'\d{1,2}:\d{2}|\b\d{1,2}\s?(am|pm|o\'clock)\b', t, re.I) is None, 'F %s %s %s: 時刻を言わない(架空でも実在の時刻とぶつけない)' % (k, e['t'], nm), t)
# ---- P: 場面 ----
CITY = {
    'hnd-terminal': ['hcheckin', 'hsec', 'hexit', 'hgate', 'hboard', 'hreturn'],
    'nbo-terminal': ['immig', 'bag', 'sim', 'qcheckin', 'nsec', 'duty', 'gate'],
    'doh-terminal': ['dimmig', 'dbag', 'dsim', 'dcounter', 'dsouth', 'dgate'],
    'rvn-terminal': ['rimmig', 'rbag', 'rlobby', 'rwifi', 'rchk', 'rsec', 'rshop', 'rgate'],
    'ath-terminal': ['aimmig', 'acheck', 'adepimm', 'agate'],
    'rom-terminal': ['mbag', 'minfo'],
    'rom-station': ['mdtick', 'mdplat'],
    'zur-station': ['zarr', 'zlock', 'zinfo', 'zboard', 'zticket'],
    'fra-station': ['farr', 'ftram', 'finfo', 'fboard', 'fticket'],
    'hnl-terminal': ['hnform', 'hnbag', 'hnlei', 'hnboard', 'hnticket', 'hngate'],
    'syd-terminal': ['simmig1', 'simmig2', 'squar', 'scheck', 'sexit', 'sgate'],
    'sin-terminal': ['sgimm1', 'sgimm2', 'sgcust', 'sgcheck', 'sgboard', 'sggate'],
    'nyc-terminal': ['nyimmig', 'nybag', 'nycust', 'nyboard', 'nyticket', 'nygate', 'nyarrinfo', 'nydepgrp'],   # 2026-12-18 ニューヨーク増量: 空港の寄り道2か所(到着の案内所・搭乗口)にも場内放送が当たる
    'lis-terminal': ['limmig', 'lbag', 'lcheck', 'ldepexit', 'lgate'],
    'lon-station': ['uarr', 'uinfo', 'ubag'],
    'lon-terminal': ['udboard', 'udtick', 'udgate'],
    'bkk-terminal': ['kimm1', 'kimm2', 'kdtax', 'kdcheck', 'kdgate'],
}
ok(sorted(CITY) == want, 'P 17 本の音ぜんぶに、当たる場所の一覧がある', sorted(set(CITY) ^ set(want)))
npl = 0
for snd, ids in sorted(CITY.items()):
    for i in ids:
        npl += 1
        ok(AD.PLACE.get(i) == snd, 'P 場所 %s は %s(放送つき)に当たる' % (i, snd), AD.PLACE.get(i))
print('     (到着・荷物受取・出発・ゲートの場所 %d か所)' % npl)
# 逆: 放送つきの音に当たる場所は、上の一覧に全部ある(一覧の抜けを見つける)
allp = {i for ids in CITY.values() for i in ids}
extra = sorted(i for i, s in AD.PLACE.items() if s in PA.ANN and i not in allp)
ok(not extra, 'P 放送つきの音に当たる場所は、一覧に全部ある', extra)

# ---- C/M: 放送の時刻と書き出した音 ----
MET = os.path.join(ROOT, 'tour-src', 'pa_ann_metrics.json')
met = json.load(open(MET)) if os.path.exists(MET) else {}
ok(sorted(met) == want, 'M 放送の記録(pa_ann_metrics.json)が 17 本ぜんぶ', sorted(set(met) ^ set(want)))
P = 60.0
for k in want:
    m = met.get(k) or {}
    ev = m.get('events') or []
    ok(len(ev) == 2 and [e['t'] for e in ev] == ['boarding', 'final'], 'C %s: 放送の記録は 搭乗 → 最終 の 2 回' % k, ev)
    prev_end = -1
    good = True; why = ''
    for e in ev:
        ch, en = e['chime'], e['en']
        loc = e.get('loc')
        seq = [ch[0], (loc or en)[0]] + ([loc[1], en[0]] if loc else []) + [en[1]]
        if not (all(seq[i] <= seq[i + 1] for i in range(len(seq) - 1)) and ch[1] - ch[0] >= 2.0 and (loc or en)[0] < ch[1] and ch[0] > prev_end and en[1] <= P - 0.5 and abs(e['end'] - en[1]) < 0.02):
            good = False; why = e
        prev_end = e['end']
    ok(good, 'C %s: チャイム → 現地語 → 英語 の順・重ならない・1周(60秒)に収まる' % k, why)
    ok((PA.ANN[k]['events'][0]['loc'] is None) == all('loc' not in e for e in ev), 'C %s: 英語だけの空港は記録にも現地語が無い' % k)
    g = m.get('gain_db')
    ok(g is not None and 1.5 <= g <= 9.0, 'M %s: 放送の窓が bed より声の帯域で +1.5〜+9 dB(聞こえるが小さめ) %s' % (k, g), m)
    ok(m.get('speech_db', 0) <= -30.0, 'M %s: 放送の声の帯域の大きさ %s dBFS(会話の声 -16〜-20 より 14 dB 以上小さい)' % (k, m.get('speech_db')), m)
    ok(m.get('speech_frames', 0) >= 40 and m.get('bed_frames', 0) >= 20, 'M %s: 測った窓の数が十分(放送 %s 窓・bed %s 窓)' % (k, m.get('speech_frames'), m.get('bed_frames')))
    ok(os.path.exists(os.path.join(AMBDIR, k + '.mp3')), 'M %s.mp3 がある' % k)
gm = json.load(open(os.path.join(ROOT, 'tour-src', 'amb236_metrics.json')))
for k in want:
    ok(gm[k]['peak_db'] <= -14.0 and -46 <= gm[k]['rms_db'] <= -34 and gm[k]['above4k'] < 0.01, 'M %s: 全体の大きさ・いちばん大きい瞬間・高い音の割合がめあて内(放送を足しても変わらない)' % k, gm[k])
# チャイムの表: 空港の都市ぜんぶに、都市ごとのチャイムがある
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
try:
    import amb236_gen as G
    cities = {k.split('-')[0] for k in want if k.endswith('-terminal')}
    ok(cities == set(G.TERMINAL_CHIME), 'C 空港 13 都市ぜんぶに、都市ごとのチャイム(ピンポーン)の音の並びがある', sorted(cities ^ set(G.TERMINAL_CHIME)))
    ok(all(len(v) >= 2 for v in G.TERMINAL_CHIME.values()), 'C どのチャイムも 2 音以上(ピンポーン)')
except Exception as ex:
    G = None
    ok(False, 'C amb236_gen を読めない', ex)

# ---- M/T: 合成と書き出した mp3 を読み直して、記録・台本と合っているか(espeak-ng・ffmpeg があるとき) ----
try:
    import pa_tts
    pa_tts._init()
    have_tts = True
except Exception as ex:
    have_tts = False
    print('SKIP 合成の確認(espeakng-loader が無い): %s' % ex)
if have_tts:
    for k, v in PA.ANN.items():
        for e in v['events']:
            rec = next((r for r in met.get(k, {}).get('events', []) if r['t'] == e['t']), None)
            for nm in ('loc', 'en'):
                if not e[nm]: continue
                x = pa_tts.synth(*e[nm])
                sec = len(x) / pa_tts.SR
                ok(1.5 <= sec <= 14.0, 'T %s %s %s: 声が見つかり合成できる(%.1f秒。短すぎ・長すぎない)' % (k, e['t'], nm, sec), sec)
                if rec and nm in rec:
                    ok(abs((rec[nm][1] - rec[nm][0]) - sec) < 0.03, 'M %s %s %s: 記録の長さが今の台本の合成と同じ(mp3 の作り直し忘れが無い)' % (k, e['t'], nm), (rec[nm], sec))
if G is not None and shutil.which('ffmpeg'):
    for k in want:
        path = os.path.join(AMBDIR, k + '.mp3')
        a = G.ann_measure(k, path, met[k]['events'])
        ok(abs((a['speech_db'] - a['bed_db']) - met[k]['gain_db']) < 0.05,
           'M %s: mp3 を読み直した放送の窓の大きさが、記録と同じ(+%.2f dB)' % (k, a['speech_db'] - a['bed_db']), (a['speech_db'], a['bed_db'], met[k]))
else:
    print('SKIP mp3 の読み直し(ffmpeg が無い)')

print('\n%d 件中 %d 件が失敗' % (count[0], len(fails)))
sys.exit(1 if fails else 0)
