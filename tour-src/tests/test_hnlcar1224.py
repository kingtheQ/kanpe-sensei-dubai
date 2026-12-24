# -*- coding: utf-8 -*-
"""2026-12-24 ホノルル「レンタカーの車を止める・チェックインをロビーへ・ドライブの小場面」の恒常テスト(ヘッドレス)。
使い方: python3 -I -B tour-src/tests/test_hnlcar1224.py [写真を置くフォルダ]   (渡さなければ、390px幅の写真を1枚にまとめて SHEET64 で出す)
キングの依頼(判定基準):
  C 車: レンタカーの2場面と車寄せで、車は左(中心 x=330・幅560・タイヤの下 y=905)に止まったまま。横に1pxも動かない。上下は1〜2px。会話中は極めて遅く・マイク中は止まる。係・キング・ルルに重ならない
  H ホテル: チェックインとフロントの再訪はロビーの絵。フロントの人はカウンターの向こうで1人だけ。チェックアウトは前のまま。部屋の絵は残す
  D ドライブ: 車に乗った二人だけ(立ったキング・ルルは出ない)・5往復・選択肢なし・単語バトルなし・英語だけ。最後まで遊んでも、見た回数・旅の進み・日付・お金に書かない。何度でも入れる
  E 入口: レンタカーの1回目は今までどおり係員。受け取ったあとは ▶(係員 / ドライブ)。係員の再訪の会話は今までの順
  O ほかの都市: 動く絵(mot)の種類と数は変わらない・新しい動き idle はホノルルの絵だけ
実機(Android)の見え方・声は、ここでは分からない(未確認)。"""
import base64, hashlib, io, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'audit1223'))
from hnl_shots import serve, ROOT, INIT, START, page, sync_playwright
import hnl_shots
from play import INIT as PLAYINIT
from PIL import Image
hnl_shots.EXPOSE = hnl_shots.EXPOSE.replace("window.__T={", "window.__T={save:function(){return save},enter:function(i){showMap();enterPlace(i)},map:function(){showMap()},", 1)
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
bad = []; SH = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
A = os.path.join(ROOT, 'tour/assets/art/'); art = rd('tour-src/art.js'); hn = rd('tour/honolulu/index.html')
line = lambda k: re.search(r'^ART\.%s=(\{.*\});$' % k, art, re.M).group(1)
CAR = "{k:'idle',img:'honolulu-rental-car.png',x:330,w:560,h:183,by:905,amp:2,per:1.4}"
# ---------- ブラウザなし ----------
chk('C1 車の設定: 中心330・幅560(x=50〜610)・タイヤの下905・上下2px以内', CAR in line('hbrent') and CAR in line('hbrentpick') and CAR in line('hbpark') and Image.open(A + 'honolulu-rental-car.png').size == (560, 183))
chk('C2 横切る車(k:car)を使う絵はもうない', not re.search(r"mot:\[[^\n]*k:'car'", art) and '"k": "car"' not in art)
chk('H1 チェックアウト(hbfront)の表は前のまま', line('hbfront') == "{bg:'honolulu-hotel-front-bit.png',mode:'wide',dep:{clerk:{idle:'h_out',x:900,top:455,clip:645,zs:{h_out:1.25}},lulu:{n:'hall-lulu-back',x:388,by:905},king:{n:'hall-king-back',x:548,by:905},npcS:{h_out:'o-front-woman-blonde-suit'},bubble:{x:900,y:373}}}")
chk('H2 部屋の絵は残っていて、部屋の場面(海への約束)が使う', os.path.exists(A + 'honolulu-hotel-v3.png') and '"hnl_ev_sea": "honhotel"' in hn)
im = Image.open(A + 'honolulu-rental-car-kinglulu.png')
chk('D1 同梱の絵は届いたまま(1120×378)・等比(幅700×高さ236)', im.size == (1120, 378) and hashlib.sha256(open(A + 'honolulu-rental-car-kinglulu.png', 'rb').read()).hexdigest() == 'f851b1a4fae70dc4a655ea007c0984fa1ad481503bb8edaad607f3a777df7e9a' and abs(700 / 1120 - 236 / 378) < .001)
def holes(f):   # 車の輪郭の内側に閉じこめられた透明の画素数(外側の余白から塗りつぶして届かない所)
    a = Image.open(A + f).convert('RGBA').getchannel('A'); w, h = a.size; p = a.load()
    st = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    st = [q for q in st if p[q] < 128]; seen = set(st)
    while st:
        x, y = st.pop()
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= q[0] < w and 0 <= q[1] < h and q not in seen and p[q] < 128: seen.add(q); st.append(q)
    return sum(1 for y in range(h) for x in range(w) if p[x, y] < 128) - len(seen)
