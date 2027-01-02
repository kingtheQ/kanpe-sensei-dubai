"""試作のページを、本編のページ(tour/index.html)から作る。使い方: make.py <リポジトリ> <出力> [声のフォルダ] [文字の形(woff2)のフォルダ]
本編のページ・build.py は変えない。外へつなぐ所(中継・Azure・天気)は止める。"""
import sys, os, re, json, shutil
G, O = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None; F = sys.argv[4] if len(sys.argv) > 4 else None
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G + '/tour-src'); import staffstory0102_data as D, staffmeet0102_data as M
assert not D.check() and not M.check(), (D.check(), M.check())
rd = lambda p: open(p, encoding='utf-8').read(); h = rd(G + '/tour/index.html')
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:80]); h = h.replace(a, b)
def art(page, i):   # ほかの都市の場面の絵の置き方は、そのページで実際に使っている値を写す
    s = rd(G + '/tour/%s/index.html' % page); m = re.search(r"^ART\.%s=(\{.*\});$" % i, s, re.M); assert m, i; return m[1]
vm = json.loads(rd(V + '/map.json')) if V else {}
src = {}; S2V = set(D.voices())   # 試作3で足した文は、短いファイル名にする。自由に話す所の一言は入れない(スマホの読み上げに声をそろえる)
MV = [x for x in M.voices() if x not in S2V]; off = set(M.voices(1)) - set(M.voices()) - S2V
for w, t in off: vm.get(w, {}).pop(t, None)
for k, (w, t) in enumerate(MV):
    if t in vm.get(w, {}): src['m%03d.mp3' % k] = vm[w][t]; vm[w][t] = 'm%03d.mp3' % k
js = rd(G + '/tour-src/staffstory0102.js') + '\n' + rd(H + '/boot.js').replace('/*SCENES*/{}', J(dict(D.scenes(), **M.scenes()))).replace('/*SHOP*/{}', art('lisbon', 'cblispast')).replace('/*GATE*/{}', art('lisbon', 'cblisgate')).replace('/*NY*/{}', art('newyork', 'nvbagel')).replace('/*NYC4*/', rd(G + '/tour-src/staffnyc0102.js')).replace('/*VOICE*/{}', J(vm)).replace('/*MEET3*/', rd(G + '/tour-src/staffmeet0102.js').replace('/*MEET*/null', J(M.page())))
rep("var CHK=/[?&]check=1(?:&|#|$)/.test(location.search);", "var CHK=true;")
rep("var P='chk1:'", "var P='s2b:'")
rep("var ARTBASE='assets/art/';", "var ARTBASE='a/art/';")
# 自由に話す部品: 送り先を、このページの中の返事に差しかえる
i = h.index("function chatUrl(){return"); j = h.index('\n', i); h = h[:i] + "function chatUrl(){return 'page'}" + h[j:]
X = "  fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(st.role"; rep(X, X.replace('fetch(', 'MEET3.chat('))
rep('CHATWAIT=15000', 'CHATWAIT=60000')   # はじめの1回は、AIを使う許可の画面が出るので長く待つ
rep('swaps:0,downMs:60000', 'swaps:0,downMs:5000')
FT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&display=swap">'
if F: rep(FT, '<style>' + ''.join("@font-face{font-family:'M PLUS Rounded 1c';font-weight:%d;font-display:swap;src:url(f/%s-%d.woff2) format('woff2')%s}" % (w, s, w, u) for w in (500, 800) for s, u in (('japanese', ''), ('latin', ';unicode-range:U+0020-007E,U+00A0-00FF,U+2018-201D,U+2026'))) + '</style>')
h = re.sub(r'<!--SW1225-->.*?<!--/SW1225-->', '', h, flags=re.S)
rep("requestAnimationFrame(frame);\n})();", "\n" + js + "\nrequestAnimationFrame(frame);\n})();")
h, n = re.subn(r'<title>[^<]*</title>', '<title>スタッフの人柄 試作4</title>\n<meta name="claude:search" content="ドット絵の英会話ゲームの試作。リスボンのお菓子屋とニューヨークのベーグル屋の人に、会いに行って、マイクで自由に話す短い物語。話した好きな物が、次に行くと店の新しい品になっている。人物は作り話。">\n<script>/* 天気・中継へは つなぎに行かない */(function(){var f=window.fetch;window.fetch=function(u){if(/off\\.invalid/.test(String(u&&u.url||u)))return Promise.reject(new Error("off"));return f.apply(this,arguments)}})()</script>', h, count=1); assert n == 1
h = re.sub(r'https://kanpe-speech-relay[a-z0-9.\-]*workers\.dev', '', h).replace('https://api.open-meteo.com/', 'https://off.invalid/').replace('https://cdn.jsdelivr.net/npm/microsoft-cognitiveservices-speech-sdk', 'https://off.invalid/sdk')
for bad in ('workers.dev', 'kanpe-speech-relay', 'jungood'): assert bad not in h, bad
os.makedirs(O, exist_ok=True); open(O + '/index.html', 'w', encoding='utf-8').write(h)
if F:
    os.makedirs(O + '/f', exist_ok=True)
    for w in (500, 800):
        for s in ('japanese', 'latin'): shutil.copy(F + '/m-plus-rounded-1c-%s-%d-normal.woff2' % (s, w), O + '/f/%s-%d.woff2' % (s, w))
