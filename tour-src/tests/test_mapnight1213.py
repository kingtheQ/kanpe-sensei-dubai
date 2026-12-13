# -*- coding: utf-8 -*-
"""都市の地図の夜の色づけと天気の重ね絵(キング 2026-12-13 の追加2つ)。常設・ブラウザ不要。
python3 -I -B tour-src/tests/test_mapnight1213.py   (先に python3 tour-src/build.py をしておくこと)

(1) 夜: チップの時計と同じ都市・同じ時刻(TRIP.cityHour)を、場面と同じ時間帯の分け方(TOD.slotOf)で見る。
    夕(17〜20時)・夜(21〜4時)は、場面(崖)と同じ色(TOD.TINT)を地図の背景・雲・道にかける。朝・昼(5〜16時)は何もかけない。
    チェックモードで時間帯を選んでいれば、それに合わせる。
(2) 天気: チップと同じ天気。雨・雪のときだけ、場面と同じ色を半分の濃さで＋場面と同じつぶ(量は 0.6 倍)。晴れ・くもり・平年値は何もしない。
(3) 押せる: 色の四角とつぶの層は押せない(pointer-events:none)。色はスポット・札・2人の下。つぶの層は天気のチップの下。
(4) 場面の雨・雪は今までどおり(色・つぶ・描き方)。崖の夜の色も今までと同じ値。
(5) マーカーの位置(onemap_data.py)は変えていない。
見た目(実際の暗さ・つぶの見え方)と動き(アニメーション)は、ブラウザ・実機で未確認。"""
import os, re, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
bad = 0
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, ('' if ok else info))
    if not ok: bad += 1
def rd(p): return open(p, encoding='utf-8').read()
def node(js):
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60)
    if r.returncode: print(r.stderr[:800])
    return r.stdout.strip(), r.returncode
def J(js):
    out, rc = node(js)
    try: return json.loads(out.splitlines()[-1])
    except Exception: return None

wj, tj, oj, oc, trj, cj = (rd(os.path.join(SRC, f)) for f in ('weather.js', 'tod.js', 'onemap.js', 'onemap.css', 'trip.js', 'cliff.js'))

# ---------- (A) 出来上がったページ(地図のある14都市) ----------
PAGES = ['tour', 'tour/doha', 'tour/rovaniemi', 'tour/athens', 'tour/rome', 'tour/zurich', 'tour/frankfurt', 'tour/london', 'tour/lisbon',
         'tour/newyork', 'tour/honolulu', 'tour/sydney', 'tour/singapore', 'tour/bangkok']
for pg in PAGES:
    h = rd(os.path.join(ROOT, pg, 'index.html'))
    ok = all(s in h for s in ("'class':'om-tint'", "fd.id='omfx'", 'function wxFx()', 'function night()', 'cityHour:cityHour', 'TINT:TINT', 'mapLook:mapLook'))
    css = '#omfx{position:absolute;inset:0;z-index:2;pointer-events:none' in h and '#omap .om-tint,#omap .om-tint rect{pointer-events:none}' in h
    chk('[%s] 夜の色・天気の重ね絵が入っている(押せない層)' % pg, ok and css)

# ---------- (B) 重ねる順: 背景→雲→道→[色]→スポット→札→2人。つぶの層はチップの下 ----------
m = re.search(r"gRd=E\('g',\{'class':'om-roads'\},svg\),gTn=E\('g',\{'class':'om-tint'\},svg\),gSp=E\('g',\{'class':'om-spots'\},svg\),gLb=E\('g',\{'class':'om-lbls'\},svg\),gAct=", oj)
chk('色の四角は道の上・スポット/札/2人の下', bool(m))
zs = re.search(r'#omap\{[^}]*z-index:(\d+)', oc); zw = re.search(r'#omwx\{[^}]*z-index:(\d+)', oc); zf = re.search(r'#omfx\{[^}]*z-index:(\d+)', oc)
chk('つぶの層は地図の上・天気のチップの下(z-index 地図<つぶ<チップ)', zs and zw and zf and int(zs.group(1)) < int(zf.group(1)) < int(zw.group(1)),
    (zs and zs.group(1), zf and zf.group(1), zw and zw.group(1)))
chk('つぶの層は wxFx の後で天気のチップより前に置く(DOM の順)', oj.index("mapEl.appendChild(fd)") < oj.index("mapEl.appendChild(wx)"))

# ---------- (C) 時間帯と夜の色(tod.js) ----------
r = J(rd(os.path.join(SRC, 'tod.js')).replace('__TZ__', 'Europe/Athens').replace('var TOD=', 'var window={},TRIP={hourNow:function(){return 12}};var TOD=') +
      ";var o={};for(var h=0;h<24;h++)o[h]=TOD.slotOf(h);console.log(JSON.stringify({s:o,t:TOD.TINT}))")
