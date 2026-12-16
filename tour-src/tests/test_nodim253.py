# -*- coding: utf-8 -*-
"""タスク253(恒常テスト・ブラウザ不要): 話者が変わっても、画面(背景・部屋)の明るさは変わらない。
  キングの指摘(2026-12-16 実機): ナイロビのホテルの部屋の無言会話で、ルルの番に部屋全体が暗くなり、キングの番に明るくなる。
  ロヴァニエミのオーロラ後のベッド会話(暗転なし・「可愛く寝てた、これいいな」)が正解の形。ナイロビも話者が変わっても明るさを変えない。
  生成ページを node で動かして確かめる(tests/dim245_harness.js。ルル・キング・相手の名前札とキングのカンペの番に切りかえ、絵の板・ドットの画面を描く):
   N1 14ページの台本の場面すべて(約1,200場面): どの名前札・どの番でも、暗さ(TALK240.a)が 0、暗くする板を描いた回数も 0
   N2 ナイロビのホテル5場面(部屋・プール・閉まっているバー・バー・歌のあと)とエンディング(キングとルルだけ): 同じく 0
   N3 計測が効いている: スイッチ TK240.dimOn を一時的に入れたナイロビの部屋では、ルルの番に暗くなり、板を描く回数が数えられる
  ソースの確認:
   S1 talk240.js の TK240.dimOn が 0 / focusAlpha240 が dimOn を見て 0 を返す / 14ページ+エンディングの生成ページに入っている
   S2 暗くする板 dimPaint240 を呼ぶのは talk240.js と art240.js だけ(話者の切りかえで明るさを変える別の道がない)
   S3 ロヴァニエミのホテルの夜(rvnnight.js。正解の形)は、話者の暗さの仕組み(TALK240・dimPaint240・focusAlpha240)を使っていない
   S4 話す人の色分け(TK240.col)・暗さの値(TK240.dim)はそのまま(スイッチだけで止めている。戻すときは dimOn を 1 にする)
  実機(光り方)はブラウザがないので見ていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_nodim253.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
def rd(p): return open(p, encoding='utf-8').read()
PAGES = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
def page(pg): return os.path.join(ROOT, 'tour', '' if pg == 'nbo' else pg, 'index.html')

r = subprocess.run(['node', os.path.join(HERE, 'dim245_harness.js'), ROOT], capture_output=True, text=True, timeout=1500)
ok(r.returncode == 0, 'R0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])
for pg in PAGES:
    ok(not D['boot'][pg], 'R0 %s 起動でエラーがない' % pg, D['boot'][pg])

# N1 全場面
tot = 0
for pg in PAGES:
    R = D['scenes'][pg]
    run = {v: x for v, x in R.items() if 'err' not in x}
    dark = [(v, x['max'], x['per']) for v, x in run.items() if x['max'] > 0]
    paint = [(v, x['paints']) for v, x in run.items() if x['paints'] > 0]
    tot += len(run)
    ok(len(run) >= 60, 'N1 %s 台本の場面を動かせた(%d場面)' % (pg, len(run)))
    ok(not dark, 'N1 %s どの場面も、ルル・キング・相手・カンペの番で暗さが 0(%d場面)' % (pg, len(run)), dark[:4])
    ok(not paint, 'N1 %s どの場面も、暗くする板を描かない(%d場面)' % (pg, len(run)), paint[:4])
    errs = [v for v, x in R.items() if 'err' in x and v != 'camp_demo1']
    ok(not errs, 'N1 %s 動かせない場面がない(強化合宿のデモ camp_demo1 は node の板の都合で除く)' % pg, errs[:5])
ok(tot >= 1100, 'N1 14ページで %d 場面をたしかめた' % tot)

# N2 ホテルとエンディング
for nm in ['room', 'pool', 'barq', 'bar', 'song']:
    x = D['hotel'].get(nm) or {}
    ok(not x.get('err') and x.get('max') == 0 and x.get('paints') == 0 and len(x.get('per') or {}) >= 2,
       'N2 ナイロビのホテル %s: 話者が変わっても暗くならない・板を描かない' % nm, x)
    ok(not (x.get('errs') or []), 'N2 ナイロビのホテル %s エラーがない' % nm, x.get('errs'))
E = D['ending'] or {}
ok(E.get('max') == 0 and E.get('paints') == 0 and not E.get('errs'), 'N2 エンディング(キングとルルだけ): 話者が変わっても暗くならない', E)

# N3 計測が効いている
S3 = D.get('self253') or {}
ok(not S3.get('err') and S3.get('max', 0) > 0.3 and S3.get('paints', 0) > 0, 'N3 スイッチを入れるとルルの番に暗くなり、板を描く回数が数えられる(計測が効いている)', S3)

# ソース
t = rd(os.path.join(SRC, 'talk240.js'))
ok(re.search(r"kingPh:\[[^\]]*\],dimOn:0\}", t) is not None, 'S1 TK240.dimOn が 0')
ok('function focusAlpha240(b){' in t and 'if(!TK240.dimOn){TALK240.a=0;return 0}' in t, 'S1 focusAlpha240 が dimOn を見て 0 を返す')
for pg in PAGES:
    ok('if(!TK240.dimOn){TALK240.a=0;return 0}' in rd(page(pg)), 'S1 %s 生成ページに入っている' % pg)
ok('if(!TK240.dimOn){TALK240.a=0;return 0}' in rd(os.path.join(ROOT, 'tour', 'ending', 'index.html')), 'S1 ending 生成ページに入っている')
users = sorted(f for f in os.listdir(SRC) if f.endswith(('.js', '.py')) and 'dimPaint240(' in rd(os.path.join(SRC, f)))
ok(users == ['art240.js', 'talk240.js'], 'S2 dimPaint240 を呼ぶのは talk240.js と art240.js だけ', users)
rv = rd(os.path.join(SRC, 'rvnnight.js'))
ok(not re.search(r'TALK240|dimPaint240|focusAlpha240|focusW240', rv), 'S3 ロヴァニエミのホテルの夜(rvnnight.js)は話者の暗さの仕組みを使っていない')
ok("var TK240={dim:.45," in t and "col:{lulu:'#ffe600',king:'#7cc8ff',npc:'#ffa463'}" in t, 'S4 暗さの値・色分けは変えていない(スイッチだけで止めている)')

print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
