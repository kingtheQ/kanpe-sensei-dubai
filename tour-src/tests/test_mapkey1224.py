# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・ブラウザ不要): 地図の鍵と日の進み。いまいる都市で詰まない・着く前の都市は寄り道も鍵・見た目は3つ。
  キング実機 2026-12-23(oneworld・本番モード)「ドーハの地図で、英語スクールと空港のカフェだけ開いて、ほかの15か所が全部鍵」「到着は済んだのに街が鍵で、次へ進む入口がない」。
  X 詰まり探し(oneworld。trip.js を動かす): 表の日 1〜16 × 朝・昼・夜・待ち × 遊んだ所 × 前の都市の記録あり/なし を全部、出発の最後まで遊び切れる。開いた場所は鍵に戻らない(休養日は除く)
  N はじめから: 券→羽田→ナイロビ→ドーハ→ロヴァニエミの出発まで、DAY 1〜13 が1つずつ・飛ばず進む
  F どの日・どの段階でナイロビから飛んでも、着いたドーハで詰まらない / M 券だけの古い記録を移した直後も詰まない / I 開かない間に日付が変わっても都市は閉じない
  G 次の日へ進む入口(dayGate): 休養日・到着を終えた6日目(ナイロビの記録なし)に出て、押すと夜の1枚→次の日の朝へ進む。途中の日には出ない
  P 14都市・両券(生成ページを動かす): 着く前は寄り道も含めて全部鍵 / スター券は着いた直後は到着の最初だけ開く・到着を終えると街と寄り道が開く / 休養日は全部閉じる
  K 3つの見た目が混ざらない: 鍵=これから開く / グレー(fin)=終わって、もう入れない / ふつう=入れる。済んだ手続きは必ずグレー・終わって入れない場所に鍵マークは付かない
  W 都市のページを開いただけでは、世界マップの「いま」は変わらない / L 一覧の oneworld のドーハは、乗り継ぎと滞在が分かれて出る
  Q 場所の名前と行き先: 空港の寄り道(*apt1・*apt2)の名前・アイコン・場面を固定し、名前どおりの場面かを場面ごとに見る。ほかの場所も名前・アイコン・最初の場面を固定(fixtures/place1224.json)
  実行: python3 -I -B tour-src/tests/test_mapkey1224.py(先に python3 -B tour-src/build.py)。画面は test_mapkey1224_ui.py"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []; n = [0]
def ok(c, m, info=''):
    n[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]), flush=True)
    if not c: fails.append(m)
def run(*a):
    r = subprocess.run(['node', os.path.join(HERE, 'mapkey1224_harness.js'), ROOT] + list(a), capture_output=True, text=True, timeout=400)
    if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[-900:])
    return json.loads(r.stdout.strip().splitlines()[-1])
PARTS = ['NBO DOH RVN ATH', 'FCO ZRH FRA LON LIS', 'JFK HNL SYD SIN BKK']
with ThreadPoolExecutor(3) as ex:
    ft = ex.submit(run, 'trip'); fp = [ex.submit(run, 'page', *p.split()) for p in PARTS]
    T = ft.result(); P = {}
    for f in fp: P.update(f.result())

# ---- X N F M I G ----
for c, r in T['exh'].items():
    ok(not r['bad'], 'X1 oneworld %s: %d 通りの記録で、出発の最後まで詰まらない' % (c, r['n']), r['bad'][:6])
    ok(not r['rel'], 'X2 oneworld %s: 開いた場所が、また鍵に戻らない(休養日は除く)' % c, r['rel'][:6])
