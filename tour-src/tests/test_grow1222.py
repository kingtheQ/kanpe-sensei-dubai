# -*- coding: utf-8 -*-
"""2026-12-22(恒常テスト・ブラウザ不要): キングとルルの成長と、気持ち・行動の選択(設計案 v1 をキングが「この形で進める」)。
  キングの依頼(成長パック): 最初は出てこなかった選択肢が、後半になるにつれて出てくる。いつもはヘタレだけど、ここぞという時に力を出せる選択肢。
  ルルは英語で、毎回ちがう言い方で応援する。サボったり成長が止まると細かく言う。人間になるため、わざとおっちょこちょいをする。
  見ること:
    D  台本: 代表6場面だけ feel になる・往復はバンコクの象の打ち明けの1往復だけ増える・人物(話し手)は減らない・カードの決まり
    P  生成ページ: 全ページに仕組み(GROW の表)が入る・画面に出す文字に「復習」「テスト」「測定」が無い
    H  ページを node で動かす(tests/grow1222_harness.js): カードの枚数(段階)・ここぞが光る・心の声・選んだ文だけ見本・反応→ルルの一言・
       段階の決め方(5都市ずつ・一歩出るカード6回で1都市早く・帰りの羽田は後半)・点検モードは全部・応援が直近10個と重ならない・
       後半だけの言葉・細かく言う・久しぶり・中盤から「いつも」が続いたとき
  マイク(声が通ったか)は実機でしか分からないので、発音が通ったところから進める(未確認)。
  実行: python3 -I -B tour-src/tests/test_grow1222.py(先に python3 tour-src/build.py)"""
import copy, glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