chk('夜の色は場面(崖)の今までの値と同じ', r and r['t'] == {'e': 'rgba(60,30,70,.22)', 'n': 'rgba(8,18,56,.45)'}, r and r['t'])
if r:
    night = sorted(int(h) for h, s in r['s'].items() if s in ('e', 'n'))
    chk('色がかかるのは 17〜4時(夕 17〜20・夜 21〜4)、5〜16時はかからない', night == list(range(0, 5)) + list(range(17, 24)), night)
chk('崖の夜の色は TOD.TINT から(値は同じ・無いときは今までの値)', "TOD.TINT&&TOD.TINT[TOD.now()==='e'?'e':'n']" in cj and "'rgba(60,30,70,.22)':'rgba(8,18,56,.45)'" in cj)

# ---------- (D) 都市の時(trip.js の cityHour): チップの時計と同じ都市 ----------
cc = re.search(r' function clockCode\(\)\{[^\n]*\n', trj).group(0); ch = re.search(r' function cityHour\(\)\{[^\n]*\n', trj).group(0)
tz = re.search(r' var TZ210=\{[^\n]*\};', trj).group(0); pgc = re.search(r' var PGCODE=\{[^\n]*\};', trj).group(0)
base = "function has(o,k){return Object.prototype.hasOwnProperty.call(o,k)}" + tz + pgc + cc + ch + \
       "var NOW=Date.UTC(2026,11,13,19,0,0);function now210(){return NOW}"
cases = [('athens', None, None, 21), ('rovaniemi', None, None, 21), ('newyork', None, None, 14), ('honolulu', None, None, 9),
         ('sydney', None, None, 6), ('tour', 'star', 'HND', 4), ('tour', 'star', 'NBO', 22), ('nowhere', None, None, -1)]
for page, tk, here, want in cases:
    js = base + "var PAGE=%s;function S(){return {tk:%s}}function exists(){return true}function here(){return %s}console.log(JSON.stringify(cityHour()))" % (
        json.dumps(page), json.dumps(tk), json.dumps(here or 'HND'))
    got = J(js)
    chk('都市の時 %s%s 19:00Z → %s' % (page, (' (いる所 %s)' % here) if here else '', want), got == want, got)

# ---------- (E) 天気の決まり(weather.js の mapLook): 雨・雪だけ・場面の色を半分の濃さ ----------
WXJS = wj + ";var window={};"
r = J(WXJS + """var o={};[['rain',{C:'rain',F:1,typ:0}],['rainH',{C:'rain',F:1.6,typ:0}],['snow',{C:'snow',F:.6,typ:0}],['cloudy',{C:'cloudy',F:1,typ:0}],
 ['clear',{C:'clear',F:1,typ:0}],['typ',{C:'rain',F:1,typ:1}],['none',null],['old',{C:'snow',F:1,typ:0,old:1}]].forEach(function(c){o[c[0]]=WX.mapLook(c[1])});
 o.T=WX.TINT;o.kinds=[0,2,3,45,51,61,63,65,71,75,80,85,95].map(function(c){return WX.kind(c)});console.log(JSON.stringify(o))""")
if r:
    chk('雨: 場面と同じ色 #7d91a9・半分の濃さ・multiply', r['rain'] == {'k': 'rain', 'f': 0.6, 'c': '#7d91a9', 'a': 0.275, 'b': 'multiply'}, r['rain'])
    chk('強い雨はつぶが多い(場面の強さ 1.6 × 0.6)', r['rainH'] and abs(r['rainH']['f'] - 0.96) < 1e-9, r['rainH'])
    chk('雪: 場面と同じ色 #eaf1ff・半分の濃さ', r['snow'] == {'k': 'snow', 'f': 0.36, 'c': '#eaf1ff', 'a': 0.08, 'b': 'normal'}, r['snow'])
    chk('くもり・晴れ・平年値・取れない は何もしない', r['cloudy'] is None and r['clear'] is None and r['typ'] is None and r['none'] is None)
    chk('少し古い実況(6時間以内)でも雪は出す(場面と同じ)', r['old'] and r['old']['k'] == 'snow')
    chk('場面の色は今までどおり', r['T'] == {'cloudy': ['#aeb4be', .42, 'multiply'], 'rain': ['#7d91a9', .55, 'multiply'], 'snow': ['#eaf1ff', .16, 'normal']}, r['T'])
    chk('天気コードの分け方は場面と同じ(WX.kind)', r['kinds'] == ['clear', 'cloudy', 'cloudy', 'cloudy', 'rain', 'rain', 'rain', 'rain', 'snow', 'snow', 'rain', 'snow', 'rain'], r['kinds'])