sha = lambda f: hashlib.sha256(open(A + f, 'rb').read()).hexdigest()
n = [holes('honolulu-rental-car.png'), holes('honolulu-rental-car-kinglulu.png')]
chk('C6 車2枚: 内側に囲まれた透明の穴は0個(白い車体が透けない)', n == [0, 0], n)
chk('D1b 空の車の絵も届いたまま', sha('honolulu-rental-car.png') == '121f3ddb112af352ad43b42c638b31e002f340bcc60dd73c738cf3e8fdf8e329')
chk('S1 看板の背景: 受け取り=「RENTAL CAR」の絵・返却=「RENTAL CAR RETURN」の絵(どちらも絵の中の文字なので中身を固定)', sha('honolulu-rental-pickup-bit.png') == '2e2b648abeba1faa0a30defc849c9433f95c7cf00ba03596b4fa36cbcaab8f79' and sha('honolulu-rental-bit.png') == 'fc04eaa0352c5dc1a23e5298eedf57edac616a6606fe95eea331b70bb5750a3d'
    and "bg:'honolulu-rental-pickup-bit.png'" in line('hbrentpick') and "bg:'honolulu-rental-bit.png'" in line('hbrent'))
DLG = json.loads(re.search(r'var TOURDLG=(\{.*\});\n', hn).group(1)); d = DLG['hnl_rv_drive']; ln = d['lines']
chk('D2 台本: 5往復・選択肢なし・単語バトルなし・ルルとキングだけ・英文に日本語なし', len(ln) == 10 and [('n' in x) for x in ln] == [True, False] * 5 and d['words'] == [] and d['who'] == 'Lulu' and d['sp'] == 'lulu' and not any(x.get('o') or x.get('opts') or x.get('cx') for x in ln)
    and not any(re.search(r'[぀-ヿ一-鿿0-9]', x.get('n') or x.get('y')) for x in ln))
chk('H3 チェックインの説明はロビー(部屋・ラナイの説明ではない)', 'ロビー' in DLG['hnl_hotel1']['intro'] and 'ラナイ' not in DLG['hnl_hotel1']['intro'] and '部屋' not in DLG['hnl_hotel1']['intro'])
trip = rd('tour-src/trip.js'); po = json.load(open(os.path.join(ROOT, 'tour-src/play_order.json'), encoding='utf-8'))
chk('D3 必須の進行に入らない(trip.js・地図の丸・必須の順番に無い)', 'hnl_rv_drive' not in trip and 'hnl_rv_drive' in po['isolated'] and 'hnl_rv_drive' not in [v for v, _ in po['chain']] and "'hnl_rv_drive'" not in rd('tour-src/onemap_data.py'))
MOT = re.findall(r'^ART\.(\w+)=\{bg:\'([^\']+)\'[^\n]*?mot:(\[.*?\])[,}]', art, re.M)
idle = [k for k, b, m in MOT if "k:'idle'" in m]
chk('O1 止まった車の揺れ(idle)を使う絵は、ホノルルの4つだけ', sorted(idle) == ['hbdrive', 'hbpark', 'hbrent', 'hbrentpick'], idle)
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'sydney', 'singapore', 'bangkok']
chk('O2 ドライブの入口(drive1224.js)と台本はホノルルのページだけ', 'DRIVE1224.init();' in hn and not any('DRIVE1224=' in h or '"hnl_rv_drive"' in h for h in (rd('tour/%sindex.html' % (p + '/' if p else '')) for p in PAGES)))
# ---------- ブラウザ ----------
REC = ("window.__D=[];(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i){try{var n=(i&&i.src||'').split('/').pop();if(n&&this.canvas.id==='sceneA'){var a=arguments,L=a.length,"
       "r=L===3?[a[1],a[2],i.naturalWidth,i.naturalHeight]:L===5?[a[1],a[2],a[3],a[4]]:[a[5],a[6],a[7],a[8]];window.__D.push([n].concat(r))}}catch(e){}return o.apply(this,arguments)}})();")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
