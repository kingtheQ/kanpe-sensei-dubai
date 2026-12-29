"""試作のページを、本編のページ(tour/index.html)から作る。使い方: make.py <リポジトリ> <出力> [声のフォルダ] [文字の形(woff2)のフォルダ]
本編のページ・build.py は変えない。外へつなぐ所(中継・Azure・天気)は止める。"""
import sys, os, re, json, shutil
G, O = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None; F = sys.argv[4] if len(sys.argv) > 4 else None
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G + '/tour-src'); import staffcard1230_data as D
assert not D.check(), D.check()
rd = lambda p: open(p, encoding='utf-8').read(); h = rd(G + '/tour/index.html')
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:80]); h = h.replace(a, b)
def art(page, i):   # ほかの都市の場面の絵の置き方は、そのページで実際に使っている値を写す
    s = rd(G + '/tour/%s/index.html' % page); m = re.search(r"^ART\.%s=(\{.*\});$" % i, s, re.M); assert m, i; return m[1]
arts = "{cblispast:%s,bkchom:%s}" % (art('lisbon', 'cblispast'), art('bangkok', 'bkchom'))
from PIL import Image
zoom = {}
for k in D.ORDER: zoom[k] = round(D.payload()['row']['h'] / Image.open(G + '/tour/assets/art/' + D.PEOPLE[k]['art']).height, 3)
vm = json.loads(rd(V + '/map.json')) if V else {}
js = rd(G + '/tour-src/staffcard1230.js').replace('/*STAFF1230DATA*/null', J(D.payload())) + '\n' + rd(H + '/boot.js').replace('/*SCENES*/{}', J(D.scenes())).replace('/*ARTS*/{}', arts).replace('/*ZOOM*/{}', '(' + J(zoom) + ')').replace('/*VOICE*/{}', J(vm))
rep("var CHK=/[?&]check=1(?:&|#|$)/.test(location.search);", "var CHK=true;")
rep("var P='chk1:'", "var P='sc30:'")
rep("var ARTBASE='assets/art/';", "var ARTBASE='a/art/';")
FT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&display=swap">'
if F: rep(FT, '<style>' + ''.join("@font-face{font-family:'M PLUS Rounded 1c';font-weight:%d;font-display:swap;src:url(f/%s-%d.woff2) format('woff2')%s}" % (w, s, w, u) for w in (500, 800) for s, u in (('japanese', ''), ('latin', ';unicode-range:U+0020-007E,U+00A0-00FF,U+2018-201D,U+2026'))) + '</style>')
h = re.sub(r'<!--SW1225-->.*?<!--/SW1225-->', '', h, flags=re.S)
rep("requestAnimationFrame(frame);\n})();", "\n" + js + "\nrequestAnimationFrame(frame);\n})();")
h, n = re.subn(r'<title>[^<]*</title>', '<title>スタッフの人柄 試作1</title>\n<meta name="claude:search" content="ドット絵の英会話ゲームの試作。話している人を指でさわると、出身・年齢・性格・好きなものが短い窓で出る。3回目からは、顔と国を見て話す人をえらび、声で決める。人物はすべて作り話。">\n<script>/* 天気・中継へは つなぎに行かない */(function(){var f=window.fetch;window.fetch=function(u){if(/off\\.invalid/.test(String(u&&u.url||u)))return Promise.reject(new Error("off"));return f.apply(this,arguments)}})()</script>', h, count=1); assert n == 1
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
        for f in d.values(): shutil.copy(V + '/' + f, O + '/v/' + f)
for a in rd(H + '/assets.txt').split():
    d = O + '/a/' + a; os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy(G + '/tour/assets/' + a, d)
print(round(len(h.encode()) / 1e6, 2), 'MB', len(arts))
