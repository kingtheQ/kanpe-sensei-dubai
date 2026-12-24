# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・ブラウザ不要): 地図の鍵と日の進み。いまいる都市で詰まない・着く前の都市は寄り道も鍵・見た目は3つ。
  キング実機 2026-12-23(oneworld・本番モード)「ドーハの地図で、英語スクールと空港のカフェだけ開いて、ほかの15か所が全部鍵」「到着は済んだのに街が鍵で、次へ進む入口がない」。
  2026-12-24(同じ日): oneworld もスター券と同じ滞在の決まりになった(キング決定。日程・通し・休養日の廃止は test_owstay1224.py)。ここは、前からの記録で詰まらないことと、地図の見え方を見る
  X 詰まり探し(oneworld の前からの記録。trip.js を動かす): 旧30日の表の日 × 朝・昼・夜・待ち × 遊んだ所 × 前の都市の記録あり/なし を全部、出発の最後まで遊び切れる。開いた場所は鍵に戻らない
  F どの日・どの段階でナイロビから飛んでも、着いたドーハで詰まらない / M 券だけの古い記録を移した直後も詰まない / I 9日開かなくても進むのは1日だけ・開いていた場所は閉じない
  P 14都市・両券(生成ページを動かす): 着く前は寄り道も含めて全部鍵 / 着いた直後は到着の最初だけ開く・到着を終えると街と寄り道が開く・出発の日は街に戻れない(両券とも同じ)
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
    ok(not r['rel'], 'X2 oneworld %s: 開いた場所が、また鍵に戻らない' % c, r['rel'][:6])
ok(not T['flight']['bad'], 'F1 ナイロビのどの日・どの段階(%d 通り)から飛んでも、ドーハで詰まらない・DAY は下がらない' % T['flight']['n'], T['flight']['bad'])
ok(not T['migrate']['bad'], 'M1 券だけの古い記録(%d 通り・両券)を移した直後も詰まない' % T['migrate']['n'], T['migrate']['bad'])
ok(not T['idle']['bad'], 'I1 9日開かなくても、進むのは1日だけで、開いていた場所は閉じない(oneworld)', T['idle']['bad'])