# ---------- (F) つぶの描き方(場面と共通の drawParts) ----------
r = J(WXJS + """function C(){var c={n:0,cols:{},clearRect:function(){},save:function(){},beginPath:function(){},rect:function(){},clip:function(){},restore:function(){},fillRect:function(){this.n++;this.cols[this.fillStyle.split(',').slice(0,3).join(',')]=1}};return c}
 var o={};
 var a=C(),ps=WX.seed('rain',1,240,150),L=ps.reduce(function(s,p){return s+p.l},0);WX.drawParts(a,240,150,ps,'rain',.016,[[0,0,1,1]]);var n1=a.n;a.n=0;WX.drawParts(a,240,150,ps,'rain',.016,[[0,0,1,1]]);
 o.rain={want:L,f1:n1,f2:a.n,cols:Object.keys(a.cols)};
 var b=C(),ps2=WX.seed('snow',1,240,150);WX.drawParts(b,240,150,ps2,'snow',.016,[[0,0,1,1]]);o.snow={want:ps2.length,n:b.n,cols:Object.keys(b.cols)};
 var c=C(),ps3=WX.seed('snow',1,240,150);WX.drawParts(c,240,150,ps3,'snow',.016,[[0,0,1,1]],WX.MAP.pal);o.msnow={want:ps3.length*2,n:c.n,cols:Object.keys(c.cols)};
 var d=C(),ps4=WX.seed('rain',.6,240,430);WX.drawParts(d,240,430,ps4,'rain',.016,[[0,0,1,1]],WX.MAP.pal);o.mrain={n:ps4.length,cols:Object.keys(d.cols)};
 console.log(JSON.stringify(o))""")
if r:
    chk('場面の雨: どのつぶも雨の線で描く(2コマ続けても)', r['rain']['f1'] == r['rain']['want'] == r['rain']['f2'], r['rain'])
    chk('場面の雨・雪の色は今までどおり', r['rain']['cols'] == ['rgba(225,238,255'] and r['snow']['cols'] == ['rgba(255,255,255'] and r['snow']['n'] == r['snow']['want'], (r['rain'], r['snow']))
    chk('地図の雪: 白いつぶ＋影(明るい地図でも見える)', r['msnow']['n'] == r['msnow']['want'] and sorted(r['msnow']['cols']) == ['rgba(255,255,255', 'rgba(40,58,92'], r['msnow'])
    chk('地図の雨: 青い線(明るい地図でも見える)', r['mrain']['cols'] == ['rgba(52,96,160'] and 8 <= r['mrain']['n'] <= 320, r['mrain'])
chk('場面の重ね絵は今までの描き方を使う(draw → drawParts の場面の色)', 'function draw(dt){drawParts(ov.ctx,ov.cv.width,ov.cv.height,parts,pk,dt,cur.rects)}' in wj)

