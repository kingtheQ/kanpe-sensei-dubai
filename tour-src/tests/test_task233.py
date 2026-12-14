# -*- coding: utf-8 -*-
"""タスク233(夜の総点検・BRIEF-216): スター券の通し監査(ブラウザ不要の恒常テスト)。
flow233_harness.js が、羽田の出発から14都市を回って羽田に帰り、エンディングの入口まで、1本の記録で通す。
都市ごとに見ること(どの都市でも詰まらない):
 (1) 着いた直後: 到着の手続きだけ開いている。町・英語スクールなど・出発は閉じている。まだ出発できない
 (2) 到着の手続きが終わる: 町と英語スクールなどが開く。出発はまだ閉じている
 (3) その都市の必須(REQ210)が全部終わる: 出発ゲートが開く。ただし24時間たつまでは出発できず、断りの台詞が出る
 (4) 到着から23時間59分(途中で真夜中を1回またぐ): まだ出発できない
 (5) 到着から24時間: 出発できる → 出発の場面を遊ぶ → 次の都市へ飛べる
 (6) バンコク→羽田: 全区間の着陸、28日目の朝に帰りの羽田が開く → 遊ぶとエンディングの入口(「Home. ...」)
最大2日のルール(都市ごと): 必須を何もしなくても、2回目の真夜中で出発の日になり、町は閉じ、出発が開き、出発できる(3回目の日は来ない)。
使い方: python3 tour-src/tests/test_task233.py [--table]  (--table で都市ごとの必須スポットの一覧を Markdown で出す)"""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CITIES = 'NBO DOH RVN ATH FCO ZRH FRA LON LIS JFK HNL SYD SIN BKK'.split()
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
p = subprocess.run(['node', os.path.join(HERE, 'flow233_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
try:
    d = json.loads(p.stdout)
except Exception:
    print(p.stdout[-2000:], p.stderr[-2000:]); sys.exit(1)
chk('道具が最後まで動いた', not d.get('fatal'), d.get('fatal', ''))
chk('全ページで JS エラーなし', not d['errs'], d['errs'][:5])
chk('15ページ全部で旅の骨組みにつながった', len(d['hooked']) == 15 and all(v == 1 for v in d['hooked'].values()), d['hooked'])
S = {}
for s in d['steps']:
    S[(s['city'], s['name'])] = s
st = S.get(('HND', 'start'), {})
chk('羽田: スター券・16区間で始まる', st.get('tk') == 'star' and st.get('legs') == 16, st)
chk('羽田: 出発の場面の前はナイロビへ飛べない', st.get('canFlyNBO') is False)
chk('羽田: 出発の場面のあとナイロビへ飛べる', S.get(('HND', 'dep_done'), {}).get('canFlyNBO') is True)
chk('羽田→ナイロビに着いた', S.get(('HND', 'fly'), {}).get('here') == 'NBO')
for i, c in enumerate(CITIES):
    nxt = CITIES[i + 1] if i + 1 < len(CITIES) else 'HND'
    a = S.get((c, 'landed'), {})
    chk(c + ' (1) 着いた直後: 到着だけ開く', a.get('here') == c and a.get('stayOn') and a.get('arrOpen') and a.get('townLocked') and a.get('xtraLocked') and a.get('depLocked') and a.get('canDepart') is False, a)
    b = S.get((c, 'arr_done'), {})
    chk(c + ' (2) 到着のあと: 町が開き出発は閉じたまま', b.get('townOpen') and b.get('xtraOpen') and b.get('depLocked') and b.get('canDepart') is False, b)
    r = S.get((c, 'req_done'), {})
    chk(c + ' (3) 必須のあと: ゲートは開くが24時間までは出発できない(断りの台詞あり)', r.get('reqDone') and r.get('gateOpen') and r.get('canDepart') is False and r.get('depWait') and r.get('gateLine'), r)
    h = S.get((c, 'h23m59'), {})
    chk(c + ' (4) 23時間59分: まだ出発できない', h.get('canDepart') is False and h.get('rolled', 0) >= 1, h)
    g = S.get((c, 'h24'), {})
    chk(c + ' (5) 24時間: 出発できる', g.get('canDepart') is True, g)
    f = S.get((c, 'fly'), {})
    chk(c + ' (5) 出発の場面のあと ' + nxt + ' へ飛べた', f.get('ok') and f.get('here') == nxt and f.get('depScenes', 0) >= 3, f)
hm = S.get(('HND', 'home'), {})
chk('羽田に帰った: 全区間の着陸・14都市', hm.get('legsAll') and hm.get('here') == 'HND', hm)
rd = S.get(('HND', 'ret_day'), {})
chk('28日目の朝: 帰りの羽田が開く', rd.get('morning') and rd.get('retToday') and rd.get('retOpen'), rd)
eg = S.get(('HND', 'ending_gate'), {})
chk('帰りの羽田のあと: エンディングの入口', eg.get('ph') == 'wait' and str(eg.get('home', '')).startswith('Home.'), eg)
M = {m['city']: m for m in d['max2']}
for c in CITIES:
    m = M.get(c, {})
    chk(c + ' 最大2日: 1回目の真夜中ではまだ出発できない', m.get('reached') and m.get('n1') == 1 and m.get('can1') is False, m)
    chk(c + ' 最大2日: 2回目の真夜中で出発の日(必須が残っていても出発できる・町は閉じる)', m.get('f2') and m.get('can2') and m.get('townLocked') and m.get('depOpen') and m.get('reqDone') is False, m)
    chk(c + ' 最大2日: 3日目は来ない・次へ飛べる', m.get('due3') is False and m.get('canFly'), m)
cs = {c['code']: c for c in d['cities']}
chk('14都市の必須スポットの一覧がとれた', all(c in cs and cs[c]['req'] for c in CITIES), [c for c in CITIES if c not in cs])
if '--table' in sys.argv:
    print('\n| 都市 | 到着の手続き | 町の必須 | 出発 | 任意(英語スクールなど) |\n|---|---|---|---|---|')
    for c in CITIES:
        x = cs[c]
        arr = [g for g in x['req'] if g['g'] == x['arr']]
        town = [g for g in x['req'] if g['g'] != x['arr']]
        fm = lambda gs: '・'.join(n for g in gs for _, n in g['places'])
        print('| %s | %s | %s | %s | %s |' % (c, fm(arr), fm(town), '・'.join(n for _, n in x['dep']['places']), '・'.join(n for _, n in x['xtra']) or '—'))
print('失敗', len(bad), bad)
sys.exit(1 if bad else 0)