# ---- P K ----
ARRP = dict(re.findall(r"(\w+):(\d)", re.search(r'var PROC1223=\{(.*?)\};', open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read(), re.S).group(1)))
def ids(r, k): return [s['id'] for s in r['spots'] if s['k'] == k]
for c, o in P.items():
    S, W, M = o['star'], o['ow'], o['misc']; allr = [(tk + ':' + st, r) for tk in ('star', 'ow') for st, r in o[tk].items()]
    ok(not any(r['errs'] for _, r in allr) and all(len(r['spots']) >= 10 for _, r in allr), 'P0 %s: ページが動き、地図の場所を読めた' % c, [(k, r['errs'][:1], len(r['spots'])) for k, r in allr][:3])
    for k in ('before', 'transit'):
        for tk, D in (('スター券', S), ('oneworld', W)):
            if k in D: ok(all(s['k'] == 'lock' and not s['glow'] for s in D[k]['spots']), 'P1 %s %s(%s): 着く前は、寄り道も含めて %d か所が全部鍵' % (c, tk, k, len(D[k]['spots'])), [(s['id'], s['k']) for s in D[k]['spots'] if s['k'] != 'lock'])
    late = {'rvn_night', 'nbo_air', 'doh_hotel_am'}   # 215: その日の必須のあと・次の朝から
    for tk, D in (('スター券', S), ('oneworld', W)):
        if 'arrive' not in D: continue
        nm = '%s %s' % (c, tk); arr = [s for s in D['arrive']['spots'] if s['k'] == 'open']; A = [s['g'] for s in arr]
        ok(len(arr) >= 1 and all(g.endswith('_arr') for g in A) and all(s['k'] == 'lock' for s in D['arrive']['spots'] if not s['g'].endswith('_arr')), 'P2 %s: 着いた直後は到着の場所だけ開き、街・出発・寄り道は鍵' % nm, [(s['id'], s['k']) for s in D['arrive']['spots']])
        town = [s for s in D['arrived']['spots'] if s['x'] or (s['g'] and not re.search('_(arr|dep)$', s['g']) and s['g'] not in late)]
        ok(town and all(s['k'] == 'open' for s in town) and all(s['k'] == 'lock' for s in D['arrived']['spots'] if s['g'].endswith('_dep')), 'P3 %s: 到着を終えると、街と寄り道(%d か所)が開き、出発は鍵のまま' % (nm, len(town)), [(s['id'], s['k']) for s in town if s['k'] != 'open'])
        dd = D['depday']['spots']; ok(all((s['k'] in ('open', 'lock')) == s['g'].endswith('_dep') for s in dd) and any(s['k'] == 'open' for s in dd), 'P4 %s・出発の日: 戻れない街はグレー、出発は開くか鍵' % nm, [(s['id'], s['k']) for s in dd])
        if 'left' in D: ok(all(s['k'] == 'fin' for s in D['left']['spots']), 'P5 %s: もう出た都市は、鍵ではなくグレー' % nm, [(s['id'], s['k']) for s in D['left']['spots'] if s['k'] != 'fin'])
        if tk == 'oneworld':
            for st in ('arrive', 'mid', 'arrived', 'depday'):
                a, b = ([(s['id'], s['k'], s['glow'], s['done']) for s in X[st]['spots']] for X in (S, W)); ok(a == b, 'P6 %s: 地図の見え方(%s)は、スター券とまったく同じ' % (nm, st), [x for x in zip(a, b) if x[0] != x[1]][:4])
    if 'early0' in W:
        g = lambda st, suf: [s['k'] for s in W[st]['spots'] if s['g'] and (s['g'].endswith('_' + suf) if suf != 'town' else (not re.search('_(arr|dep)$', s['g']) and s['g'] not in late))]
        ok('open' in g('early0', 'arr') and set(g('early0', 'town')) == {'lock'}, 'P7 %s oneworld・前からの記録: 表の日が前の都市のままでも、到着の手続きは開く' % c, W['early0']['spots'][:4])
        ok(set(g('earlyArr', 'town')) == {'open'} and set(g('earlyArr', 'dep')) == {'lock'}, 'P8 %s oneworld・前からの記録: 到着を終えていれば街が開き、出発は鍵' % c, [(s['id'], s['k']) for s in W['earlyArr']['spots']])
        ok('open' in g('earlyTown', 'dep'), 'P9 %s oneworld・前からの記録: 必須を全部終えていれば出発が開く' % c)
        ok(set(g('rest', 'town')) == {'open'} and 'open' in g('rest', 'dep') and all(s['k'] == 'open' for s in W['rest']['spots'] if s['x']), 'P10 %s oneworld・休養日の途中だった記録: 街も寄り道も出発も開く(全部閉じる日はもう無い)' % c, [(s['id'], s['k']) for s in W['rest']['spots']])
        ok(set(g('late', 'town')) == {'open'} and 'open' in g('late', 'dep'), 'P11 %s oneworld・日が過ぎていた記録: 街を閉じ直さない' % c, [(s['id'], s['k']) for s in W['late']['spots']])
        kinds = set(s['k'] for s in W['mid']['spots'] + W['arrived']['spots']); ok(kinds >= {'lock', 'open'}, 'K0 %s oneworld: 鍵とふつうが見分けられる' % c, kinds)
    bad = []
    for k, r in allr:
        for s in r['spots']:
            proc = s['id'] in ARRP and ARRP[s['id']] == '1' and s['done']
            if proc and s['k'] != 'fin': bad.append((k, s['id'], '済んだ手続きがグレーでない'))
            if s['k'] == 'fin' and not (proc or (s['id'] in ARRP and s['done']) or k in ('star:depday', 'star:left', 'ow:depday', 'ow:left')): bad.append((k, s['id'], '終わっていないのにグレー'))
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
