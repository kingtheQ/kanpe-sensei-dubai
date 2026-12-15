# -*- coding: utf-8 -*-
"""タスク226(恒常テスト): キング 2026-12-14「設定ボタンがアイコンだけでは分かりづらいです。アイコンの下か横に「せってい」の文字を付けてください。
  ルルのヒントの「右上のせってい」と見た目が一致するようにしてください。恒常テストも足してください。」
  使い方: python3 -I -B tour-src/tests/test_task226.py   (先に python3 tour-src/build.py)
  (A=ブラウザなし。いつも回る。B=ヘッドレス。ブラウザ(Playwright/Chromium)が無い環境では「未実行」と出して A の結果で終わる)
見るもの:
 (A1-A3) 設定ボタンを作る1か所(dubai/ の mkSetBtn)が 絵＋「せってい」の文字を入れる。🌏 は変えない。土台から作る全16ページに入っている。
         設定ボタンは4か所(地図の帯・発音教室の帯・場面の行・フォニックスの帯)とも mkSetBtn で作る
 (A4) 上の帯(地図・発音教室・フォニックス)は 44px の正方形のまま、絵の下に文字(帯の幅を変えない)。文字が枠に収まる
 (A5-A7) 場面画面(tour/ 15ページ): メッセージ枠の上辺の右に 横ならび[絵 せってい](幅80px)。✕・せってい・🌏 が重ならない。
         名札(.who)・結果の札(.tag/.pa)がボタンの列に重ならない(🌏 が出ているときと隠れているとき。幅 320〜480px)
 (A8-A9) ルルのヒント: 羽田の搭乗の「右上の「せってい」」は、場面画面の設定ボタン(メッセージ枠の上辺の右＝絵の右上の角の下)を指し、
         ボタンの文字と同じ「せってい」。タイトル(右下の ⚙)を「右上」と書いた文は無い
 (A10-A11) タイトル(world/)の設定ボタン: 右下(219)のまま・高さ 44px・絵の横に「せってい」(幅 88px)。「▶ タップして はじめる」は どの幅でも ⚙ の上
 (A12) 場面画面の右下のマイク(213)は今のまま。226 の CSS はマイクに触れない
 (B) ブラウザ: 320×538・390×844 で 場面の設定ボタンに「せってい」が見え、✕・名札・本文と重ならず、メッセージ枠の上辺の右にある。
     地図の帯の設定ボタンの文字が見える。タイトルの ⚙ の「せってい」が見え、「タップして はじめる」と重ならない
実機の見え方(文字の読みやすさ・指の届きやすさ・端末の字の幅)は、このテストでは分からない。"""
import os, re, sys, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()
def last(sel, text):
    """最後に書かれた sel{...} の中身(後に書いたものが勝つ)"""
    ms = list(re.finditer(r'(?:^|[}\n])' + re.escape(sel) + r'\{([^{}]*)\}', text))
    return ms[-1].group(1) if ms else ''
def px(prop, body):
    m = re.search(r'(?:^|;)' + re.escape(prop) + r':(-?\d+)px', body)
    return int(m.group(1)) if m else None

LABEL = 'せってい'
DUB = rd('dubai/index.html')
TOUR = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if '/maptest/' not in p)
BUILT = ['dubai/index.html'] + TOUR

# ============ (A) ブラウザなし ============
MK = ("function mkSetBtn(id){var b=id?$m(id):el('button','setbtn');b.type='button';b.setAttribute('aria-label','せってい');"
      "b.innerHTML=SETICON+'<span class=\"setlbl\" aria-hidden=\"true\">せってい</span>';b.classList.add('lb');b.addEventListener('click',openSettings);return b}")