L = T['natural']['log']; days = [int(m.group(1)) for x in T['natural']['cards'] for m in [re.search(r'(?<!\d)DAY (\d+) / (?!We |The |Tomorrow|Kenya|Goodbye|It is)', x)] if m]
ok([x[:2] for x in L] == [['NBO', 'ok'], ['DOH', 'ok'], ['RVN', 'ok']], 'N1 はじめから、ナイロビ→ドーハ→ロヴァニエミの出発まで詰まらない(前はロヴァニエミに着いた朝で止まっていた)', L)
ok(days == list(range(1, 14)), 'N2 朝の1枚の DAY が 1〜13 で1つずつ', days)
ok([x[2] for x in L] == [2, 6, 10], 'N3 着いた時の表の日は 2・6・10 のまま(今までどおり)', L)
ok(not T['flight']['bad'], 'F1 ナイロビのどの日・どの段階(%d 通り)から飛んでも、ドーハで詰まらない・DAY は下がらない' % T['flight']['n'], T['flight']['bad'])
ok(not T['migrate']['bad'], 'M1 券だけの古い記録(%d 通り・両券)を移した直後も詰まない' % T['migrate']['n'], T['migrate']['bad'])
ok(not T['idle']['bad'], 'I1 9日開かなくても、表の日・DAY・開いている場所は変わらない(oneworld)', T['idle']['bad'])
x = T['x']
for k, nm in (('rest', '休養日の昼'), ('restNight', '休養日の夜')):
    r = x[k]; ok(r['gate'] == 'night' and not r['open'] and not r['lock'], 'G1 8日目(%s): 組のある場所も寄り道も全部鍵で、夜の1枚への入口がある' % nm, r)
    ok(r['card'] and r['card'][0].startswith('DAY 8') and r['after'][:2] == [9, 'day'] and r['depOpen'], 'G2 8日目(%s): 入口→夜の1枚→9日目の朝→出発が開く(開き直しなし)' % nm, r)
r = x['arr48']; ok(r['gate'] == 'night' and r['after'][:2] == [7, 'day'] and r['townOpen'] and set(r['lock']) == {'dohapt1', 'dohschool'}, 'G3 6日目・到着完了(ナイロビの記録なし): 入口があり、寄り道は開いていて、進むと7日目で街が開く', r)
ok(x['arr34']['gate'] == '' and x['town']['gate'] == '', 'G4 到着の途中・街の途中には入口を出さない', (x['arr34']['gate'], x['town']['gate']))
ok(x['lostMorning']['gate'] == 'morning' and x['lostMorning']['depOpen'], 'G5 朝の1枚を開く前に地図へ戻ったときは、朝の入口が出る', x['lostMorning'])

