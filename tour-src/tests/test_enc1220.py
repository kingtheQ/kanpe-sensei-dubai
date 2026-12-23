# -*- coding: utf-8 -*-
"""2026-12-20(恒常テスト・ブラウザ不要): ルル呼び出しの出来事(カール・友達の再登場・知らない人の声かけ)と、行くたびに変わる単語カード。
キングの決定: カールは1か国に1回だけ、3回目くらいのルル呼び出しで。ほかの回は友達の再登場と、まだ行っていない国から来た知らない人。
知らない人は最初に「英語できる?」→ ▶A little.(短い文) ▶Sorry, no.(何も聞いてこない) ▶Yes, I do.(普通の長めの文)。国はランダム(候補12か国)。
声は Azure にある国の英語の声(無い国は多言語の声か近い英語の声)。英文はたくさん作ってランダムに組み合わせる・似た道案内の繰り返しはしない。
生成ページを node で動かして確かめる(tests/enc1220_harness.js)。画面の見た目・実際の声・マイクはブラウザと実機でしか分からない(未確認)。
実行: python3 -I -B tour-src/tests/test_enc1220.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import enc1220_data as E
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)

# ---- データ(英文) ----
JP = re.compile(r'[぀-ヿ㐀-鿿]')
allt = [t for t in E.OPENERS + E.NO_BYE + [x for c in E.CLOSE for x in c] + E.INTRO]
for tp in E.TOPICS:
    allt += [tp['lit'], tp['can']] + [o['y'] for o in tp['o']] + [o['rep'] for o in tp['o']]
allt += [x for x in E.REUNION_HI] + [x for p in E.REUNION_ME for x in p] + [q for q, _ in E.REUNION_ASK] + [x for _, a in E.REUNION_ASK for p in a for x in p] + [x for p in E.REUNION_BYE for x in p]
ok(not [t for t in allt if JP.search(t)], 'D1 画面の英文に日本語がない')
ok(not [t for t in allt if re.search(r'\d', t)], 'D2 英文に数字がない', [t for t in allt if re.search(r'\d', t)])
ok(not [t for t in allt if re.search(r'\b(beer|wine|alcohol|drunk|god|church|vote|president|dollars?|euros?|yen)\b', t, re.I)], 'D3 お酒・宗教・政治・お金の額の語がない')
ok(len(E.TOPICS) >= 25 and len(set(t['k'] for t in E.TOPICS)) == len(E.TOPICS), 'D4 話題は25以上・名前がぜんぶ違う', len(E.TOPICS))
ok(len(set(t['lit'] for t in E.TOPICS)) == len(E.TOPICS) and len(set(t['can'] for t in E.TOPICS)) == len(E.TOPICS), 'D5 話題の文はぜんぶ違う')
way = [t['k'] for t in E.TOPICS if re.search(r'\b(where is|which way|how do i get to|is it far)\b', t['lit'] + ' ' + t['can'], re.I)]
ok(len(way) <= 1, 'D6 道案内の話題は1つだけ(似た「〜はどこ?」を繰り返さない)', way)
kinds = collections.Counter(t['kind'] for t in E.TOPICS)
ok(len(kinds) >= 5 and kinds['odd'] >= 4 and kinds['shady'] >= 2, 'D7 話題の種類がばらける(聞く・褒める・話す・少し変・怪しい)', dict(kinds))
ok(all(any(o['end'] for o in t['o']) and all(o['end'] for o in t['o']) for t in E.TOPICS if t['kind'] == 'shady'), 'D8 怪しい人の話題は、どの答えでも締めなしで終わる(逃げる・断る)')
ok(any(re.search(r'(have to go|in a hurry|waiting)', o['y']) for t in E.TOPICS if t['kind'] == 'shady' for o in t['o']), 'D9 怪しい人から逃げる選択肢がある')
ok(all(len(t['lit'].split()) <= 8 for t in E.TOPICS), 'D10 「少し」の文は8語まで(短くやさしい)', [t['lit'] for t in E.TOPICS if len(t['lit'].split()) > 8])
ok(all(len(t['can'].split()) >= 12 and len(t['can'].split()) > len(t['lit'].split()) + 4 for t in E.TOPICS), 'D11 「話せる」の文は普通の長めの文(12語以上・「少し」より長い)', [t['k'] for t in E.TOPICS if len(t['can'].split()) < 12])
ok(all(2 <= len(t['o']) <= 3 for t in E.TOPICS), 'D12 答えは2〜3つ')
ok([x[0] for x in E.LEVEL] == ['lit', 'no', 'can'], 'D13 英語できる?の答えは ▶少し ▶話せない ▶話せる の順', E.LEVEL)
ok(len(E.OPENERS) >= 5 and len(E.CLOSE) >= 6 and len(E.NO_BYE) >= 3, 'D14 声のかけ方・締め・話せないときの返しを何通りも')
# 組み合わせの数(何が来るか分からない形): 国×声×声のかけ方×話題×答えの数の並び×締め
combo = sum(len(n['voices']) for n in E.NAT) * len(E.OPENERS) * len(E.TOPICS) * len(E.CLOSE)
ok(combo >= 10000, 'D15 組み合わせは1万通り以上', combo)
print('INFO 組み合わせ', combo)
# ---- 国と声 ----
NATK = [n['k'] for n in E.NAT]
ok(NATK[:12] == ['kor', 'ind', 'chn', 'jpn', 'tur', 'vnm', 'gbr', 'twn', 'phl', 'idn', 'tha', 'aus'] and NATK[12:] == ['can', 'irl', 'nzl', 'zaf', 'tza'], 'V1 候補は17か国(はじめの12か国＋2026-12-23 にカナダ・アイルランド・ニュージーランド・南アフリカ・タンザニア)', NATK)
kor = [v for n in E.NAT if n['k'] == 'kor' for v in n['voices']]
ok(kor and all(v[0].startswith('ko-KR-') for v in kor), 'V2 韓国の人は韓国(ko-KR)の声(北朝鮮の声は使わない)', kor)
ok(all(v[0].startswith('en-IN-') for n in E.NAT if n['k'] == 'ind' for v in n['voices']), 'V3 インドの人はインドの英語(en-IN)')
ok(all(v[0].startswith('en-PH-') for n in E.NAT if n['k'] == 'phl' for v in n['voices']) and all(v[0].startswith('en-AU-') for n in E.NAT if n['k'] == 'aus' for v in n['voices']), 'V4 フィリピン・オーストラリアはその国の英語(en-PH・en-AU)')
ok(all(v[0].startswith('ja-JP-') for n in E.NAT if n['k'] == 'jpn' for v in n['voices']) and all(v[0].startswith('zh-CN-') for n in E.NAT if n['k'] == 'chn' for v in n['voices']), 'V5 日本・中国の人は、その国の多言語の声(英語として読む)')
ok(all((v[2] == 1) == ('Multilingual' in v[0]) for n in E.NAT for v in n['voices']), 'V6 多言語の声の印(ml)が声の名前と合う')
ok(all(n.get('from_') is None for n in E.NAT if n['k'] == 'jpn'), 'V7 日本人は「日本から来た」と言わない(お互い日本人だと分からず聞いてくる)')
import speaker_gender as SG
ok(all(SG.SPRITE_GENDER.get(a['png'], ('?',))[0] == g for g, L in E.TEMP_ART.items() for a in L), 'V8 仮の絵の性別が、人物の登録(speaker_gender)と同じ', E.TEMP_ART)

# ---- 生成ページを node で動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'enc1220_harness.js'), ROOT], capture_output=True, text=True, timeout=1500)
ok(r.returncode == 0, 'R0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
P = json.loads(r.stdout.strip().splitlines()[-1])['pages']
for pg, v in P.items():
    ok(not v['errs'] and v['has'], 'R1 %s: 起動でエラーがなく、出来事の部品(ENC)が入っている' % pg, v['errs'])
    ok('st' in v and not v.get('stErr'), 'R2 %s: 知らない人・友達の場面を組み立てられる' % pg, v.get('stErr'))
    ok(v.get('art') and v['art'] != 'null' and not v.get('artErr'), 'R3 %s: 知らない人の場面の絵が、行き先の場面の絵を写して作れる(frArt)' % pg, (v.get('art'), v.get('artErr')))
    L = v.get('les') or []
    ok(len(L) == 4 and len(set(L[0] + L[1] + L[2])) == 15 and all(len(x) == 5 for x in L), 'W1 %s: レッスンは1回5語・3回で15語ぜんぶ違うカード(行くたびに違う)' % pg, L)
T = P['tour']['st']; ST = T['st']
ok(len(ST) == 3 * len(E.TOPICS) and not [x for x in ST if x.get('err')], 'S1 全話題×3つの答えで場面が始まる', len(ST))
ok(all(x['from'] == 'ev' and x['ev'] == 1 for x in ST), 'S2 割りこみ場面(ev)として始まる(寄り道・進み具合に足さない)')
ok(all(x['opts'] == ['A *little*.', '*Sorry*, *no*.', '*Yes*, *I* *do*.'] for x in ST), 'S3 最初の選択肢は「A little. / Sorry, no. / Yes, I do.」(文字だけ・選んでから発音)')
no = [x for x in ST if x['lv'] == 'no']
ok(all(x['n'] == 1 and x['rep'] and x['rep']['n'] in E.NO_BYE for x in no), 'S4 「話せない」: 相手は「わかった」と言って、何も聞いてこない(このあとの番なし)')
lit = [x for x in ST if x['lv'] == 'lit']; can = [x for x in ST if x['lv'] == 'can']
TP = dict((t['k'], t) for t in E.TOPICS)
ok(all(x['turns'][0]['npc'] == TP[x['tp']]['lit'] for x in lit), 'S5 「少し」: 短くやさしい文で聞いてくる')
ok(all(x['turns'][0]['npc'].endswith(TP[x['tp']]['can']) for x in can), 'S6 「話せる」: 普通の長めの文で聞いてくる(ときどき自己紹介から)')
ok(all(len(x['turns']) == (1 if TP[x['tp']]['kind'] == 'shady' else 2) for x in lit + can), 'S7 話題のあとは締めの1往復(怪しい人は締めなし)')
ok(all(x.get('endN', 2) == 2 for x in lit + can if TP[x['tp']]['kind'] != 'shady'), 'S8 逃げる・断る答えを選ぶと、そこで終わる')
ok(all(x['sp'].startswith('enc_') and x['who'] == 'Traveler' for x in ST), 'S9 話し手は知らない人の声(enc_<国>_<性別>)・札は Traveler')
ok(len(set(x['sp'] for x in ST)) >= 8, 'S10 国と声がばらける(ランダム)', sorted(set(x['sp'] for x in ST)))
az = dict(T['az']['sp'])
ok(sorted(az) == sorted(E.voices()) and all(az[k] == E.voices()[k][0] for k in az), 'S11 声の表(AZV_MAP)に知らない人の声が全部入っている', az)
ok(sorted(T['az']['ml']) == sorted(k for k, v in E.voices().items() if v[1]), 'S12 多言語の声の印(ml)が声の表に入る')
ok('<lang xml:lang="en-US">Hello there.</lang>' in T['ssml'] and T['vo'].get('ml') == 1, 'S13 多言語の声は英語として読む(SSML の lang)', T['ssml'])
ok(T['hook']['pick'], 'S14 選んだ答えでこのあとの番を組み立てる(evPick に差しこみ)')
ok(sorted(T['nat']) == sorted(NATK), 'S15 旅の外では%dか国ぜんぶが候補' % len(NATK))
FRS = T['fr']
ok(len(FRS) == 14 and all(f['sp'] == 'fr_' + f['c'] and f['n'] == 3 for f in FRS), 'F1 友達14人それぞれと、ばったり会う場面(3往復・友達の声)', [(f['c'], f['n']) for f in FRS])
ok(all(f['lines'][0]['npc'].count(f['who']) == 1 for f in FRS), 'F2 友達は最初に名前を言う(前の国で会った人だと分かる)')
ok(all(f['art'] and f['art']['png'].startswith('fr19') for f in FRS), 'F3 友達の絵は友達の場面と同じ絵')
# ---- 振り分け(1つの国の中で) ----
for pg in ('tour', 'athens'):
    S = P[pg]['sim']; visits = []
    for e in S['log']:
        if e['t'] == 'visit': visits.append([])
        else: visits[-1].append(e['t'])
    ok(all(v.count('carl') <= 1 for v in visits), 'C1 %s: カールは1つの国で1回まで' % pg)
    ok(all(len(v) <= S['cmax'] for v in visits) and S['cmax'] == E.ENC_CITY_MAX, 'C2 %s: 1つの国の出来事は %d 回まで' % (pg, E.ENC_CITY_MAX))
    pos = [v.index('carl') + 1 for v in visits if 'carl' in v]
    ok(pos and all(2 <= p <= 4 for p in pos), 'C3 %s: カールはその国の2〜4回目の出来事(3回目くらい)' % pg, collections.Counter(pos))
    c = collections.Counter(pos)
    ok(c[3] >= c[2] and c[3] >= c[4], 'C4 %s: 3回目がいちばん多い' % pg, dict(c))
    ok(all(v[0] == 'other' for v in visits if v), 'C5 %s: 国の最初の出来事はカールでない(毎回「助けて」にしない)' % pg)
    ok(sum(1 for v in visits if 'carl' in v) >= len(visits) * .95, 'C6 %s: 出来事が4回あれば、カールはどの国でも1回出る' % pg, (sum(1 for v in visits if 'carl' in v), len(visits)))
    th = S['th']
    ok(all(2 <= a <= 3 and 6 <= b <= 8 for a, b in th), 'C7 %s: 次の出来事までの目安はルル呼び出し2〜3回・場面6〜8' % pg, th[:5])
print('\nNG %d' % len(fails))
sys.exit(1 if fails else 0)