chk('A1 設定ボタンを作る1か所(mkSetBtn)が 絵(SETICON)＋「せってい」の文字(読み上げは aria-label の1回だけ)', MK in DUB)
mw = re.search(r"function mkWorldBtn\(\)\{[^\n]*?return b\}", DUB)
chk('A1b 🌏(mkWorldBtn)には文字を足さない(設定ボタンだけ)', bool(mw) and 'setlbl' not in mw.group(0) and "classList.add('lb')" not in mw.group(0))
miss = [p for p in BUILT if MK not in rd(p) or '.setbtn .setlbl{' not in rd(p)]
chk('A2 土台から作る全%dページ(dubai・tour 14・ending)に 絵＋せってい の設定ボタンと文字の書き方が入っている' % len(BUILT), len(BUILT) == 16 and not miss, miss[:3])
INIT = ("var mb=document.querySelector('#mapView .mapbar>div'),sb=$m('sndBtn');if(mb&&sb)mb.insertBefore(mkSetBtn(),sb);",
        "bm.insertBefore(mkSetBtn(),$m('boothBack'))",
        "st.appendChild(sw);st.appendChild(mkSetBtn())",
        "mkSetBtn('phoSet');")
nomk = [(p, i) for p in BUILT for i, t in enumerate(INIT) if t not in rd(p)]
chk('A3 設定ボタン4か所(地図の帯・発音教室の帯・場面の行・フォニックスの帯)とも mkSetBtn で作る(どれも文字つき)', not nomk, nomk[:3])
# 既存の設定ボタンの置き場で、mkSetBtn を通らないもの(素の setbtn で ⚙ だけ)が増えていない
raw = [p for p in BUILT if [b for b in re.findall(r'<button[^>]*class="setbtn"[^>]*>', rd(p)) if 'id="phoSet"' not in b]]
chk('A3b ページの HTML に mkSetBtn を通らない設定ボタン(絵だけ)が無い', not raw, raw[:3])

# ---- 上の帯(44px の正方形・縦ならび) ----
base = last('.setbtn', DUB); lb = last('.setbtn.lb', DUB); lsvg = last('.setbtn.lb svg', DUB); lab = last('.setbtn .setlbl', DUB)
W0, H0 = px('width', base), px('height', base); BD = px('border', base.replace('border:2px solid', 'border:2px')) or 2
F0 = px('font-size', lab); S0 = px('width', lsvg); G0 = px('gap', lb)
inner = (W0 or 0) - 2 * BD
chk('A4 帯の設定ボタンは 44px の正方形のまま(帯の幅を変えない)・絵の下に文字(縦ならび)', (W0, H0) == (44, 44) and 'flex-direction:column' in lb, (W0, H0, lb))
chk('A4b 帯: 文字「せってい」(%dpx×4字)が枠の内側 %dpx に収まり、絵 %dpx＋すき間＋文字が高さに収まる' % (F0 or 0, inner, S0 or 0),
    bool(F0 and S0) and F0 >= 10 and len(LABEL) * F0 <= inner and S0 + (G0 or 0) + F0 <= inner and 'letter-spacing:0' in lab and 'white-space:nowrap' in lab)

# ---- 場面画面の行(横ならび) ----
U226 = rd('tour-src/ui226.css')
nou = [p for p in TOUR if U226.strip() not in rd(p)]
chk('A5 場面の行の書き方(ui226.css)が tour の全%dページに入っている' % len(TOUR), len(TOUR) == 15 and not nou, nou[:3])
order = [p for p in TOUR if U226.strip() in rd(p) and not (rd(p).index('#msg>.setbtn{right:48px}') < rd(p).index(U226.strip()) and rd(p).index('body.micfix #micFab{') < rd(p).index(U226.strip()))]
chk('A5b ui226.css は 197(ボタンを枠の上辺へ)・213(マイク) のあと(あとに書いたものが勝つ)', not order, order[:3])
P = rd('tour/index.html')
STY = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', P, re.S))   # ページの全部の <style>
row = last('#msg>#exitBtn,#msg>.setbtn', STY)
ex = last('#msg>#exitBtn', STY); st = last('#msg>.setbtn', STY); sl = last('#msg>.setbtn.lb', STY); wb = last('#msg>.setbtn.wb', STY)
ssvg = last('#msg>.setbtn.lb svg', STY); slab = last('#msg>.setbtn.lb .setlbl', STY)
BH, BW = px('height', row), px('width', row); TOP = px('top', row)
XR, SR, SW, WR = px('right', ex), px('right', st), px('width', sl), px('right', wb)
chk('A6 場面の設定ボタンは 横ならび(絵 せってい)・幅 %spx・高さ %spx(197 の高さのまま)' % (SW, BH), SW == 80 and BH == 34 and 'flex-direction:row' in sl)
fs, sv, gp = px('font-size', slab), px('width', ssvg), px('gap', sl)
chk('A6b 場面: 絵 %spx＋すき間＋「せってい」%spx×4字 が枠の内側(幅 %spx)に収まる・高さにも収まる' % (sv, fs, (SW or 0) - 4),
    bool(fs and sv) and fs >= 11 and sv + (gp or 0) + len(LABEL) * fs <= (SW or 0) - 4 and max(sv, fs) <= (BH or 0) - 4)