# ---------- (G) 地図の中の動き(onemap.js の slotNow/night/wxFx を、作りものの地図で動かす) ----------
seg = oj[oj.index(' function slotNow()'):oj.index(' /* ---------- 移動')]
FAKE = """
function El(){this.a={};this.hidden=false;this.width=0;this.height=0;this.clientWidth=360;this.clientHeight=640;this.offsetParent={};
 var cl={};this.classList={contains:function(c){return !!cl[c]},add:function(c){cl[c]=1},remove:function(c){delete cl[c]}}}
El.prototype.setAttribute=function(k,v){this.a[k]=String(v)};El.prototype.getAttribute=function(k){return this.a[k]};El.prototype.removeAttribute=function(k){delete this.a[k]};
El.prototype.getContext=function(){return {clearRect:function(){},save:function(){},beginPath:function(){},rect:function(){},clip:function(){},restore:function(){},fillRect:function(){}}};
var window={matchMedia:function(){return {matches:false}}},matchMedia=window.matchMedia,document={hidden:false},RAF=0;
function requestAnimationFrame(f){RAF++;return RAF}function cancelAnimationFrame(){}
var mapEl=new El();mapEl.classList.add('om');
var st={nt:new El(),wt:new El(),fx:new El(),fc:new El(),wxr:null};
var HOUR=12,FORCE=null;var TRIP={cityHour:function(){return HOUR}};
""" + rd(os.path.join(SRC, 'tod.js')).replace('__TZ__', 'Europe/Athens') + ";TOD.forced=function(){return FORCE};" + wj + seg + """
var o={};
function nt(h,f){HOUR=h;FORCE=f||null;night();return [mapEl.getAttribute('data-night'),st.nt.getAttribute('fill')]}
o.h22=nt(22);o.h3=nt(3);o.h19=nt(19);o.h9=nt(9);o.h16=nt(16);o.h17=nt(17);o.h5=nt(5);o.h4=nt(4);o.force=nt(9,'n');o.forceD=nt(22,'d');o.none=nt(-1);
function wx(r){st.wxr=r;wxFx();return {wx:mapEl.getAttribute('data-wx'),fill:st.wt.getAttribute('fill'),style:st.wt.getAttribute('style')||'',hidden:st.fx.hidden,k:fx.k,raf:!!fx.raf}}
o.rain=wx({C:'rain',F:1,typ:0});o.snow=wx({C:'snow',F:1,typ:0});o.clear=wx({C:'clear',F:1,typ:0});o.cloudy=wx({C:'cloudy',F:1,typ:0});o.typ=wx({C:'snow',F:1,typ:1});
mapEl.classList.remove('om');o.offmap=wx({C:'rain',F:1,typ:0});mapEl.classList.add('om');
console.log(JSON.stringify(o))"""
r = J(FAKE)
if r:
    N, E = 'rgba(8,18,56,.45)', 'rgba(60,30,70,.22)'
    chk('地図: 22時・3時・4時は夜の色', r['h22'] == ['n', N] and r['h3'] == ['n', N] and r['h4'] == ['n', N], (r['h22'], r['h3'], r['h4']))
    chk('地図: 17時・19時は夕の色(場面の夕と同じ)', r['h17'] == ['e', E] and r['h19'] == ['e', E], (r['h17'], r['h19']))
    chk('地図: 5時・9時・16時は色なし', r['h5'] == ['', 'none'] and r['h9'] == ['', 'none'] and r['h16'] == ['', 'none'], (r['h5'], r['h9'], r['h16']))
    chk('地図: チェックモードで選んだ時間帯に合わせる(夜を選ぶ→夜・昼を選ぶ→色なし)', r['force'] == ['n', N] and r['forceD'] == ['', 'none'], (r['force'], r['forceD']))
    chk('地図: 時刻が分からないときは色なし', r['none'] == ['', 'none'], r['none'])
    chk('地図: 雨 → 雨の色(半分の濃さ)・つぶの層が出て動く', r['rain']['wx'] == 'rain' and r['rain']['fill'] == '#7d91a9' and 'opacity:0.275' in r['rain']['style']
        and 'multiply' in r['rain']['style'] and r['rain']['hidden'] is False and r['rain']['k'] == 'rain' and r['rain']['raf'], r['rain'])
    chk('地図: 雪 → 雪の色・つぶ', r['snow']['wx'] == 'snow' and r['snow']['fill'] == '#eaf1ff' and r['snow']['hidden'] is False and r['snow']['k'] == 'snow', r['snow'])
    for k in ('clear', 'cloudy', 'typ'):
        chk('地図: %s → 何も重ねない(つぶの層は隠す)' % k, r[k]['wx'] == '' and r[k]['fill'] == 'none' and r[k]['style'] == '' and r[k]['hidden'] is True and r[k]['k'] is None, r[k])
    chk('地図が出ていないとき(場面の画面)は、つぶの層を隠す', r['offmap']['hidden'] is True, r['offmap'])
chk('時計(15秒ごと)のたびに夜の色を見直す', re.search(r"w\.setAttribute\('data-until',u\);night\(\)\}", oj) is not None)
chk('地図を組み直したとき・場面から戻ったときも、夜の色と天気を当て直す', "else{night();wxFx()}" in oj)
chk('地図を隠すときは、つぶを止めて層も隠す', "if(st.fx)st.fx.hidden=true;fxStop();" in oj)
chk('動きを減らす設定(prefers-reduced-motion)では、つぶを止めて1枚だけ描く', "if(rm){fxStop();if(fxSize())fxDraw(0)}" in oj)

# ---------- (H) マーカーの位置は変えない ----------
r2 = subprocess.run(['git', '-C', ROOT, 'diff', '--quiet', 'HEAD', '--', 'tour-src/onemap_data.py'])
chk('マーカーの位置(onemap_data.py)は変えていない', r2.returncode == 0)
chk('マーカー・札の置き方は変えていない(placeAll/standCands に夜・天気の処理なし)', 'night(' not in oj[oj.index(' function placeAll'):oj.index(' function stand(')])

print('\n%s (%d NG)' % ('ALL OK' if not bad else 'NG あり', bad))
sys.exit(1 if bad else 0)