if V:
    os.makedirs(O + '/v', exist_ok=True)
    for d in vm.values():
        for f in d.values(): shutil.copy(V + '/' + src.get(f, f), O + '/v/' + f)
for a in rd(H + '/assets.txt').split():
    d = O + '/a/' + a; os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy(G + '/tour/assets/' + a, d)
# 小物: 今の背景(お菓子の店)から切り出すだけ。新しい絵は描かない
from PIL import Image
A = G + '/tour/assets/art/'; bg = Image.open(A + 'lisbon-pastry-shop-bit.png').convert('RGB'); px = bg.load(); os.makedirs(O + '/a/s2', exist_ok=True)
def gone(x0, x1, name):   # お菓子が無くなった後: すぐ横の すき間の色で うめる
    w = x1 - x0; im = Image.new('RGB', (w, 82)); q = im.load()
    for y in range(82):
        Y = 552 + y
        for x in range(w):
            X = x0 + x; q[x, y] = px[616, Y] if Y >= 604 else px[X, 551]
    im.save(O + '/a/s2/' + name)
gone(622, 731, 'tart-gone-1.png'); gone(731, 839, 'tart-gone-2.png')
c = bg.crop((624, 558, 732, 632)).convert('RGBA'); d = c.load()
for y in range(c.height):
    for x in range(c.width):
        r, g, b, _ = d[x, y]
        if not (r > 75 and r - b > 46): d[x, y] = (0, 0, 0, 0)
c.save(O + '/a/s2/tart.png')
# ニューヨークの店: 店員の手前に来る物(かご・びん)と、壁のベーグル・店員の紙袋を、今の絵から切り出す
ny = Image.open(A + 'nyc-bagel.png').convert('RGB'); px = ny.load(); fo = Image.new('RGBA', ny.size, (0, 0, 0, 0)); q = fo.load(); BT = ((1324, 534, 1354), (1359, 496, 1413), (1414, 548, 1444), (1449, 532, 1525))
for y in range(440, 700):
    for x in range(690, 1536):
        r, g, b = px[x, y]
        if y >= 606 or (not (g - r > 18 and b - r > 18) and (x < 1312 or any(x0 <= x <= x1 and y >= y0 for x0, y0, x1 in BT))): q[x, y] = (r, g, b, 255)
fo.save(O + '/a/art/ny-fore.png', optimize=True)
from PIL import ImageDraw
c = ny.crop((378, 186, 478, 278)).convert('RGBA')
for xy in ((0, 0), (99, 0), (0, 91), (99, 91), (50, 46)): ImageDraw.floodfill(c, xy, (0, 0, 0, 0), thresh=90)
c.save(O + '/a/s2/bagel.png')
c = Image.open(A + 'npc/n1218h118-n_bagel.png').convert('RGBA').crop((0, 186, 56, 266)); c.crop(c.getbbox()).save(O + '/a/s2/ny-bag.png')
for k in ('man-suit-2', 'woman-blonde-suit', 'backpacker', 'man-suit-1', 'woman-hijab', 'man-dashiki'): shutil.copy(A + 'npc/w-back-%s.png' % k, O + '/a/s2/ny-%s.png' % k)
shutil.copy(A + 'npc/n146h56-lis_bag.png', O + '/a/s2/man.png')
print(round(len(h.encode()) / 1e6, 2), 'MB')