import data, cardlabel_data, wplane228_data, grow1222_data as GR
# ---- D 台本 ----
D0 = copy.deepcopy(data.D)
wplane228_data.apply(D0); cardlabel_data.apply(D0)
D1 = copy.deepcopy(D0)
GR.apply(D1)
by0 = dict((x['id'], x) for x in D0); by1 = dict((x['id'], x) for x in D1)
feel = [x['id'] for x in D1 for p in x['pairs'] if isinstance(p, dict) and p.get('feel')]
import grow1224_data as G4
ext = set(e['sid'] for M in G4._mods() for e in getattr(M, 'FEEL', []) + getattr(M, 'KOKO', []))
ok(sorted(feel) == sorted(set(GR.SCENES) | ext) and len(feel) == len(set(feel)), 'D1 feel の番は代表の場面と grow1224 の場面だけ(1場面に1つ)', sorted(set(feel) ^ (set(GR.SCENES) | ext)))
grow = dict((k, len(by1[k]['pairs']) - len(by0[k]['pairs'])) for k in by0 if len(by1[k]['pairs']) != len(by0[k]['pairs']))
ok(grow == {'bkk_x_pty_elephant': 1}, 'D2 往復が増えるのはバンコクの象(ルルの打ち明け)の1往復だけ', grow)
ok(len(D0) == len(D1), 'D3 場面の数は同じ', (len(D0), len(D1)))
def people(D): return sorted(set((x.get('who'), x.get('sp')) for x in D))
ok(people(D0) == people(D1), 'D4 人物(話し手)は減らない・変わらない')
for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
    p = by1[sid]['pairs'][ti]
    ok(not p.get('cards') and not p.get('ck'), 'D5 %s カード(英語の単語)をやめて文字の選択に' % sid)
    gs = [o['g'] for o in p['opts']]
    ok(all(o.get('fj') and re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', o['fj']) for o in p['opts']), 'D6 %s カードは日本語の文字' % sid)
    ok('base' in gs, 'D7 %s どの段階でも出る「いつも」のカードがある' % sid, gs)
    ok(all(o.get('y') for o in p['opts']), 'D8 %s どのカードにもキングが言う英文' % sid)
    old = dict((o['k'], o) for o in by0[sid]['pairs'][ti]['opts'])
    for o in p['opts']:
        if o['k'] in old and o['k'] not in [x['k'] for x in opts if 'y' in x]:
            ok(o['y'] == old[o['k']]['y'], 'D9 %s %s 変えないカードの英文は台本のまま' % (sid, o['k']))
ok([o['g'] for o in by1['hnd_ev_ca_ow']['pairs'][0]['opts']].count('koko') == 1, 'D10 羽田の機内放送に「ここぞ」が1枚')
ok(by1['hnd_return'].get('gst') == 2, 'D11 帰りの羽田は後半あつかい')
ok(by1['nbo_bag1']['pairs'][3].get('kj') == '重い……でも、言えない', 'D12 ナイロビのスーツケースにキングの心の声')
try:
    GR.check(D1); ok(True, 'D13 grow1222_data.check(ルルの台詞は英語・数字なし・禁止の言葉なし)')
except AssertionError as e:
    ok(False, 'D13 grow1222_data.check', e)
ok(len(GR.PRAISE) >= 80 and len(set(p if isinstance(p, str) else p[0] for p in GR.PRAISE)) == len(GR.PRAISE), 'D14 ルルの応援は80以上でみんなちがう')
ok(GR.STAGE_CITIES[:5] == ['hnd', 'nbo', 'doh', 'rvn', 'ath'] and GR.STAGE_CITIES[5:10] == ['rom', 'zur', 'fra', 'lon', 'lis'], 'D15 5都市ずつ(スター券のルート順)')

# ---- P 生成ページ ----
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
pages = [p for p in pages if '/maptest/' not in p and '/ending/' not in p]
for p in pages:
    t = open(p, encoding='utf-8').read()
    rel = os.path.relpath(p, ROOT)
    ok('var GROW={"cities"' in t and 'function feelOpts' in t, 'P1 %s 成長の仕組みが入っている' % rel)
    ok("T.feel?feelOpts:" in t, 'P2 %s 選択の番で feel を見る' % rel)
for sid in GR.SCENES:
    for o in GR.SCENES[sid][1]:
        for w in GR.BANNED: ok(w not in o['fj'], 'P3 %s カードに「%s」が無い' % (sid, w))

# ---- H ページを動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'grow1222_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
H = json.loads(r.stdout.strip().splitlines()[-1])
for k, v in H.items():
    ok(not v.get('err') and not v.get('errs'), 'H1 %s 動かして止まらない' % k, (v.get('err'), v.get('errs')))
def keys(v): return [b['k'] for b in v['btns']]
def said(v, who): return [s[0] for s in v.get('said', []) if s[1] == who]
ca, bag, sa, bus, ele, ret = H['ca'], H['bag'], H['santa'], H['bus'], H['ele'], H['ret']
ok(keys(ca) == ['me', 'again', 'yes'] and ca['stage'] == 0, 'H2 羽田(前半)の機内放送は3枚', keys(ca))
ok([b['cls'] for b in ca['btns'] if b['g'] == 'koko'] == ['dq koko1222'], 'H3 ここぞのカードだけ光る')
ok(ca['btns'][0]['lb'] == 'えっ、ぼくが……？', 'H4 カードは日本語の文字だけ', ca['btns'][0])
ok(ca['cue'] == '*Leave* it to *me*.' and ca['said'][0][0] == 'Leave it to me.', 'H5 選んだ文だけ見本の声', ca['said'][:1])
ok('Whoa... King?!' in said(ca, 'lulu'), 'H6 ここぞのあとルルが驚く(ルルの声)', ca['said'])
ok(json.loads(ca['gr'])['b'] == 1 and json.loads(ca['gr'])['k'] == 1, 'H7 一歩出るカード・ここぞの回数を覚える', ca['gr'])
ok(ca['after'] == [None], 'H8 割りこみの場面では場面のあとの応援を出さない')
ok(keys(bag) == ['no', 'yes'] and bag['kj'] == '重い……でも、言えない', 'H9 ナイロビ(前半)は2枚と心の声', (keys(bag), bag['kj']))
sv = bag['said']
ok([x[0] for x in sv][-2:] == ['Are you sure, my dear? Okay, strong man!', 'King, your face is red!'] and sv[-1][1] == 'lulu', 'H10 相手の反応→ルルの一言の順', sv)
ok(bag['tiAfter'] == 4, 'H11 次の番へ進む(往復は増えない)', bag['tiAfter'])
A = bag['after']
ok(A['show'] == [False, False, True, True, True, True], 'H12 段階ごとに出るカード(一歩出る=中盤から・思ってもいなかった=後半・ここぞ/いつも=いつでも)', A['show'])
ok(A['chk'] == [True, True], 'H13 点検モードでは全部のカード')
ok(A['st'] == [0, 1, 1, 1, 2, 2, 2, 2, 0, 2], 'H14 段階: アテネ=前半(6回選ぶと中盤)・ローマ/リスボン=中盤(6回でリスボンは後半)・NY/シドニー/ホノルル/バンコク=後半・羽田=前半', A['st'])
pr = A['pr']
ok(all(p and not re.search(r'[\u3040-\u30ff\u4e00-\u9fff\d]', p) for p in pr), 'H15 応援は英語(数字なし)')
ok(all(pr[i] not in pr[max(0, i - 10):i] for i in range(len(pr))), 'H16 応援は直近10個と同じ言葉を出さない')
late = [p if isinstance(p, str) else p[0] for p in GR.PRAISE if not isinstance(p, str)]
ok(not any(p in late for p in pr), 'H17 後半だけの言葉は前半に出ない')
ok(len(set(pr)) >= 30, 'H18 60回で30種類以上', len(set(pr)))
ok(A['nag'] in GR.NAG, 'H19 1場面でルルに2回言わせたら細かく言う', A['nag'])
ng = A['nags']
ok(len(ng) == 30 and all(x in GR.NAG for x in ng) and all(ng[i] not in ng[max(0, i - 5):i] for i in range(len(ng))), 'H19b お尻叩きは直近5つと同じ言葉を出さない', ng)
ok(A['away'] == [GR.AWAY, A['away'][1]] and A['away'][1] != GR.AWAY, 'H20 久しぶり(3日以上)は最初の1回だけ', A['away'])
ok(A['quiet'] == [GR.NAG_QUIET, 'Lulu'], 'H21 中盤から「いつも」が4回続くとルルが言う', A['quiet'])
ok(A['again'] == [None, 3], 'H22 聞き返しは「いつも」に数えない', A['again'])
ok(A['step'] == [None, 0], 'H23 一歩出るカードで数え直し', A['step'])
ok(keys(sa) == ['health', 'safe', 'lulu'] and sa['stage'] == 0, 'H24 ロヴァニエミ(前半)は3枚(好奇心のカードは前半から)', keys(sa))
ok([x[0] for x in sa['said']][-2:] == ["Me? It's... a secret!", 'Ho ho. Some wishes take time.'] and sa['said'][-2][1] == 'lulu' and sa['said'][-1][1] == 'npc',
   'H25 ルルの照れ→サンタ(話す人がルル以外ならその場の相手の声)', sa['said'])
ok(keys(bus) == ['down', 'front', 'run'] and bus['stage'] == 1, 'H26 ロンドン(中盤)は一歩出るカードが加わって3枚', keys(bus))
ok("King, you're faster than me today!" in said(bus, 'lulu'), 'H27 ロンドン: ルルの一言', bus['said'])
ok("Well, I'm only two!" in bus['after'], 'H28 ロンドン: ルルは2さい(提案C)', bus['after'])
ok(keys(ele) == ['dry', 'splash', 'back', 'guard'] and ele['stage'] == 2, 'H29 バンコク(後半)は思ってもいなかったカードが加わって4枚', keys(ele))
ok('King... you noticed?' in said(ele, 'lulu'), 'H30 バンコク: ルルをかばう→ルル', ele['said'])
ok(ele['after']['last'].startswith('King, can I tell you a secret?') and ele['turns'] == 6, 'H31 バンコク: 最後にルルの打ち明け(1往復)', ele['after']['last'])
ok(any(p in late for p in ele['after']['pr']), 'H32 後半では後半だけの言葉も出る')
ok(keys(ret) == ['home', 'son', 'tell'] and ret['stage'] == 2, 'H33 帰りの羽田は後半(3枚)', keys(ret))
ok(any(s.startswith('A month ago, you said') for s in said(ret, 'lulu')), 'H34 帰りの羽田: ルルが1日目を思い出す', ret['said'])

print('%s %d/%d' % ('OK' if not fails else 'NG', count[0] - len(fails), count[0]))
sys.exit(1 if fails else 0)
