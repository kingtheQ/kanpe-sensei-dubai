# -*- coding: utf-8 -*-
"""タスク219(恒常テスト): キング 2026-12-14「タイトル画面の右上にある設定ボタンを、右下に移動してください。
  場面画面では右下にマイクがあるので、そちらは今のままにしてください。恒常テストも足してください。」
  使い方: python3 -I -B tour-src/tests/test_task219.py
  (A=ブラウザなし。いつも回る。B=ヘッドレス。ブラウザ(Playwright/Chromium)が無い環境では「未実行」と出して A の結果で終わる)
見るもの:
 (A1-A4) タイトル(world/)の ⚙(#tSet): 右下(下10px・右10px＋安全域)・高さ44px(幅はタスク226で「せってい」の文字が付いて 88px)・右上の指定(top)が残っていない・押すと設定へ
 (A5-A7) 重ならない: はじめから／つづきから の枠は ⚙ の上(下の余白 64px)・「▶ タップして はじめる」は 380px 未満の画面で ⚙ の上へ。
         幅 320〜1024・高さ 538〜932 で、⚙ と 文字(いちばん広く見積もった幅)・枠 の四角を計算して重ならないこと
 (A8-A11) 場面画面のマイク(213)は今のまま: 全15ページで fix213・micfix・64px・右下の指定が同じ。ui213.css の決まりも同じ。
         タイトルの ⚙ の部品(tgear/tSet)は場面画面のページに入っていない(別の部品)
 (B) ブラウザ: 320×538・360×640・390×844・430×932 で ⚙ の位置(右下からの余白)・文字や枠と重ならない・押すと設定が開く
実機の見え方(指の届きやすさ・端末の安全域)は、このテストでは分からない。"""
import os, re, sys, glob, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

W = rd('world/index.html')
STY = W[:W.index('</style>')]
def rule(sel, text=STY):
    """最後に書かれた sel{...} の中身(後に書いたものが勝つので最後を見る)"""
    ms = list(re.finditer(re.escape(sel) + r'\{([^{}]*)\}', text))
    return ms[-1].group(1) if ms else ''

# ============ (A) ブラウザなし ============
g = rule('.tgear')
GEAR, GB, GR = 44, 10, 10
_mw = re.search(r'width:(\d+)px;height:44px', g)
GEARW = int(_mw.group(1)) if _mw else 0   # タスク226: 絵の横に「せってい」の文字が付き、幅は 88px(高さ 44px のまま)
chk('A1 ⚙ は下と右で置く(下10px・右10px。端末の安全域の内側)',
    'bottom:calc(env(safe-area-inset-bottom,0px) + 10px)' in g and 'right:calc(env(safe-area-inset-right,0px) + 10px)' in g and 'position:absolute' in g, g[:120])
chk('A2 ⚙ の右上の指定(top)が残っていない', not re.search(r'(^|;)top:', g) and not re.search(r'\.tgear\{[^}]*top:', STY), g[:60])
chk('A3 ⚙ の高さは 44px のまま・幅は 44px 以上(226 で「せってい」の文字の分 88px)(押せる大きさ)・ほかの物より上(z-index)', GEARW >= 44 and 'z-index:6' in g, GEARW)
chk('A4 ⚙ はタイトル(#sTitle)の中にあり、押すと設定へ(タイトルから開いた印つき)',
    re.search(r'<main class="screen" id="sTitle" hidden>.*?<button type="button" class="tgear" id="tSet" aria-label="せってい">.*?</main>', W, re.S) is not None
    and "$('tSet').addEventListener('click',function(){blip();openSet({title:true})})" in W)
c = rule('.cmd')
mc = re.search(r'bottom:calc\(env\(safe-area-inset-bottom,0px\) \+ (\d+)px\)', c)
CMDB = int(mc.group(1)) if mc else 0
chk('A5 はじめから／つづきから の枠は ⚙ の上(枠の下の余白 ≧ ⚙の下10＋44＋すき間8)', CMDB >= GB + GEAR + 8, '%dpx' % CMDB)
mq = re.search(r'@media \(max-width:(\d+)px\)\{\.startbtn\{padding-bottom:calc\(env\(safe-area-inset-bottom,0px\) \+ (\d+)px\)\}\}', STY)
NARROW, LIFT = (int(mq.group(1)), int(mq.group(2))) if mq else (0, 0)
m226 = re.search(r'#startBtn\{padding-bottom:calc\(env\(safe-area-inset-bottom,0px\) \+ (\d+)px\)\}', STY)
LIFTALL = int(m226.group(1)) if m226 else 0   # タスク226: ⚙ が幅 88px になったので、どの幅でも ⚙ の上へ上げる
chk('A6 「▶ タップして はじめる」は幅の狭い画面で ⚙ の上へ上げる', NARROW >= 379 and LIFT >= GB + GEAR + 8, '%s %s' % (NARROW, LIFT))
sb = rule('.startbtn', STY[:STY.index('@media (max-width:%d' % NARROW)] if mq else STY); ss = rule('.startbtn span')
mp = re.search(r'padding:0 0 calc\(env\(safe-area-inset-bottom,0px\) \+ ([\d.]+)%\)', sb)
fs = re.search(r'font-size:(\d+)px', ss); ls = re.search(r'letter-spacing:\.(\d+)em', ss)
txt = re.search(r'id="startBtn"[^>]*><span>([^<]*)</span>', W).group(1)
PCT, FS, LSP = float(mp.group(1)) if mp else 0, int(fs.group(1)) if fs else 0, (int(ls.group(1)) / 10.0) if ls else 0
# 文字の幅はいちばん広く見積もる(空白も全角の幅・字間つき)。高さは 1.6 行分
TW = len(txt) * FS * (1 + LSP); TH = FS * 1.6
def boxes(vw, vh):
    w = min(vw, 430)                     # .screen は最大 430px
    gear = (w - GR - GEARW, vh - GB - GEAR, w - GR, vh - GB)   # タスク226: 幅は CSS の値(88px)
    pb = LIFT if vw <= NARROW else (LIFTALL or w * PCT / 100.0)   # padding の % は幅に対して(226 からは どの幅でも LIFTALL)
    text = (w / 2 - TW / 2, vh - pb - TH, w / 2 + TW / 2, vh - pb)
    cmd = (16, 0, w - 16, vh - CMDB)       # 枠は下の余白より上(高さは中身しだいなので上端は0とみなす)
    return w, gear, text, cmd
