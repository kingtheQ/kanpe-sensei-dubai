# -*- coding: utf-8 -*-
"""タスク235(恒常テスト・ブラウザ不要): フランクフルト到着の光り方の確かめ方・カールの紙の見出しと CHECK の札。
  キング実機指摘 2026-12-14(旧番号のパック 220):
   1 フランクフルト到着直後に街が全部光っていた(チェックモードの画面)。
     → 217 で光り方は旅の順番になった。235 は、通常プレイ(旅の中)が正しいことを鉄道3都市＋空港1都市＋全都市で確かめ、
       チェック画面にだけ「通常の開き方で見る」切替(到着の手続き中は町が閉じて光らない→終えると開く)と「到着直後にもどす」を足した。
   2 カールの紙が何か分かりにくい・左の CHECK が文字(Gate)を隠す。
     → 9種類すべてに絵＋英語の見出し(217 で無かった 手紙・メモ・買い物リストにも)。紙が出ている間は CHECK の札を紙の下の右はしへ。
  N 通常プレイと切替(生成ページを node で動かす。tests/glow235_harness.js):
    N1 旅の中: 着いた直後は最初の手続きだけ光り、街(必須・寄り道・スクール)と出発は鍵。到着を終えると街が開いて光る
    N2 チェックモード既定: 鍵なし(全部開く。056・214 のまま)
    N3 切替オン: 光り方と鍵(地図の見た目・押したときの鍵)が旅の中と同じ(着いた直後・1つ済み・到着済み・街の必須済み)
    N4 切替を入れる・切るがボタンで効く。到着直後にもどすで、この都市の済みが消えて最初の手続きだけ光る
    N5 通常プレイでは切替の名前が置かれていても何も変わらない。setNormal・arrive は何もしない
  C カールの紙: 9種類すべてに見出し・CHECK の札を紙の下へ移す仕組み
  U 切替・札の移動はチェックモードの中だけ(通常の画面には出ない)
  D 画面に「復習」「テスト」「測定」を出さない
  実行: python3 -I -B tour-src/tests/test_task235.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
CODES = ['ZRH', 'FRA', 'LON', 'ATH', 'NBO', 'DOH', 'RVN', 'FCO', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']   # 鉄道で着く3都市と空港の対照(アテネ)を先に
RAIL = {'ZRH', 'FRA', 'LON'}
PAGE = {'NBO': 'tour', 'DOH': 'doha', 'RVN': 'rovaniemi', 'ATH': 'athens', 'FCO': 'rome', 'ZRH': 'zurich', 'FRA': 'frankfurt', 'LON': 'london',
        'LIS': 'lisbon', 'JFK': 'newyork', 'HNL': 'honolulu', 'SYD': 'sydney', 'SIN': 'singapore', 'BKK': 'bangkok'}
def html(c): return open(os.path.join(ROOT, 'tour', 'index.html' if PAGE[c] == 'tour' else PAGE[c] + '/index.html'), encoding='utf-8').read()

# ---- N 通常プレイと切替 ----
for c in CODES:
    r = subprocess.run(['node', os.path.join(HERE, 'glow235_harness.js'), ROOT, c], capture_output=True, text=True, timeout=900)
    if r.returncode:
        ok(False, 'N0 %s: ページを動かせた' % c, r.stderr[-600:]); continue
    d = json.loads(r.stdout.strip().splitlines()[-1]); K = d['cases']
    errs = [(k, v['errs']) for k, v in K.items() if v['errs']]
    ok(not errs, 'N0 %s: ページの script がエラーなしで動く' % c, errs)
    sp = d['spots']; PG = d['PG']; X = d['X']
    arr = [s['id'] for s in sp if PG[s['id']] == d['A']]
    dep = [s['id'] for s in sp if PG[s['id']] == d['DEP']]
    town = [s['id'] for s in sp if (PG[s['id']] in d['REQ'] and PG[s['id']] != d['A']) or X.get(s['id']) == c]
    tag = '%s%s' % (c, '(鉄道)' if c in RAIL else '')
    t0 = K['trip_start']
    ok(len(t0['glow']) == 1 and t0['glow'][0] in arr, 'N1a %s 旅の中: 着いた直後は到着の手続き1つだけ光る' % tag, t0['glow'])
    ok(set(town) <= set(t0['lock']) and set(dep) <= set(t0['lock']), 'N1b %s 旅の中: 着いた直後は街と出発が閉じている(押しても入れない)' % tag, t0['lock'])
    ta = K['trip_arrdone']
    ok(set(ta['glow']) <= set(town) and ta['glow'] and not (set(town) & set(ta['lock'])), 'N1c %s 旅の中: 到着を終えると街が開いて光る' % tag, (ta['glow'], ta['lock']))
    for s in ['start', 'mid', 'arrdone', 'req']:
        ok(K['chk_' + s]['lock'] == [] and K['chk_' + s]['tapLock'] == [], 'N2 %s %s: チェックモード既定は全部開く' % (c, s), K['chk_' + s]['lock'])
        n, t = K['chkn_' + s], K['trip_' + s]
        # 済み(赤いスタンプ)の場所の鍵は比べない: 旅では起きない記録(バンコクで窓口を列より先に済ませた mid)だけで差が出るため。済んでいない場所の鍵は同じ
        dn = set(n['done']) | set(t['done'])
        ok(n['normal'] and n['glow'] == t['glow'] and set(n['lock']) - dn == set(t['lock']) - dn and set(n['tapLock']) == set(n['lock']),
           'N3 %s %s: 切替オンは旅の中と同じ光り方・同じ鍵' % (tag, s), (n['glow'], t['glow'], sorted((set(n['lock']) ^ set(t['lock'])) - dn)))
    tg = d['toggle']
    ok(tg['on'] is True and tg['afterOn']['normal'] and tg['afterOn']['lock'] == K['trip_arrdone']['lock'] and tg['off'] is False and tg['afterOff']['lock'] == [],
       'N4a %s: 切替をボタンで入れる・切る' % c, tg)
    av = d['arrive']
    ok(av['ok'] is True and av['left'] == [] and av['after']['glow'] == t0['glow'] and set(av['after']['lock']) == set(t0['lock']),
       'N4b %s: 到着直後にもどすと、最初の手続きだけ光り街は閉じる' % c, (av['after']['glow'], av['left']))
    ok(K['tripkey_start']['glow'] == t0['glow'] and K['tripkey_start']['lock'] == t0['lock'] and not K['tripkey_start']['normal'],
       'N5a %s: 通常プレイは切替の名前があっても変わらない' % c)
    ta2 = d['tripApi']
    ok(ta2['arrive'] is False and ta2['set'] is False and ta2['normal'] is False and ta2['seenLeft'] > 0, 'N5b %s: 通常プレイでは切替・もどすは何もしない(セーブは消えない)' % c, ta2)

# ---- C カールの紙 ----
CJ = open(os.path.join(ROOT, 'tour-src', 'carl.js'), encoding='utf-8').read()
CC = open(os.path.join(ROOT, 'tour-src', 'carl.css'), encoding='utf-8').read()
m = re.search(r"var CARL_LOOK=(\{.*?\});", CJ)
look = json.loads(re.sub(r"(\w+):\[", r'"\1":[', m.group(1)).replace("'", '"')) if m else {}
items = sorted(set(re.findall(r"\{item:'(\w+)'", CJ)))
# タスク246 で手紙は都市ごとの17通になった。紙の種類はみんな CARL_LOOK に印がある・手紙ごとの見出し(look)も絵＋英語
own = re.findall(r"look:\['([^']+)','([^']+)'\]", CJ)
ok(items and set(items) <= set(look) and own and all(a and re.fullmatch(r'[A-Z][A-Z ?]+', b) for a, b in own), 'C1 紙の種類は全部に印がある・手紙ごとの見出しも絵＋英語(タスク246)', (items, own))
for k in items:
    v = look.get(k, ['', ''])
    ok(v[0] and v[1] and re.fullmatch(r'[A-Z][A-Z ]+', v[1]), 'C2 %s: 絵＋英語の見出しがある(%s %s)' % (k, v[0], v[1]), v)
ok('lt-memo .ltag{left:50%;margin-left:-16px;top:-16px;width:32px' not in CC and 'lt-memo .ltag{left:50%;transform:translateX(-50%)' in CC, 'C3 メモの札は見出しが入る幅(押しピンだけの32pxではない)')
ok(re.search(r"\.ltag \.lnm\{[^}]*font-size:15px", CC), 'C4 見出しの字は15px')
ok("tx.style.fontSize=(n<=75?34:n<=105?30:n<=135?27:25)+'px'" in CJ and 'fs>18' in CJ and 'font-weight:800' in CC, 'C5 本文は217の大きい太字のまま(34/30/27/25px・最小18px・太さ800)')
CK = open(os.path.join(ROOT, 'tour-src', 'check.js'), encoding='utf-8').read()
ok("classList.contains('mtLetter')" in CK and "#mtCard.letter .lp" in CK and 'r.bottom+8' in CK and '#chkBtn.c235{left:auto;right:0' in CK,
   'C6 紙が出ている間は、CHECK の札を紙の下・右はしへ移す(紙の文字に重ならない)')
ok("ms[i].target!==btn" in CK and "btn.style.top!==t+'px'" in CK, 'C7 札の移動は自分の書きかえで回り続けない')

# ---- U チェックモードの中だけ ----
ok(CK.lstrip().startswith('/*') and 'if(!window.__CHK)return;' in CK[:1200], 'U1 check.js は ?check=1 のときだけ走る(切替は通常の画面に出ない)')
OM = open(os.path.join(ROOT, 'tour-src', 'onemap.js'), encoding='utf-8').read()
ok("function chkNormal(){if(!chk())return false;" in OM and "function setNormal(yes){if(!chk())return false;" in OM and "function arrive(){if(!chk())return false;" in OM,
   'U2 地図の切替・もどすはチェックモードの外では何もしない')
for c in CODES:
    h = html(c)
    ok(h.count('function open235sec(') == 1 and h.count('function norm235(') == 1, 'U3 %s: 生成ページに入っている' % PAGE[c])

# ---- D 3語 ----
NG = ['復習', 'テスト', '測定']
blk = CK[CK.index('function open235sec('):CK.index('function build(){')] + ''.join(' '.join(v) for v in look.values())
ok(not any(w in blk for w in NG), 'D 切替の文と紙の見出しに「復習」「テスト」「測定」が無い')

print('ALL OK' if not fails else 'FAIL %d' % len(fails), fails[:10])
sys.exit(1 if fails else 0)