def shot(pg, name):
    b = pg.screenshot(); SH.append((name, Image.open(io.BytesIO(b)).convert('RGB')))
    if OUT: open(os.path.join(OUT, name + '.png'), 'wb').write(b)
def draws(pg, ms=1600):
    pg.evaluate('()=>{__D=[]}'); pg.wait_for_timeout(ms); return pg.evaluate('()=>__D')
GO = "()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"
WHO = re.compile(r'(^|[-@])(king|lulu|front|h_|clerk|officer|suit)')   # 部品の名前のはじまりだけ(honolulu の lulu・parking の king に当てない)
def box(ds, pat):
    q = [x for x in ds if re.search(pat, x[0])]
    return (min(x[1] for x in q), max(x[1] + x[3] for x in q)) if q else None
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    pg = page(br, base, init=INIT + REC)
    # ---- C 車 ----
    for v, nm, npc in (('hnl_x_arr_rental', '1-rental', 'o-front-officer-blue'), ('hnl_x_dep_rental_return', '2-return', 'w-front-man-dashiki'), ('hnl_hotel_parking', '3-parking', 'w-front-man-suit-1')):
        pg.evaluate("()=>{__T.G.phase='idle'}"); pg.evaluate(START, v); pg.wait_for_timeout(900)
        ds = draws(pg, 3000); c = [x for x in ds if x[0] == 'honolulu-rental-car.png']; xs = {x[1] for x in c}; ys = sorted({x[2] + x[4] for x in c})
        chk('C3 %s: 車は横に動かない(x=50)・タイヤの下は 903〜905 の間だけ' % v, xs == {50} and ys and ys[0] >= 903 and ys[-1] == 905 and 2 <= len(ys) <= 3 and all(x[3:] == [560, 183] for x in c), (xs, ys, len(c)))
        pg.evaluate(GO); pg.wait_for_timeout(300); pg.evaluate("()=>{__T.G.scene.artT0=-100;__T.spk(__T.G.scene.d.sp)}"); pg.wait_for_timeout(300); shot(pg, nm)
        ds = draws(pg, 400); n = box(ds, npc); lu = box(ds, 'lulu-back'); kg = box(ds, 'king-back')
        chk('C4 %s: 車(x=50〜610)は係・キングに重ならない' % v, n and kg and n[0] > 610 and kg[0] > 610, dict(npc=n, king=kg, lulu=lu))
        print('     ルルの絵の左端と車の先(610)の差 px:', lu and lu[0] - 610)
        pg.evaluate("()=>{__T.G.phase='cue'}"); pg.wait_for_timeout(1500); p1 = pg.evaluate('()=>__T.G.scene.mot1223.p'); pg.wait_for_timeout(1000); p2 = pg.evaluate('()=>__T.G.scene.mot1223.p')
        pg.evaluate("()=>{__T.G.phase='listen'}"); pg.wait_for_timeout(1500); ys = {x[2] for x in draws(pg, 1200) if x[0] == 'honolulu-rental-car.png'}
        chk('C5 %s: 会話中は約0.1倍の速さ・マイク中は止まる' % v, .05 < p2 - p1 < .2 and len(ys) == 1, (round(p2 - p1, 3), ys))
    RV = ['hnl_x_arr_rental', 'hnl_rv_rent_beach', 'hnl_rv_rent_gas', 'hnl_rv_rent_shuttle', 'hnl_x_dep_rental_return', 'hnl_rv_ret_early', 'hnl_rv_ret_helper', 'hnl_rv_ret_thanks']
    got = pg.evaluate("(vs)=>vs.map(function(v){return __T.ART[__T.artIdFor({vid:v,d:__T.DLG[v]})].bg})", RV)
    chk('S2 受け取りと再訪は「RENTAL CAR」・返却と再訪は「RENTAL CAR RETURN」', got == ['honolulu-rental-pickup-bit.png'] * 4 + ['honolulu-rental-bit.png'] * 4, got)
    # ---- H ホテル ----
    for v, nm, me, other in (('hnl_hotel1', '4-checkin', 'n150h114-h_front', 'o-front-woman-blonde-suit'), ('hnl_rv_hotel_towel', '4b-towel', 'n150h114-h_front', 'o-front-woman-blonde-suit'), ('hnl_hotel_checkout', '4c-checkout', 'o-front-woman-blonde-suit', 'n150h114-h_front')):
        pg.evaluate("()=>{__T.G.phase='idle'}"); pg.evaluate(START, v); pg.wait_for_timeout(900); pg.evaluate(GO); pg.wait_for_timeout(300); pg.evaluate("()=>{__T.G.scene.artT0=-100;__T.spk(__T.G.scene.d.sp)}"); pg.wait_for_timeout(300); shot(pg, nm)
        ds = draws(pg, 500); names = {x[0] for x in ds}; b = box(ds, me); bt = max([x[2] + x[4] for x in ds if me in x[0]] or [0])
        chk('H4 %s: 背景はロビー・フロントは %s だけ・カウンターの向こう(下端645・中心900)' % (v, me), 'honolulu-hotel-front-bit.png' in names and me + '.png' in names and other + '.png' not in names and abs(sum(b) / 2 - 900) <= 1 and abs(bt - 645) <= 1, (sorted(names), b, bt))
    r = pg.evaluate("()=>Object.keys(__T.DLG).filter(function(v){return __T.artIdFor({vid:v,d:__T.DLG[v]})==='honhotel'})"); print('     部屋の絵を使う場面:', r)
    chk('H5 部屋の絵にフロントの人が立つ場面はない', pg.evaluate("(r)=>r.filter(function(v){return __T.DLG[v].sp==='h_front'})", r) == [], r)
    # ---- D ドライブの絵 ----
    pg.evaluate("()=>{__T.G.phase='idle'}"); pg.evaluate(START, 'hnl_rv_drive'); pg.wait_for_timeout(900); print('     ドライブに入って0.9秒の phase:', pg.evaluate('()=>__T.G.phase')); pg.evaluate("()=>{__T.G.phase='idle'}"); ds = draws(pg, 3000); names = {x[0] for x in ds}
    c = [x for x in ds if x[0] == 'honolulu-rental-car-kinglulu.png']; ys = sorted({x[2] + x[4] for x in c})
    chk('D4 車は中心430・幅700・タイヤの下905(上下2px以内)・横に動かない', c and {x[1] for x in c} == {80} and ys[0] >= 903 and ys[-1] == 905 and all(x[3:] == [700, 236] for x in c), ys)
    chk('D5 車の中の二人だけ(立ったキング・ルル・ほかの人は描かれない)', not [n for n in names if WHO.search(n) and n != 'honolulu-rental-car-kinglulu.png'], sorted(names))
    pg.evaluate(GO); pg.wait_for_timeout(700); pg.evaluate('()=>{__T.G.scene.artT0=-100}'); shot(pg, '5-drive')
    chk('C・H・D JSエラー0・絵の例外0', not pg.errs and pg.evaluate("()=>((window.__ARTERR||{}).n||0)+(window.__ARTERR1222||0)") == 0, pg.errs[:3]); pg.context.close()
    # ---- E 入口と D 最後まで遊ぶ ----
    pg = page(br, base, init=PLAYINIT + "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    ST = "()=>{var S=__T.G.scene;return {view:__T.G.view,vid:S&&S.vid,hub:!!(S&&S.hub),rows:[].map.call(document.querySelectorAll('.dq'),function(b){return b.textContent.replace('▶','').trim()})}}"
    def enter():
        pg.evaluate("()=>{__T.G.evCont=null;__T.enter('hnrental')}"); pg.wait_for_timeout(500); return pg.evaluate(ST)
    def pick(t):
        pg.evaluate("(t)=>{var b=[].filter.call(document.querySelectorAll('.dq'),function(b){return b.textContent.indexOf(t)>=0})[0];b.click()}", t); pg.wait_for_timeout(500); return pg.evaluate(ST)
    pg.evaluate("()=>{__T.save().seen={}}"); s = enter(); chk('E1 1回目は ▶ を出さず、すぐ係員の場面(車の受け取り)', s['vid'] == 'hnl_x_arr_rental' and not s['hub'], s)
    pg.evaluate("()=>{__T.save().seen={hnl_x_arr_rental:1}}"); s = enter(); chk('E2 受け取ったあとは ▶ Talk to the staff / Go for a drive', s['hub'] and s['rows'][0].startswith('Talk to the staff') and s['rows'][1] == 'Go for a drive' and len(s['rows']) == 3, s)
    pg.wait_for_timeout(700); shot(pg, '6-menu')
    s = pick('Talk to the staff'); chk('E3 係員を選ぶと、今までの再訪の会話(台本の順)', s['vid'] == 'hnl_rv_rent_beach', s)
    pg.evaluate("()=>{var q=__T.save().seen;['beach','gas','shuttle'].forEach(function(k){q['hnl_rv_rent_'+k]=1})}"); enter(); s = pick('Talk to the staff'); chk('E4 再訪を見終わったら、いつもの係員の場面', s['vid'] == 'hnl_x_arr_rental', s)
    SNAP = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return {ls:o,save:JSON.parse(JSON.stringify(__T.save()))}}"
    AUTO = """async ()=>{var T=__T,o={cues:[],bat:0,t:0},t0=performance.now();for(var i=0;i<2400;i++){await new Promise(function(r){setTimeout(r,50)});var b=document.querySelector('.btn.go');if(b&&b.offsetParent&&!b.disabled)b.click();
      var c=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ').trim();if(c&&o.cues.indexOf(c)<0)o.cues.push(c);if(document.querySelector('.jcard')||/^(word|battle)/.test(T.G.phase||''))o.bat++;
      var a=document.querySelector('.cmdw .opt, .ck-opt');if(a&&a.offsetParent)a.click();if(T.G.view!=='scene'){o.end=T.G.view;break}}o.t=Math.round((performance.now()-t0)/1000);return o}"""
    pg.evaluate("()=>{__T.map()}"); before = pg.evaluate(SNAP); runs = []
    for i in range(2):
        s = enter(); s = pick('Go for a drive'); a = s['vid']; o = pg.evaluate(AUTO); runs.append((a, o))
    after = pg.evaluate(SNAP)
    chk('D6 ドライブは何度でも入れて、キングの5つの文を発音して、地図へ戻る(選択のカード・単語バトルなし)', all(a == 'hnl_rv_drive' and o.get('end') == 'map' and len(o['cues']) == 5 and o['bat'] == 0 for a, o in runs), runs)
    b, a = before['save'], after['save']; diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)); ld = sorted(k for k in set(after['ls']) | set(before['ls']) if after['ls'].get(k) != before['ls'].get(k))
    print('     ドライブ2回の前後で変わったもの: セーブの中', diff, {k: (b.get(k), a.get(k)) for k in diff}, '/ 端末の記録', ld)
    # go=「GO!を1度押した場所」の印・gr=ルルのほめ言葉の順番。どの会話の場面でも付く(進み具合ではない)
    chk('D7 見た回数・旅・日付・お金・カールの数えに書かない', not [k for k in diff if k not in ('go', 'gr', 'weak', 'help')] and a['seen'] == b['seen'], diff)
    s = enter(); chk('D8 そのあとも ▶ はそのまま(係員とドライブの両方が選べる)', s['hub'] and len(s['rows']) == 3, s)
    chk('E JSエラー0', not pg.errs, pg.errs[:3]); br.close()
if not OUT and SH:
    cols = 4; w, h = SH[0][1].size; n = len(SH); sh = Image.new('RGB', (cols * (w + 6), ((n + cols - 1) // cols) * (h + 6)), (20, 20, 30))
    for i, (k, q) in enumerate(SH): sh.paste(q, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    f = io.BytesIO(); sh.save(f, 'JPEG', quality=80); print('写真の順', [k for k, _ in SH]); print('SHEET64 hnlcar', base64.b64encode(f.getvalue()).decode())
print('NG %d %s' % (len(bad), bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