X = (XR, XR + BW); S = (SR, SR + SW); WB = (WR, WR + BW)   # 右からの距離 [右端, 左端]
def sep(a, b, gap=4): return a[1] + gap <= b[0] or b[1] + gap <= a[0]
# タスク239: ✕ は舞台の左上の「マップにもどる」になり、枠の上辺から外れた(ui197.js はもう移さない)。上辺に並ぶのは せってい と 🌏 だけ
noX = "#sceneView .stage #exitBtn,#sceneView .stage .setbtn'" not in P and ('class="b239"' in P or 'class="b239 m244"' in P)   # 244: 地図の絵だけのボタン(class に m244 が付く)
chk('A7 せってい(右%d〜%d)・🌏(右%d〜%d)が重ならない(すき間 4px 以上)。✕ は枠の上辺に無い(239)' % (S + WB), sep(S, WB) and noX)
WHO = last('#msg .who', STY); TAG = last('#msg .tag,#msg .pa', STY)
HID = '#msg:has(>.setbtn.wb[style*="none"])'
WHOH = last(HID + ' .who', STY); TAGH = last(HID + ' .tag,' + HID + ' .pa', STY)
wl = px('left', last('.win .who', STY)) or 12
def mx(b):
    m = re.search(r'max-width:calc\(100% - (\d+)px\)', b); return int(m.group(1)) if m else None
probs = []
for w in range(288, 481, 8):   # メッセージ枠の幅(画面 320px のとき 288px 〜 いちばん広い 480px)
    for shown, who_r, tag_r, edge in ((True, mx(WHO), px('right', TAG), WB[1]), (False, mx(WHOH), px('right', TAGH), S[1])):
        if who_r is None or tag_r is None: probs.append(('指定なし', shown)); continue
        who_end_from_right = w - (wl + (w - who_r))   # 名札の右端(右からの距離)
        if who_end_from_right < edge + 4: probs.append((w, shown, '名札', who_end_from_right, edge))
        if tag_r < edge + 4: probs.append((w, shown, '札', tag_r, edge))
chk('A7b 名札・結果の札がボタンの列に重ならない(🌏 が出ているとき・隠れているとき、枠の幅 288〜480px)', not probs, probs[:4])

# ---- ルルのヒントの「右上の「せってい」」 ----
H = rd('tour-src/hint211.js')
hb = re.search(r"\[/\^hnd_board_/,'([^']*)'\]", H)
chk('A8 羽田の搭乗のルルのヒントは「右上の「%s」」(ボタンの文字と同じ言葉)' % LABEL, bool(hb) and ('右上の「%s」' % LABEL) in hb.group(1), hb.group(1) if hb else '')
pos_ok = TOP is not None and TOP < 0 and 'position:absolute' in row and SR is not None and SR <= 60 and 'left:auto' in row
dom_ok = re.search(r'<div class="stage">.*?</div>\s*<div class="win" id="msg">', P, re.S) is not None
chk('A8b ヒントが指す場面の設定ボタンは 右上(メッセージ枠の上辺から上へ%dpx・右から%dpx。名札の行の右端＝場面の絵の右下の角の下)' % (-(TOP or 0), SR or 0),
    pos_ok and dom_ok and "els.forEach(function(b){m.appendChild(b)})" in P)
hnd = [p for p in TOUR if "[/^hnd_board_/," in rd(p)]
chk('A8c ヒントは場面画面のページ(tour/。どのページも場面の設定ボタンは同じ右上の行)だけにあり、タイトル(world/)には無い',
    'tour/index.html' in hnd and not [p for p in hnd if U226.strip() not in rd(p)] and 'HINT211' not in rd('world/index.html') and '右上の「せってい」' not in rd('world/index.html'), len(hnd))
