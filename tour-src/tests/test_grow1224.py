# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・ブラウザ不要): キングとルルの成長と選択肢を全都市に広げる(キング task-5)。
  キングの依頼: 全都市で選択肢を点検し、量を増やす。後半ほど「一歩出る・思ってもいなかった」が増える。「ここぞ」は困った場面だけ。
  全部同じ温度にしない。ルルの応援・お尻叩きを増やし、直近と同じ言葉を出さない。ルルのおっちょこちょいを少しずつ。心の声は多すぎない。
  決まり: 選択肢は文字だけ・選んだ文だけ発音・どれを選んでも進む(止めない)・数字や段階を画面に出さない・「復習」「テスト」「測定」を入れない・
          ルルは海外で日本語を話さない・必須の往復は増やさない。
  見ること:
    D  台本: 都市ごとの数(場面・カードの種類)・後半ほど増える傾向・ここぞは困った場面だけ・心の声の量・往復が増えていない・人物が減らない
    P  生成ページ: 足した英文・応援が入っている・カードの文字に禁止の言葉と数字が無い
    H  ページを node で動かす(tests/grow1222_harness.js の ALL1224): 全場面の全カードを1枚ずつ選び、止まらない・選んだ文だけ見本・
       段階に合うカードだけ出る・ここぞだけ光る・ルルの一言は英語でルルの声・応援は直近10個、細かく言う言葉は直近8個と重ならない
  マイク(声が通ったか)は実機でしか分からないので、発音が通ったところから進める(未確認)。
  実行: python3 -I -B tour-src/tests/test_grow1224.py(先に python3 tour-src/build.py)"""
import copy, glob, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    if not c: print('FAIL ' + m + ('' if info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
def plain(s): return re.sub(r'\*', '', s or '')

import data, cardlabel_data, wplane228_data, grow1222_data as GR, grow1224_data as G4
D0 = copy.deepcopy(data.D)
wplane228_data.apply(D0); cardlabel_data.apply(D0)
D1 = copy.deepcopy(D0)
GR.apply(D1)
by0 = dict((x['id'], x) for x in D0); by1 = dict((x['id'], x) for x in D1)
E, M, L = GR.STAGE_CITIES[:5], GR.STAGE_CITIES[5:10], GR.STAGE_CITIES[10:]
T = GR.tally()

# ---- D 台本 ----
print('都市  場面 いつも 一歩 思って ここぞ 心の声')
for c in GR.STAGE_CITIES + ['end']:
    r = T[c]; print('%-4s %4d %5d %4d %5d %5d %5d' % (c, r['scenes'], r['base'], r['step'], r['wow'], r['koko'], r['kj']))
ok(len(GR.SCENES) >= 100, 'D1 気持ち・行動の選択は100場面以上', len(GR.SCENES))
for c in GR.STAGE_CITIES:
    ok(T[c]['scenes'] >= 6, 'D2 %s 気持ち・行動の選択が6場面以上' % c, T[c]['scenes'])
def seg(a, k): return sum(T[c][k] for c in a)
sw = lambda a: seg(a, 'step') + seg(a, 'wow')
ok(sw(E) < sw(M) < sw(L), 'D3 一歩出る＋思ってもいなかったカードは 前半<中盤<後半', (sw(E), sw(M), sw(L)))
ok(seg(E, 'wow') == 0 and seg(M, 'wow') < seg(L, 'wow'), 'D4 思ってもいなかったカードは後半に集まる', (seg(E, 'wow'), seg(M, 'wow'), seg(L, 'wow')))
ok(min(T[c]['step'] + T[c]['wow'] for c in L) > max(T[c]['step'] + T[c]['wow'] for c in M), 'D5 後半のどの都市も、中盤のどの都市より一歩出る＋思ってもいなかったが多い',
   [(c, T[c]['step'] + T[c]['wow']) for c in M + L])
ok(min(T[c]['step'] for c in M) >= 5 and max(T[c]['step'] for c in E) <= 2, 'D6 一歩出るカードは中盤から', [(c, T[c]['step']) for c in E + M])
for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
    gs = [o['g'] for o in opts]
    if 'koko' in gs:
        ok(sid in G4.TROUBLE and gs.count('koko') == 1, 'D7 %s ここぞは困った場面だけ・1枚' % sid)
    ok('base' in gs and 2 <= len(opts) <= 4, 'D8 %s いつものカードがあり、2〜4枚' % sid, gs)
    c = GR.scene_city(sid)
    if c in M + L and sid != 'hnd_return':
        ok(any(g != 'base' for g in gs), 'D9 %s 中盤からは「いつも」以外のカードが1枚はある(同じ温度にしない)' % sid, gs)
    # 今ある選択肢は全部残る(キーも英文も)
    old = by0[sid]['pairs'][ti]['opts']; new = dict((o['k'], o) for o in by1[sid]['pairs'][ti]['opts'])
    given = dict((o['k'], o) for o in opts)
    for o in old:
        ok(o['k'] in new, 'D10 %s %s 今ある選択肢を消さない' % (sid, o['k']))
        if o['k'] in new and 'y' not in given.get(o['k'], {}):
            ok(new[o['k']]['y'] == o['y'], 'D11 %s %s 変えないカードの英文は台本のまま' % (sid, o['k']))
    for o in by1[sid]['pairs'][ti]['opts']:
        ok(o.get('fj') and JA.search(o['fj']) and not re.search(r'[0-9０-９]', o['fj']), 'D12 %s %s カードは日本語の文字(数字なし)' % (sid, o['k']), o.get('fj'))
        ok(not any(w in o['fj'] for w in GR.BANNED), 'D13 %s %s カードに禁止の言葉が無い' % (sid, o['k']))
        ok(o.get('y') and not JA.search(plain(o['y'])), 'D14 %s %s キングが言う英文がある' % (sid, o['k']))
        if o.get('rl'):
            ok(not JA.search(o['rl'][0]) and not re.search(r'\d', o['rl'][0]), 'D15 %s %s ルルの一言は英語(日本語・数字なし)' % (sid, o['k']), o['rl'])
grow = dict((k, len(by1[k]['pairs']) - len(by0[k]['pairs'])) for k in by0 if len(by1[k]['pairs']) != len(by0[k]['pairs']))
ok(grow == {'bkk_x_pty_elephant': 1}, 'D16 往復は増やさない(増えているのは 12/22 のバンコクの打ち明けの1往復だけ)', grow)
ok(len(D0) == len(D1), 'D17 場面の数は同じ')
ok(sorted(set((x.get('who'), x.get('sp')) for x in D0)) == sorted(set((x.get('who'), x.get('sp')) for x in D1)), 'D18 人物(話し手)は減らない・変わらない')
# 心の声: 多すぎない・前半ほど多い・短い日本語
kjs = [(sid, tadd['kj']) for sid, (ti, opts, sadd, tadd) in GR.SCENES.items() if tadd.get('kj')]
ok(all(T[c]['kj'] <= GR.KJ_MAX_CITY for c in GR.STAGE_CITIES), 'D19 心の声は1都市2つまで', [(c, T[c]['kj']) for c in GR.STAGE_CITIES])
ok(seg(E, 'kj') >= seg(M, 'kj') >= seg(L, 'kj') and seg(L, 'kj') == 0, 'D20 心の声は前半ほど多く、後半は置かない', (seg(E, 'kj'), seg(M, 'kj'), seg(L, 'kj')))
ok(all(len(k) <= GR.KJ_MAX_LEN and JA.search(k) and not re.search(r'[A-Za-z0-9]', k) for s, k in kjs), 'D21 心の声は短い日本語(1行)', kjs)
ok(len(kjs) <= len(GR.SCENES) // 6, 'D22 心の声は気持ち・行動の選択の6場面に1つまで(勉強っぽくしない)', (len(kjs), len(GR.SCENES)))
# ルルのおっちょこちょい: 中盤・後半の全都市と、前半のナイロビ〜アテネに1つずつ
ok(sorted(G4.CLUMSY) == sorted(c for c in GR.STAGE_CITIES if c != 'hnd'), 'D23 ルルのおっちょこちょいは羽田以外の全都市に1つ', sorted(G4.CLUMSY))
for c, (sid, k) in G4.CLUMSY.items():
    ok(GR.scene_city(sid) == c or sid.startswith(c), 'D24 %s おっちょこちょいの場面はその都市' % c, sid)
# ルルの応援・お尻叩き
keys = [p if isinstance(p, str) else p[0] for p in GR.PRAISE]
ok(len(keys) >= 70 and len(set(keys)) == len(keys), 'D25 ルルの応援は70以上でみんなちがう', len(keys))
ok(len([p for p in GR.PRAISE if isinstance(p, str)]) >= 60, 'D26 前半から言える応援が60以上')
ok(len(GR.NAG) >= 12 and len(set(GR.NAG)) == len(GR.NAG) and GR.NAG_KEEP < len(GR.NAG), 'D27 お尻を叩く言葉は12以上でみんなちがう', len(GR.NAG))
ok(all(not JA.search(s) and not re.search(r'\d', s) for s in keys + GR.NAG), 'D28 応援・お尻叩きは英語(日本語・数字なし)')
try:
    GR.check(D1); ok(True, 'D29 grow1222_data.check')
except AssertionError as e:
    ok(False, 'D29 grow1222_data.check', e)

# ---- P 生成ページ ----
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
pages = [p for p in pages if '/maptest/' not in p and '/ending/' not in p]
txt = dict(('/' + os.path.relpath(p, ROOT), open(p, encoding='utf-8').read()) for p in pages)
plan = {}
for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
    hit = [p for p, t in txt.items() if '"%s": {"who"' % sid in t or '"%s":{"who"' % sid in t]
    ok(bool(hit), 'P1 %s 生成ページに入っている' % sid)
    if hit: plan.setdefault(hit[0], []).append([sid, ti])
for p, t in txt.items():
    ok(all(json.dumps(k) in t for k in keys[40:45]) and '"nagKeep"' in t, 'P2 %s 増やした応援と細かく言う言葉の決まりが入っている' % p)

# ---- H ページを動かす ----
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
    json.dump(plan, f); pf = f.name
env = dict(os.environ, ALL1224=pf)
r = subprocess.run(['node', os.path.join(HERE, 'grow1222_harness.js'), ROOT], capture_output=True, text=True, timeout=1500, env=env)
os.unlink(pf)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
H = json.loads(r.stdout.strip().splitlines()[-1])
for p, v in H['pages'].items():
    ok(not v['errs'], 'H1 %s 動かして止まらない' % p, v['errs'])
SHOW = {'base': 0, 'koko': 0, 'step': 1, 'wow': 2}
npick = 0
for sid, (ti, opts, sadd, tadd) in GR.SCENES.items():
    v = H['scenes'].get(sid)
    ok(v is not None and not v.get('err'), 'H2 %s 場面を開ける' % sid, v and v.get('err'))
    if not v or v.get('err'): continue
    st = v['stage']
    c = GR.scene_city(sid)
    want = 2 if sid == 'hnd_return' else (0 if c in E else 1 if c in M else 2)
    ok(st == want, 'H3 %s 段階は起きる都市で決まる(友だちのトラブルは次の都市)' % sid, (st, want))
    full = by1[sid]['pairs'][ti]['opts']
    ok(v['phase'] == 'opts' and [b['k'] for b in v['all']] == [o['k'] for o in full], 'H4 %s 点検モードでは全部のカード' % sid, [b['k'] for b in v['all']])
    ok([b['k'] for b in v['btns']] == [o['k'] for o in full if SHOW[o['g']] <= st], 'H5 %s 段階に合うカードだけ出る' % sid, ([b['k'] for b in v['btns']], st))
    ok(len(v['btns']) >= 2, 'H6 %s どの段階でも2枚以上(選べる)' % sid, len(v['btns']))
    for b in v['all']:
        o = [o for o in full if o['k'] == b['k']][0]
        ok(b['lb'] == o['fj'] and (b['cur'] == '✦') == (o['g'] == 'koko') and ('koko1222' in b['cls']) == (o['g'] == 'koko'), 'H7 %s %s カードは日本語の文字・ここぞだけ光る' % (sid, b['k']), b)
        ok(not re.search(r'[0-9]', b['lb'] + b['cur']), 'H8 %s %s カードに数字・段階を出さない' % (sid, b['k']))
        q = v['picks'].get(b['k']); npick += 1
        ok(q and q['moved'], 'H9 %s %s どれを選んでも進む(止まらない)' % (sid, b['k']), q and q['said'][-2:])
        if not q: continue
        said = [s[0] for s in q['said']]
        ok(said and said[0] == plain(o['y']) and plain(q['cue']) == plain(o['y']), 'H10 %s %s 選んだ文だけ見本の声' % (sid, b['k']), said[:1])
        others = [plain(x['y']) for x in full if x['k'] != o['k'] and plain(x['y']) != plain(o['y'])]
        ok(not any(s in others for s in said), 'H11 %s %s 選ばなかった文は読み上げない' % (sid, b['k']))
        if o.get('rl'):
            who = 'lulu' if o['rl'][1] == 'Lulu' else 'npc'
            ok([o['rl'][0], who] in q['said'], 'H12 %s %s ルルの一言(英語の声)' % (sid, b['k']), q['said'])
        if o.get('rep') and len(o['rep']) > 2 and o['rep'][2] == 'Lulu':
            ok([o['rep'][0], 'lulu'] in q['said'], 'H13 %s %s ルルの反応はルルの声' % (sid, b['k']), q['said'])
        ok(all(not JA.search(s[0]) for s in q['said'] if s[1] == 'lulu'), 'H14 %s %s ルルは日本語を話さない' % (sid, b['k']))
    ok(v['kj'] == tadd.get('kj'), 'H15 %s 心の声は置いた場面だけ' % sid, (v['kj'], tadd.get('kj')))
ok(npick >= 350, 'H16 全部のカードを1枚ずつ選んだ', npick)
late_only = [p[0] for p in GR.PRAISE if not isinstance(p, str)]
for k, st in (('early', 0), ('late', 2)):
    e = H[k]; pr, ng = e['pr'], e['nag']
    ok(e['stage'] == st, 'H17 %s の段階' % k, e['stage'])
    ok(all(p in keys for p in pr) and all(pr[i] not in pr[max(0, i - 10):i] for i in range(len(pr))), 'H18 %s ルルの応援は直近10個と同じ言葉を出さない(400回)' % k)
    ok(all(n in GR.NAG for n in ng) and all(ng[i] not in ng[max(0, i - GR.NAG_KEEP):i] for i in range(len(ng))), 'H19 %s 細かく言う言葉は直近%d個と同じ言葉を出さない(200回)' % (k, GR.NAG_KEEP))
    ok(len(set(ng)) == len(GR.NAG), 'H20 %s 細かく言う言葉は全部使われる' % k, len(set(ng)))
    ok(e['lp'] <= 10 and e['ln'] <= GR.NAG_KEEP, 'H21 %s 覚えておく数は決まった数まで' % k, (e['lp'], e['ln']))
ok(not any(p in late_only for p in H['early']['pr']) and len(set(H['early']['pr'])) == len(keys) - len(late_only), 'H22 前半: 後半だけの言葉は出ない・それ以外は全部出る', len(set(H['early']['pr'])))
ok(len(set(H['late']['pr'])) == len(keys), 'H23 後半: 全部の応援が出る', len(set(H['late']['pr'])))

print('%s %d/%d' % ('OK' if not fails else 'NG', count[0] - len(fails), count[0]))
sys.exit(1 if fails else 0)
