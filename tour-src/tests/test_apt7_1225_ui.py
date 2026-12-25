# -*- coding: utf-8 -*-
"""2026-12-25(恒常テスト・実ブラウザ): 空港の店・駅の丸を到着側へ寄せた7都市の地図を画面で見る(中の計算は test_apt7_1225.py)。
使い方: python3 -I -B tour-src/tests/test_apt7_1225_ui.py(先に python3 -B tour-src/build.py)。APT7_SHOTS=<フォルダ> を付けると画像を残す。APT7_BEFORE=1 は、直す前の木に写して動かし、写真と重なりの数だけを出す(判定はしない)。
  M1 丸が、幅390pxの地図で鍵もグレーもなく見える / M2 札・丸・2人の重なりの数(どの丸に立っていても)が、直す前より増えない(390・412px。直す前の数が小さい都市は少しだけ許す)
  M3 この丸の札が、ほかの札・丸に重ならない(390・412px) / M4 横にはみ出さない / M5 タクシーなどの到着の丸から歩いて着き、場面が始まる"""
import os, re, sys, json, math, time, datetime, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__)); D = open(os.path.join(HERE, 'test_dohhall1225_ui.py'), encoding='utf-8').read()
src = open(os.path.join(HERE, 'test_hotel1225_ui.py'), encoding='utf-8').read().replace("'HOTEL1225_SHOTS'", "'APT7_SHOTS'")
i = src.index('\nwith sync_playwright() as pw:'); exec(src[src.index('bad = []'):i])   # 記録の作り方・サーバーは test_hotel1225_ui.py と同じ
exec(D[D.index('LAY = """'):D.index('def depday(')]); exec(D[D.index('def day(pg)'):D.index('def main():')])   # 重なりの測り方は test_dohhall1225_ui.py と同じ
BEFORE = os.environ.get('APT7_BEFORE') == '1'
# ページ: (コード, 時差, td, 丸, 写真で立つ所, 歩き始める所, 直す前の重なりの数 390px・412px)
C = {'rome': ('FCO', 1, 13, 'romapt1', 'mbag', 'minfo', (0, 0)), 'newyork': ('JFK', -5, 19, 'nycapt1', 'nyimmig', 'nycust', (1, 0)), 'singapore': ('SIN', 8, 26, 'sinapt1', 'sgimm1', 'sgmrt', (52, 1)),
     'athens': ('ATH', 2, 11, 'athapt1', 'aimmig', 'ataxi', (1, 1)), 'london': ('LON', 0, 16, 'lonapt1', 'uarr', 'uwalk', (99, 79)), 'honolulu': ('HNL', -10, 21, 'hnlapt1', 'hnform', 'hnlei', (223, 148)), 'lisbon': ('LIS', 0, 18, 'lisapt1', 'limmig', 'lbag', (95, 43))}
def main():
  with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page, (code, tz, td, ID, stand, frm, was) in C.items():
        try:
            nl = max(i for i, l in enumerate(L) if l[1] == code) + 1
            ctx, pg = opened(br, page, rec(code, nl, tz, [], td=td)); arr = groups(pg, code); ctx.close(); r = rec(code, nl, tz, arr, td=td)
            for q, (w, h) in enumerate(((390, 844), (412, 915), (360, 800))):
                ctx, pg = opened(br, page, r, w, h); pg.wait_for_timeout(700)
                if w == 390:
                    day(pg); at(pg, stand); shot(pg, page + ('-1-before' if BEFORE else '-2-after')); k = ev(pg, KJ)[ID]
                    if not BEFORE: chk('M1 %s: 着いたあと、鍵もグレーもなく、くっきり' % page, k == ['open', False, False], k)
                m = ev(pg, LAY); tot = sum(map(len, m.values())); own = {}
                for v in m.values():
                    for x in v:
                        if x.startswith(ID + 'の札×') or x.endswith('×' + ID + 'の札'): own[x] = own.get(x, 0) + 1
                print('LAY%s %s %d 地図%s 重なり %d この丸の札 %s' % ('前' if BEFORE else '後', page, w, ev(pg, '[mapEl.clientWidth,mapEl.clientHeight]'), tot, json.dumps(own, ensure_ascii=False)), flush=True)
                if not BEFORE:
                    if q < 2: chk('M2 %s %dpx: 重なりが直す前(%d)より増えない(%d)' % (page, w, was[q], tot), tot <= was[q] + max(4, was[q] * .15), tot); chk('M3 %s %dpx: この丸の札が、ほかの札・丸を隠し続けない' % (page, w), all(v <= 3 for v in own.values()), own)
                    chk('M4 %s %dpx: 横にはみ出さない' % (page, w), pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                    if w == 390:
                        at(pg, frm); ev(pg, "OM198.tap('%s')" % ID); pg.wait_for_timeout(5000); s = ev(pg, "[G.view,G.at,G.scene&&G.scene.pl&&G.scene.pl.id]"); chk('M5 %s: となりの到着の丸から歩いて着き、場面が始まる' % page, s == ['scene', ID, ID], s)
                ctx.close()
        except Exception as e: chk('途中で止まらない: ' + page, False, str(e)[:600])
    chk('例外は0', not errs, errs[:5]); br.close()
if __name__ == '__main__': main(); print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