W = rd('world/index.html')
POSW = r'(右上|右下|左上|左下|上|下|右|左)の「?せってい'
wrong = [('world', m.group(1)) for m in re.finditer(POSW, W)]
wrong += [(f, m.group(1)) for f in TOUR for m in re.finditer(POSW, rd(f)) if m.group(1) != '右上']
chk('A9 「○○の せってい」と位置を書いた文は、場面画面では「右上」だけ・タイトル(右下の ⚙)には無い(位置の言葉とボタンの位置が食い違わない)', not wrong, wrong[:3])

# ---- タイトル(world/) ----
WS = W[:W.index('</style>')]
g = last('.tgear', WS); gs = last('.tgear svg', WS); gl = last('.tgear .setlbl', WS)
GW, GH, GB, GR = px('width', g), px('height', g), 10, 10
tset = re.search(r'<button type="button" class="tgear" id="tSet" aria-label="せってい">.*?</button>', W, re.S)
chk('A10 タイトルの設定ボタン: 絵の横に「せってい」の文字(読み上げは aria-label の1回)・高さ 44px・幅 %spx' % GW,
    bool(tset) and '<span class="setlbl" aria-hidden="true">せってい</span>' in tset.group(0) and GH == 44 and GW == 88 and 'gap:' in g)
gfs, gsv = px('font-size', gl), px('width', gs)
chk('A10b タイトル: 絵 %spx＋すき間＋「せってい」%spx×4字 が二重枠(4px)の内側に収まる' % (gsv, gfs),
    bool(gfs and gsv) and gfs >= 12 and gsv + (px('gap', g) or 0) + len(LABEL) * gfs + 2 * 3 <= GW - 8)
chk('A10c タイトルの設定ボタンは 219 の右下のまま(下10px・右10px)', 'bottom:calc(env(safe-area-inset-bottom,0px) + 10px)' in g and 'right:calc(env(safe-area-inset-right,0px) + 10px)' in g and not re.search(r'(^|;)top:', g))
lift = re.search(r'#startBtn\{padding-bottom:calc\(env\(safe-area-inset-bottom,0px\) \+ (\d+)px\)\}', WS)
chk('A11 「▶ タップして はじめる」は どの幅でも ⚙ の上(下の余白 %spx ≧ ⚙ の下10＋44＋すき間8)' % (lift.group(1) if lift else '?'),
    bool(lift) and int(lift.group(1)) >= GB + GH + 8)

# ---- マイク(213)は今のまま ----
MICRULE = "body.micfix #micFab{left:auto!important;top:auto!important;right:max(8px,env(safe-area-inset-right),calc((100vw - 480px)/2 + 8px))!important;bottom:max(10px,env(safe-area-inset-bottom))!important}"
PLAY = TOUR   # 219 と同じ 15ページ(ending にもマイクの決まりが入っている)
nomic = [p for p in PLAY if MICRULE not in rd(p) or '#micFab{width:64px;height:64px}' not in rd(p)]
chk('A12 場面画面の全%dページ: 右下のマイク(213)は今のまま・226 の書き方はマイクに触れない' % len(PLAY), len(PLAY) == 15 and not nomic and 'micFab' not in U226 and 'micFab' not in last('.setbtn.lb', DUB))

# ============ (B) ブラウザ ============
HAVE = True
try:
    sys.path.insert(0, os.path.join(HERE, 'flow025'))
    from play import serve, INIT as PINIT
    from playwright.sync_api import sync_playwright
except Exception as e:
    HAVE = False; print('ブラウザのテスト(B)は未実行:', str(e)[:80])