# ---- P K ----
ARRP = dict(re.findall(r"(\w+):(\d)", re.search(r'var PROC1223=\{(.*?)\};', open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read(), re.S).group(1)))
def ids(r, k): return [s['id'] for s in r['spots'] if s['k'] == k]
for c, o in P.items():
    S, W, M = o['star'], o['ow'], o['misc']; allr = [(tk + ':' + st, r) for tk in ('star', 'ow') for st, r in o[tk].items()]
    ok(not any(r['errs'] for _, r in allr) and all(len(r['spots']) >= 10 for _, r in allr), 'P0 %s: ページが動き、地図の場所を読めた' % c, [(k, r['errs'][:1], len(r['spots'])) for k, r in allr][:3])
    for k in ('before', 'dayBefore', 'sameDayNotLanded'):
        for tk, D in (('スター券', S), ('oneworld', W)):
            if k in D: ok(all(s['k'] == 'lock' and not s['glow'] for s in D[k]['spots']), 'P1 %s %s(%s): 着く前は、寄り道も含めて %d か所が全部鍵' % (c, tk, k, len(D[k]['spots'])), [(s['id'], s['k']) for s in D[k]['spots'] if s['k'] != 'lock'])
    arr = [s for s in S['arrive']['spots'] if s['k'] == 'open']; A = [s['g'] for s in arr]
    ok(len(arr) >= 1 and all(g.endswith('_arr') for g in A) and all(s['k'] == 'lock' for s in S['arrive']['spots'] if not s['g'].endswith('_arr')), 'P2 %s スター券: 着いた直後は到着の場所だけ開き、街・出発・寄り道は鍵' % c, [(s['id'], s['k']) for s in S['arrive']['spots']])
    late = {'rvn_night', 'nbo_air', 'doh_hotel_am'}   # 215: その日の必須のあと・次の朝から
    town = [s for s in S['arrived']['spots'] if s['x'] or (s['g'] and not re.search('_(arr|dep)$', s['g']) and s['g'] not in late)]
    ok(town and all(s['k'] == 'open' for s in town) and all(s['k'] == 'lock' for s in S['arrived']['spots'] if s['g'].endswith('_dep')), 'P3 %s スター券: 到着を終えると、街と寄り道(%d か所)が開き、出発は鍵のまま' % (c, len(town)), [(s['id'], s['k']) for s in town if s['k'] != 'open'])
    dd = S['depday']['spots']; ok(all((s['k'] in ('open', 'lock')) == s['g'].endswith('_dep') for s in dd) and any(s['k'] == 'open' for s in dd), 'P4 %s スター券・出発の日: 戻れない街はグレー、出発は開くか鍵' % c, [(s['id'], s['k']) for s in dd])
    if 'left' in S: ok(all(s['k'] == 'fin' for s in S['left']['spots']), 'P5 %s スター券: もう出た都市は、鍵ではなくグレー' % c, [(s['id'], s['k']) for s in S['left']['spots'] if s['k'] != 'fin'])
    if 'early0' in W:
        g = lambda st, suf: [s['k'] for s in W[st]['spots'] if s['g'] and (s['g'].endswith('_' + suf) if suf != 'town' else not re.search('_(arr|dep)$', s['g']))]
        ok('open' in g('early0', 'arr') and set(g('early0', 'town')) == {'lock'}, 'P6 %s oneworld: 表の日が到着の日より前でも、到着の手続きは開く' % c, W['early0']['spots'][:4])
        ok(set(g('earlyArr', 'town')) == {'open'} and set(g('earlyArr', 'dep')) == {'lock'}, 'P7 %s oneworld: 同じ記録で到着を終えると街が開き、出発は鍵' % c, [(s['id'], s['k']) for s in W['earlyArr']['spots']])
        ok('open' in g('earlyTown', 'dep'), 'P8 %s oneworld: 必須を全部終えると出発が開く' % c)
        ok(set(g('late', 'town')) == {'open'} and 'open' in g('late', 'dep'), 'P9 %s oneworld: 表の日が過ぎていても、街を鍵に閉じ直さない' % c, [(s['id'], s['k']) for s in W['late']['spots']])
        ok(set(g('arrDone', 'town')) == {'lock'} and W['arrDone']['gate'] == 'night', 'P10 %s oneworld: 到着の日に到着を終えると、街は鍵のまま・次の日への入口が出る' % c, W['arrDone']['gate'])
        kinds = set(s['k'] for s in W['arrDone']['spots']); ok(kinds == {'fin', 'lock', 'open'}, 'K0 %s oneworld: 到着完了の地図に3つの見た目が同時に出る' % c, kinds)
    if 'rest' in W:
        r = W['rest']; ok(all(s['k'] != 'open' and not s['glow'] for s in r['spots']) and r['gate'] == 'night' and all(s['k'] == 'lock' for s in r['spots'] if s['x']), 'P11 %s oneworld 休養日: 入れる場所は0(寄り道も鍵)・夜の1枚への入口が出る' % c, [(s['id'], s['k']) for s in r['spots'] if s['k'] == 'open'])
    bad = []
    for k, r in allr:
        for s in r['spots']:
            proc = s['id'] in ARRP and ARRP[s['id']] == '1' and s['done']
            if proc and s['k'] != 'fin': bad.append((k, s['id'], '済んだ手続きがグレーでない'))
            if s['k'] == 'fin' and not (proc or (s['id'] in ARRP and s['done']) or k in ('star:depday', 'star:left')): bad.append((k, s['id'], '終わっていないのにグレー'))
            if s['glow'] and s['k'] != 'open': bad.append((k, s['id'], '入れないのに光る'))
    ok(not bad, 'K1 %s: 済んだ手続きは必ずグレー・これから開く場所はグレーにならない・入れない場所は光らない(%d 状態)' % (c, len(allr)), bad[:6])
    ok(all(s['k'] == 'open' for s in M['chk']['spots']), 'K2 %s: チェックモードは今までどおり全部開く' % c)
    if M.get('world'): ok(M['world']['got'] == M['world']['want'], 'W1 %s: 前の都市にいる記録でこのページを開いても、世界マップの「いま」は %s のまま' % (c, M['world']['want']), M['world'])
ok(len(P) == 14, 'P 14都市', sorted(P))
ok(P['DOH']['misc']['fin'] == [['dimmig', 'dbag'], ['dimmig', 'dbag', 'dsim', 'dride']], 'K5 グレーにする範囲は数字1つで切りかわる(0=手続きの2か所 / 1=到着の4か所)', P['DOH']['misc']['fin'])