def hit(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
SIZES = [(320, 538), (320, 568), (360, 640), (375, 667), (379, 700), (380, 700), (390, 844), (414, 896), (430, 932), (768, 1024), (1024, 768)]
over = [(vw, vh, n) for vw, vh in SIZES for n, b in (('文字', boxes(vw, vh)[2]), ('枠', boxes(vw, vh)[3])) if hit(boxes(vw, vh)[1], b)]
chk('A7 %d通りの画面で ⚙ が「タップして はじめる」(見積もり幅 %dpx)・はじめから／つづきから の枠と重ならない' % (len(SIZES), TW), bool(mp and fs and ls) and not over, over[:4])
inside = all(boxes(vw, vh)[1][0] >= 0 and boxes(vw, vh)[1][1] >= 0 for vw, vh in SIZES)
chk('A7b ⚙ はどの画面でも画面の中(右下の角から 10px)', inside)

# ---- 場面画面のマイク(213)は今のまま ----
PAGES = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if '/maptest/' not in p)
css = rd('tour-src/ui213.css')
MICRULE = "body.micfix #micFab{left:auto!important;top:auto!important;right:max(8px,env(safe-area-inset-right),calc((100vw - 480px)/2 + 8px))!important;bottom:max(10px,env(safe-area-inset-bottom))!important}"
chk('A8 ui213.css: マイクの置き場(右下・右8px・下10px)と大きさ 64px の決まりが213のまま', MICRULE in css and '#micFab{width:64px;height:64px}' in css)
nofix = [p for p in PAGES if not (MICRULE in rd(p) and '#micFab{width:64px;height:64px}' in rd(p) and "function place(t,b){if(fix213(b))return;" in rd(p) and "bd.add('micfix')" in rd(p))]
chk('A9 場面画面の全%dページ: マイクは右下・64px・fix213 が先(213のまま)' % len(PAGES), len(PAGES) == 15 and not nofix, nofix[:3])
leak = [p for p in PAGES if re.search(r'\btgear\b|id="tSet"', rd(p))]
chk('A10 タイトルの ⚙ の部品(tgear・tSet)は場面画面のページに入っていない(マイクと部品を共有しない)', not leak, leak[:3])
chk('A11 タイトル(world/)にはマイクの部品が無い(⚙ の移動がマイクに及ばない)', 'micFab' not in W and 'micfix' not in W)

# ============ (B) ブラウザ ============
HAVE = True
try:
    sys.path.insert(0, os.path.join(HERE, 'flow025'))
    from play import serve
    from playwright.sync_api import sync_playwright
except Exception as e:
    HAVE = False; print('ブラウザのテスト(B)は未実行:', str(e)[:80])
if HAVE:
    try:
        JS = """()=>{function r(s){var e=document.querySelector(s);if(!e||!e.offsetParent)return null;var b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]}
          return {t:r('#sTitle'),g:r('#tSet'),s:r('#startBtn span'),c:r('#cmd')}}"""
        def ov(a, b): return bool(a and b) and a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
        with sync_playwright() as pw:
            srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
            br = pw.chromium.launch(args=['--no-sandbox'])
            for vw, vh in [(320, 538), (360, 640), (390, 844), (430, 932)]:
                q = br.new_page(viewport={'width': vw, 'height': vh}); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:120]))
                q.goto(base + '/world/'); q.wait_for_timeout(700)
                m = q.evaluate(JS); t, g0 = m['t'], m['g']
                pos = g0 and (round(t[2] - g0[2]), round(t[3] - g0[3]), round(g0[2] - g0[0]))
                chk('B1 %dx%d: ⚙ は右下(右・下の余白 10px・幅 %dpx)' % (vw, vh, GEARW), pos == (10, 10, GEARW), pos)
                chk('B2 %dx%d: ⚙ と「タップして はじめる」が重ならない' % (vw, vh), m['s'] is not None and not ov(g0, m['s']), m['s'])
                q.click('#startBtn'); q.wait_for_timeout(400)
                m = q.evaluate(JS)
                chk('B3 %dx%d: はじめから／つづきから の枠が出ても ⚙ と重ならない・⚙ は右下のまま' % (vw, vh), m['c'] is not None and not ov(m['g'], m['c']) and m['g'] == g0, m['c'])
                q.click('#tSet'); q.wait_for_timeout(300)
                chk('B4 %dx%d: ⚙ を押すと設定(しゅっぱつ準備)が開く・ページのエラーなし' % (vw, vh), q.evaluate("()=>!!document.getElementById('sSet').offsetParent") and not errs, errs[:2])
                q.close()
            br.close(); srv.shutdown()
    except Exception as e:
        if 'Executable doesn' in str(e) or 'playwright install' in str(e): print('ブラウザのテスト(B)は未実行: ブラウザが無い')
        else: raise

print('\nNG %d' % len(bad), bad)
sys.exit(1 if bad else 0)
