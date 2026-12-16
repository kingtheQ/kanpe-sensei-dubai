# -*- coding: utf-8 -*-
"""タスク245(恒常テスト・ブラウザ不要): 「会話で話していない人を暗くする」表示は、キングとルルだけの会話の場面だけ。
  キングの指摘(2026-12-15): 会話で話していない人を暗くする表示は、キングとルルの文字だけの会話のときだけにする。
  スタッフなど他の人が話す場面では、背景や他の人を暗転させない。全場面を確認して直す。
  生成ページを node で動かして確かめる(tests/dim245_harness.js):
   A 14ページの台本の場面すべて(DLG): キングとルル以外の人が1行でも話す場面では、名前札が Lulu / King / 相手のどれでも、
     キングのカンペの番(cue)でも、絵の板・ドットの画面を描いても暗さが 0 のまま(相手の数はテストが台本の名前札から自分で数える)
   B ナイロビのホテル: バーテンダーのいるバー・歌手のいるラウンジの歌は、ルル・キングの行(相手より先)でも暗くならない。
     キングとルルだけの部屋・静かなプール・静かなバーも、タスク253(2026-12-16)で暗くしない(話者が変わっても明るさは変えない。test_nodim253.py)
   C エンディング(アルバム。キングとルルだけ)も、タスク253で暗くしない
  ソースの確認:
   S1 talk240.js に others245 があり、focusW240 と focusAlpha240 がそれを見る / 生成ページ15枚に入っている
   S2 240の色分け(TK240.col)・暗さの値(TK240.dim)は変えていない
  実機(光り方)はブラウザがないので見ていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task245.py(先に python3 tour-src/build.py)"""
import json, os, subprocess, sys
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

# A 全場面
tot = 0
for pg in PAGES:
    R = D['scenes'][pg]
    n = sum(1 for x in R.values() if 'err' not in x)
    staff = [v for v, x in R.items() if 'err' not in x and x['others']]
    lit = [(v, x['max'], x['others'], x['per']) for v, x in R.items() if 'err' not in x and x['others'] and x['max'] > 0]
    tot += len(staff)
    ok(n >= 15, 'A %s 台本の場面を動かせた(%d場面)' % (pg, n), [v for v, x in R.items() if 'err' in x][:5])
    ok(len(staff) >= 10, 'A %s キングとルル以外の人が話す場面を見つけた(%d場面)' % (pg, len(staff)))
    ok(not lit, 'A %s ほかの人が話す場面では、ルル・キング・相手・カンペの番のどれでも暗くならない(%d場面)' % (pg, len(staff)), lit[:4])
    errs = [v for v, x in R.items() if 'err' in x and v != 'camp_demo1']
    ok(not errs, 'A %s 動かせない場面がない(強化合宿のデモ camp_demo1 は node の板の都合で除く)' % pg, errs[:5])
ok(tot >= 900, 'A 14ページで、ほかの人が話す場面を合わせて %d 場面たしかめた' % tot)

# B ホテル
H = D['hotel']
# タスク253(2026-12-16 キング): 話者が変わっても明るさは変えない。部屋・プール・閉まっているバー・エンディングは、暗くする対象(キングとルルだけ)でも暗くしない(dimOn=0)。
for nm in ['room', 'pool', 'barq']:
    x = H.get(nm) or {}
    ok(not x.get('err') and x.get('max') == 0 and len(x.get('per') or {}) == 2, 'B ナイロビのホテル %s(キングとルルだけ): タスク253で、ルルの番でも暗くしない' % nm, x)
for nm in ['bar', 'song']:
    x = H.get(nm) or {}
    ok(not x.get('err') and x.get('max') == 0 and len(x.get('per') or {}) == 3, 'B ナイロビのホテル %s(相手がいる): ルル・キングの行でも相手の行でも暗くならない' % nm, x)
for nm, x in H.items():
    ok(not (x.get('errs') or []), 'B %s エラーがない' % nm, x.get('errs'))

# C エンディング
E = D['ending'] or {}
ok(E.get('max') == 0 and not E.get('errs'), 'C エンディング(キングとルルだけ): タスク253で、ルルの番でも暗くしない', E)

# ソース
t = rd(os.path.join(SRC, 'talk240.js'))
ok('function others245(' in t and 'function scan245(' in t, 'S1 talk240.js に others245・scan245 がある')
ok('function focusW240(){if(others245())return null;' in t, 'S1 focusW240 は、ほかの人が話す場面では誰も明るくしない(暗くしない)')
ok('if(!b&&others245()){TALK240.a=0;return 0}' in t, 'S1 focusAlpha240 は、ほかの人が話す場面では前の場面の暗さも残さない')
for pg in PAGES:
    s = rd(page(pg))
    ok('function others245(' in s and 'function focusW240(){if(others245())return null;' in s, 'S1 %s 生成ページに入っている' % pg)
ok('function others245(' in rd(os.path.join(ROOT, 'tour', 'ending', 'index.html')), 'S1 ending 生成ページに入っている')
ok("var TK240={dim:.45," in t and "col:{lulu:'#ffe600',king:'#7cc8ff',npc:'#ffa463'}" in t, 'S2 240の暗さの値・色分け(ルル黄・キング青・相手橙)は変えていない')

print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