# ---- Q 場所の名前と行き先(fixtures/place1224.json)。場所の名前・場面を変えたら、行き先と合うかを見てから表も直す ----
FX = json.load(open(os.path.join(HERE, 'fixtures', 'place1224.json'), encoding='utf-8'))
# 名前と中身がずれていると分かっている場所。名前を直すか、場所を分けるかはキングの判断待ち(docs/pm/deliverables/mapkey1224-report-v1.md)。決まったら、ここから外して表を直す
PEND = {'dohapt1': {'案内', '電車'}, 'rvnapt1': {'ロビー'}, 'fraapt1': {'ロビー'}, 'sydapt1': {'免税店'}, 'bkkapt1': {'荷物'}}
for c, o in P.items():
    now = dict((i, [nm, ico, v[0] if v else '']) for i, nm, ico, v in o['places'])
    ok(now == FX['names'][c], 'Q1 %s: 地図の場所(%d)の名前・アイコン・最初の場面は、点検した表と同じ' % (c, len(now)), [(i, now.get(i), FX['names'][c].get(i)) for i in sorted(set(now) | set(FX['names'][c])) if now.get(i) != FX['names'][c].get(i)][:4])
    for i, nm, ico, v in o['places']:
        if 'apt' not in i: continue
        a = FX['apt'].get(i) or {'scenes': [], 'promise': []}
        ok([nm, ico, v] == [a.get('name'), a.get('ico'), [x[0] for x in a['scenes']]], 'Q2 %s「%s」: 押したら始まる場面(%d)は、点検した表と同じ' % (i, nm, len(v)), v)
        off = set(k for _, k in a['scenes'] if k not in a['promise'])
        ok(off == PEND.get(i, set()), 'Q3 %s「%s」: %s' % (i, nm, '名前どおりの場面だけ' if i not in PEND else '名前にない行き先は、判断待ちの分だけ(%s)' % '・'.join(sorted(PEND[i]))), off)
ok(set(FX['apt']) == set(i for o in P.values() for i, *_ in o['places'] if 'apt' in i), 'Q4 空港の寄り道は14か所(ナイロビにはない)', len(FX['apt']))

# ---- 見た目の CSS(グレー・半透明は fin だけ) ----
css = open(os.path.join(ROOT, 'tour-src', 'onemap.css'), encoding='utf-8').read()
rules = [(a.strip(), b) for a, b in re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'/\*.*?\*/', '', css, flags=re.S))]
dull = [a for a, b in rules if 'om-spot' in a and ('grayscale' in b or re.search(r'opacity:\s*(0|\.\d)', b))]
ok(dull and all('fin1222' in a for a in dull), 'K3 グレー・半透明にするのは「終わって入れない場所」だけ(鍵・ふつうの場所には付けない)', dull)
ok(any('fin1222' in a and 'om-lock' in a and 'display:none' in b for a, b in rules), 'K4 「終わって入れない場所」に鍵マークを出さない')

# ---- L 一覧(pocketmap.js の route を取り出して動かす) ----
JS = r'''const vm=require('vm'),fs=require('fs');const R=process.argv[1];let s=fs.readFileSync(R+'/tour-src/pocketmap.js','utf8').replace(' function px(lon)',' window.__route=route;\n function px(lon)');
const w={document:{addEventListener(){},getElementById:()=>null},localStorage:{getItem:()=>null},location:{search:''},console,Math,JSON,Date,RegExp,Array,Object};w.window=w;vm.createContext(w);vm.runInContext(fs.readFileSync(R+'/tour-src/trip.js','utf8'),w);
const o={};for(const t of ['ow','star']){w.TRIP.state().tk=t;vm.runInContext(s,w);o[t]=w.__route().s.map(p=>[p.code,p.tr?1:0,p.ps?1:0])}console.log(JSON.stringify(o))'''
r = subprocess.run(['node', '-e', JS, ROOT], capture_output=True, text=True, timeout=60); RT = json.loads(r.stdout) if r.returncode == 0 else {}
ow = RT.get('ow') or []; ok([x for x in ow if x[0] == 'DOH'] == [['DOH', 1, 1], ['DOH', 0, 0]] and [x[0] for x in ow][:4] == ['HND', 'DOH', 'NBO', 'DOH'], 'L1 oneworld のドーハは、1回目=乗り継ぎ・2回目=滞在', (ow, r.stderr[-300:]))
ok(all(p == 0 for _, _, p in RT.get('star') or [[0, 0, 1]]), 'L2 スター券の並びは変わらない', RT.get('star'))

# ---- C 画面に足した文字(ルルの一言は英語だけ) ----
om = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read(); fl = re.search(r'var FINL=\{(.*?)\},finN', om).group(1)
ok(not re.search('[぀-ヿ一-鿿]', fl) and not any(w in fl for w in ('review', 'test', 'Test')), 'C1 押したときのルルの一言は英語だけ', fl)
print('\n%d 項目中 %d 失敗' % (n[0], len(fails)))
sys.exit(1 if fails else 0)