if HAVE:
    try:
        HOOK = "requestAnimationFrame(frame);\n})();"
        def hooked(route):
            r = route.fetch(); body = r.text()
            route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,startVid:startVid,PBY:PBY};" + HOOK, 1))
        START = """(v)=>{var pl=null;Object.keys(__T.PBY).forEach(function(k){var P=__T.PBY[k];if(!pl&&(P.v||[]).indexOf(v)>=0)pl=P});if(!pl)return 'noplace';try{__T.startVid(pl,v,null)}catch(e){return 'ERR '+e}return 'ok'}"""
        POS = """()=>{function R(e){if(!e||!e.offsetParent)return null;var r=e.getBoundingClientRect();return r.width?[r.left,r.top,r.right,r.bottom]:null}
          var s=document.querySelector('#msg>.setbtn.lb'),l=s&&s.querySelector('.setlbl');
          return {s:R(s),l:R(l),lt:l?l.textContent:'',x:R(document.getElementById('exitBtn')),w:R(document.getElementById('who')),t:R(document.getElementById('msgText')),
                  m:R(document.getElementById('msg')),st:R(document.querySelector('#sceneView .stage')),iw:innerWidth}}"""
        def ov(a, b): return bool(a and b) and a[0] < b[2] - .5 and b[0] < a[2] - .5 and a[1] < b[3] - .5 and b[1] < a[3] - .5
        def inside(a, b): return bool(a and b) and a[0] >= b[0] - .5 and a[1] >= b[1] - .5 and a[2] <= b[2] + .5 and a[3] <= b[3] + .5
        with sync_playwright() as pw:
            srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
            br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
            for vw, vh in [(320, 538), (390, 844)]:
                ctx = br.new_context(viewport={'width': vw, 'height': vh}); ctx.add_init_script(PINIT)
                ctx.route(re.compile(r'.*/index\.html.*'), hooked)
                q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:120]))
                q.goto(base + '/tour/index.html?check=1&fr=off&mr=0'); q.wait_for_timeout(900)
                m = q.evaluate("()=>{var b=document.querySelector('#mapView .mapbar .setbtn.lb');if(!b||!b.offsetParent)return null;var r=b.getBoundingClientRect(),l=b.querySelector('.setlbl').getBoundingClientRect();return [r.width,r.height,l.left>=r.left-.5&&l.right<=r.right+.5,b.textContent]}")
                chk('B1 %dx%d: 地図の帯の設定ボタンは 44px の正方形で「せってい」の文字が枠の中に見える' % (vw, vh), bool(m) and round(m[0]) == 44 and round(m[1]) == 44 and m[2] and LABEL in m[3], m)
                r = q.evaluate(START, 'hnd_board_star'); q.wait_for_timeout(1500)
                o = q.evaluate(POS)
                chk('B2 %dx%d: 羽田の搭乗の場面で 設定ボタンに「せってい」が見え、文字はボタンの中' % (vw, vh), r == 'ok' and o['lt'] == LABEL and inside(o['l'], o['s']), (r, o['lt']))
                okpos = bool(o['s'] and o['m']) and o['s'][1] < o['m'][1] and o['s'][2] > o['iw'] * .6 and o['s'][2] <= o['iw']
                chk('B3 %dx%d: 設定ボタンは右上(メッセージ枠の上辺より上・画面の右側・画面の中)' % (vw, vh), okpos, o['s'])
                chk('B4 %dx%d: 設定ボタンが ✕・名札・本文と重ならない' % (vw, vh), not ov(o['s'], o['x']) and not ov(o['s'], o['w']) and not ov(o['s'], o['t']), o)
                chk('B5 %dx%d: ページのエラーなし' % (vw, vh), not errs, errs[:2])
                ctx.close()
                ctx = br.new_context(viewport={'width': vw, 'height': vh}); q = ctx.new_page()
                q.goto(base + '/world/'); q.wait_for_timeout(700)
                t = q.evaluate("""()=>{function R(e){if(!e||!e.offsetParent)return null;var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
                  var g=document.getElementById('tSet');return {g:R(g),l:R(g&&g.querySelector('.setlbl')),s:R(document.querySelector('#startBtn span')),t:R(document.getElementById('sTitle'))}}""")
                chk('B6 %dx%d: タイトルの設定ボタンは右下で「せってい」が見え、「タップして はじめる」と重ならない' % (vw, vh),
                    bool(t['g'] and t['l'] and t['t']) and round(t['t'][2] - t['g'][2]) == 10 and round(t['t'][3] - t['g'][3]) == 10 and inside(t['l'], t['g']) and not ov(t['g'], t['s']), t)
                ctx.close()
            br.close(); srv.shutdown()
    except Exception as e:
        if 'Executable doesn' in str(e) or 'playwright install' in str(e): print('ブラウザのテスト(B)は未実行: ブラウザが無い')
        else: raise

print('\nNG %d' % len(bad), bad)
sys.exit(1 if bad else 0)
