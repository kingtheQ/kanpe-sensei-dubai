# -*- coding: utf-8 -*-
"""タスク179(ロヴァニエミ: オーロラの夜。指示書の「DAY 9」。タスク187で表の日がずれ、いまはスター10日目・oneworld 12日目)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_aurora179.py  (画面も撮る: 末尾に shots)
見るもの: その日の流れから場面に入れる／タップで段階が進む／✕と自然終了の両方で夜の1枚へ戻る／WebGL なしでも開く(静止画)／進行データに影響しない。
確認できないこと: 実機の速さ(ここの描画はGPUなしのソフトウェア描画)・実機の音・指の感触。"""
import os, re, sys, json, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import drive
from harness import serve
from playwright.sync_api import sync_playwright
SHOTS = os.path.join(ROOT, 'docs', 'pm', 'deliverables', '179-shots') if 'shots' in sys.argv[1:] else None
bad = []; NUM = {}
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
norm = lambda s: re.sub(r'\s+', '', re.sub(r'//[^\n]*', '', s))

# ---------------- ソース ----------------
aj = rd('tour-src/aurora.js'); body = aj.split('*/', 1)[1]
code = re.sub(r'/\*.*?\*/', '', body, flags=re.S)
chk('aurora.js は保存・進行・マイクに触れない(localStorage・save・storeSave・finishScene・worldMark・SpeechRecognition なし)',
    not re.search(r'localStorage|sessionStorage|indexedDB|storeSave|finishScene|worldMark|\bsave\.|SpeechRecognition|fetch\(|XMLHttpRequest', code))
trip_calls = sorted(set(re.findall(r'TRIP\.(\w+)', code)))
chk('aurora.js が TRIP で呼ぶのは読むだけの4つ(state・rowOf・dayDone・stayOn=210)', trip_calls == ['dayDone', 'rowOf', 'state', 'stayOn'], trip_calls)
tj = rd('tour-src/trip.js'); NL0 = 'We waited, and the lights came.'
chk('夜の1枚の一言は「見えた」側(星だけだった、とは言わない)', tj.count(NL0) == 2 and 'The sky was full of stars' not in tj)
chk('旅程は変えていない(スター10日目・oneworld12日目が rvn_night、まとまりは [rvn_hotel1, rvn_hotel2] のどちらか1本)',
    "[10,'RVN','city',2,'Lapland. Tonight we wait for the lights.',['rvn_night']]" in tj and "[12,'RVN','city',2,'Lapland. Tonight we wait for the lights.',['rvn_night']]" in tj and "rvn_night:[['rvn_hotel1','rvn_hotel2']]" in tj)
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html'))]
have = [p for p in pages if '__aurGate' in rd(p)]
chk('オーロラが入るのはロヴァニエミのページだけ(横展開なし)', have == ['tour/rovaniemi/index.html'], have)
proto = rd('tour-src/tests/fixtures/aurora-proto-v14.html')
pfs = re.search(r'const fs=`(.*?)`;', proto, re.S).group(1)
chk('台詞は場面の前の1行だけ("Look.")・場面の中に文字を出さない(✕だけ)', "var LINE='Look.'" in aj and len(re.findall(r"textContent=", code)) == 3, re.findall(r"textContent=('[^']*'|\w+)", code))

# ---------------- ブラウザ ----------------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={get G(){return G},get save(){return save},get MODE(){try{return MODE}catch(e){return null}},get PLACES(){try{return PLACES}catch(e){return []}},"
          "get MODES(){return MODES},PBY:PBY,setMode:function(m){setMode(m)},startVid:startVid,showMap:function(){showMap()},vv:function(p){return p.v||[]},"
          "lockedPlace:function(i){return lockedPlace(i)},snd:function(){try{return G.snd}catch(e){return null}}};")
INIT = r"""
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__tts=[];try{speechSynthesis.speak=function(u){window.__tts.push(u.text);setTimeout(function(){try{if(u.onstart)u.onstart({})}catch(e){}try{if(u.onend)u.onend({})}catch(e){}},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;
try{if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}catch(e){}
/* 時計の作り物: __fakeDt を入れると、1コマが その ms かかったことにする(重い端末のまね) */
(function(){var raf=window.requestAnimationFrame.bind(window),extra=0,lastReal=0;window.requestAnimationFrame=function(cb){return raf(function(ts){if(ts!==lastReal){if(window.__fakeDt&&lastReal)extra+=Math.max(0,window.__fakeDt-(ts-lastReal));lastReal=ts}cb(ts+extra)})}})();
"""
NOGL = "(function(){var g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){if(/webgl/.test(String(t)))return null;return g.apply(this,arguments)}})();"
STAR = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'), ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
def seed():   # スター編・9日目まで終えて、10日目の朝(ロヴァニエミ)。187 で表の日が1日ずれた(指示書179の「DAY 9」は、いまの DAY 10)
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 9, 'td': 10, 'ph': 'morning', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 3 else 0, 'l': 1 if i < 3 else 0} for i, (a, b) in enumerate(STAR)], 'days': [], 'cur': {'led': [], 'pick': []}}
    seen = dict((v, 1) for v in ['rvn_immig1', 'rvn_bag1', 'rvn_lobby1', 'rvn_wifi1', 'rvn_bus1', 'rvn_village1', 'rvn_post1', 'rvn_santa1', 'rvn_reindeer1'])
    return ("if(!localStorage.getItem('kanpe-trip-v1')){localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}"
            % (json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': seen, 'ticket': 'star'}))))
SNAP = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
NL = 'We waited, and the lights came.'   # 夜の1枚のルルの一言(trip.js の NIGHTLINE。オーロラを見せたので「星だけ」とは言わない)
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"
INFO = "()=>window.__aurora.info()"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []
def shot(pg, name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + '.png'))

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def openp(q='', init='', vp=(390, 780)):
        ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); ctx.add_init_script(INIT + init); pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERR.append(str(e)[:200]))
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/rovaniemi/index.html?mr=0&fr=quiet%s' % (BASE, q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(700)
        return ctx, pg
    def to_aurora(pg, gate=True):
        """オーロラの夜の朝の1枚を閉じ、地図でホテルの夜に入り、場面を最後まで遊ぶ。オーロラ(か "Look.")が出たら止まる。gate=False はオーロラなしの比較用(夜の1枚で止まる)"""
        o = pg.evaluate(OV); assert o and 'DAY 10' in o, o
        pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(500)
        # タスク210: 朝の1枚のあとに「まだ滞在する？」の選択が出る。滞在を選んで、その日を続ける
        pg.evaluate("()=>{var b=document.querySelector('.trip-ask .trip-opt[data-k=stay]');if(b)b.click()}"); pg.wait_for_timeout(400)
        if not gate: pg.evaluate("()=>{window.__aurGate=null}")
        pg.evaluate("()=>{window.__snd=[];var g=window.__ambGo;window.__ambGo=function(k){window.__snd.push(k);if(g)g(k)}}")
        pg.evaluate("()=>{__T.setMode('stay')}"); pg.wait_for_timeout(200)
        pg.evaluate("()=>document.querySelector('.node[data-id=\"rhotel\"]').click()"); pg.wait_for_timeout(1200)
        vid = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid"); log = []
        for i in range(400):
            s = pg.evaluate("()=>({aur:!!document.getElementById('aur'),msg:(document.getElementById('msgText')||{}).textContent,who:(document.getElementById('who')||{}).textContent,ov:!!document.querySelector('.trip-ov'),view:__T.G.view})")
            if s['aur'] or (s['msg'] == 'Look.' and s['who'] == 'LULU'): return vid, s, log
            if s['ov']: return vid, s, log
            if (not gate) and s['view'] == 'map' and len(log) > 3: return vid, s, log   # 210: オーロラなしの比較は、場面が終わって地図に戻ったところで止める(夜の1枚は来ない)
            a = drive.step(pg); log.append(a); pg.wait_for_timeout(140)
        return vid, None, log

    # ===== 1. ふつうのモード: オーロラの夜の朝 → ホテルの夜 → "Look." → オーロラ → タップで段階 → 夜の1枚 =====
    ctx, pg = openp('', seed())
    fs5 = pg.evaluate("()=>window.__aurora._fs(5)")
    a = norm(pfs); b = norm(fs5.replace('for(int i=0;i<5;i++){v+=a*n(p);p*=2.03;a*=.55;}return v*1.;}', 'for(int i=0;i<5;i++){v+=a*n(p);p*=2.03;a*=.55;}return v;}'))
    chk('シェーダは試作v14から、2026-12-16(タスク251)でエメラルド寄りの色に作り直した(旧v14と同じではなくなった。色は test_rovaniemi_bit1215 と aurora 色の確認で守る)', a != b, (len(a), len(b)))
    vid, s, log = to_aurora(pg)
    chk('オーロラの夜(スター10日目): 地図の「ホテルの夜」から場面に入り、最後まで遊べる(場面は rvn_hotel1 か rvn_hotel2)', vid in ('rvn_hotel1', 'rvn_hotel2') and s is not None, (vid, s, log[-5:]))
    chk('場面のあと、夜の1枚の前に ルルの "Look." が出る(声も)', bool(s) and not s['ov'] and pg.evaluate("()=>window.__tts.indexOf('Look.')>=0||!!document.getElementById('aur')"), s)
    snap0 = pg.evaluate(SNAP)
    pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); pg.wait_for_timeout(1500)
    i0 = pg.evaluate(INFO); NUM['open'] = i0
    chk('オーロラの場面が全画面で開く(WebGL・段階0=出はじめ・夜の1枚はまだ)', i0['mode'] == 'gl' and i0['phase'] == 0 and pg.evaluate(OV) is None, i0)
    g = pg.evaluate("""()=>{var r=document.getElementById('aur').getBoundingClientRect(),k=document.querySelector('#aur .kl .k'),l=document.querySelector('#aur .kl .l'),x=document.getElementById('aurX').getBoundingClientRect();
      var kr=k.getBoundingClientRect(),lr=l.getBoundingClientRect();var tx=[].slice.call(document.querySelectorAll('#aur *')).map(function(e){return e.children.length?'':e.textContent}).join('');
      return {full:r.left===0&&r.top===0&&r.width===innerWidth&&r.height===innerHeight,kn:k.naturalWidth,ln:l.naturalWidth,ksrc:k.src.split('/').pop(),lsrc:l.src.split('/').pop(),lLeft:lr.right<=kr.left+1,kh:kr.height/innerHeight,feet:(innerHeight-kr.bottom)/innerHeight,
       xin:x.left>=0&&x.right<=innerWidth&&x.top>=0&&x.width>=44&&x.height>=44,text:tx,z:getComputedStyle(document.getElementById('aur')).zIndex,snd:__T.snd()}}""")
    chk('全画面・二人は既存の後ろ姿(ルルが左・キングが右)・雪の上(足もと 画面の下から11%)・✕は44px以上で画面内', g['full'] and g['kn'] > 0 and g['ln'] > 0 and g['ksrc'] == 'hall-king-back.png' and g['lsrc'] == 'hall-lulu-back.png' and g['lLeft'] and abs(g['feet'] - .11) < .01 and g['xin'], g)
    chk('場面の中の文字は ✕ だけ(台詞・説明・日本語なし)', g['text'] == '✕', g['text'])
    chk('音は新しい曲でなく、ロヴァニエミの静かな音(rvn)', pg.evaluate("()=>window.__snd[window.__snd.length-1]") == 'rvn', pg.evaluate("()=>window.__snd.slice(-3)"))
    px = i0['w'] * i0['h']; chk('描く画素は上限(90万)以内', px <= 900000 * 1.01, (i0['w'], i0['h'], px)); NUM['px390'] = (i0['w'], i0['h'], px)
    # 本当の時間で進む速さ(約105秒の一生)
    p1 = pg.evaluate(INFO)['p']; t1 = pg.evaluate("()=>performance.now()"); pg.wait_for_timeout(10000); p2 = pg.evaluate(INFO)['p']; t2 = pg.evaluate("()=>performance.now()")
    life = (t2 - t1) / 1000 / (p2 - p1) if p2 > p1 else 0; NUM['life_sec'] = round(life, 1)
    chk('一生の長さは約105秒(実測の進み方から。テスト機が混んでいると少し長く出る)', 100 <= life <= 116, round(life, 1))
    shot(pg, '01-appear')
    # タップで段階を進める
    seq = []
    for k in range(4):
        pg.mouse.click(195, 400); pg.wait_for_timeout(1750); i = pg.evaluate(INFO); seq.append((i['phase'], round(i['p'], 3)))
        shot(pg, '0%d-phase%d' % (k + 2, i['phase']))
    chk('タップで次の段階の頭へ進む(広がる→最盛期→消える→星空)', [x[0] for x in seq] == [1, 2, 3, 4] and all(abs(x[1] - y) < .03 for x, y in zip(seq, [.18, .48, .66, .92])), seq)
    chk('見ているあいだ・タップしても、保存データは1文字も変わらない', pg.evaluate(SNAP) == snap0)
    pg.mouse.click(195, 400); pg.wait_for_timeout(1500)
    n = pg.evaluate(OV); i = pg.evaluate(INFO)
    # タスク210(キング決定 2026-12-13): 日の区切りは都市の真夜中。場面を終えても夜の1枚は来ない(地図に戻り、その日が続く)
    chk('最後の星空でタップすると終わり、地図に戻る(210: 夜の1枚は都市の真夜中を過ぎてから)', (not i['on']) and i['last']['how'] == 'tap' and n is None and pg.evaluate("()=>__T.G.view") == 'map', (i, n))
    chk('終わったら音はオーロラの音でなく、場面・地図の音へもどる', pg.evaluate("()=>window.__snd[window.__snd.length-1]") in ('hotel', 'rvn', 'rvnmap', 'map'), pg.evaluate("()=>window.__snd.slice(-3)"))
    shot(pg, '06-night-card')
    end_a = json.loads(pg.evaluate(SNAP)); vid_a = vid
    pg.wait_for_timeout(600)
    m = pg.evaluate(OV); st = json.loads(pg.evaluate("()=>localStorage.getItem('kanpe-trip-v1')"))
    chk('オーロラのあとも日は進まない(210: DAY 10 のまま・その日が続く)', m is None and st['day'] == 10 and st['ph'] == 'day', (m, st['day'], st['td'], st['ph']))
    d2 = pg.evaluate("()=>[window.__aurora.due({pl:{id:'rhotel'},d:{}}),window.__aurora.due({pl:{id:'rvil'},d:{}})]")
    chk('ロヴァニエミにいる間はホテルの夜の場面のあとに出る・ほかの場所では出ない(210)', d2 == [True, False], d2)
    ctx.close()

    # ===== 2. 比較: オーロラなし(今までの流れ)と、保存データが同じになるか =====
    ctx, pg = openp('', seed()); vid2, s2, _ = to_aurora(pg, gate=False)
    pg.wait_for_function("()=>__T.G.view==='map'", timeout=6000); pg.wait_for_timeout(300)
    end_b = json.loads(pg.evaluate(SNAP))
    def strip(d):   # 場面がどちらの版か(乱数)と、その版の台詞の記録だけは回ごとに違うので、旅の骨組み(kanpe-trip-v1)で比べる
        o = json.loads(re.sub(r'rvn_hotel[12]', 'rvn_hotelN', d.get('kanpe-trip-v1', '{}')))
        if isinstance(o.get('c'), dict): o['c'] = dict((k, v) for k, v in o['c'].items() if k not in ('t0', 'lp'))   # 210: 滞在の時計(着いた時刻・最後に遊んだ時刻)は回ごとに違う
        return o
    chk('オーロラを見た回と、オーロラなしの回で、旅の記録(日・段階・区間・その日の記録)が同じ', strip(end_a) == strip(end_b), [(k, strip(end_a).get(k), strip(end_b).get(k)) for k in set(strip(end_a)) | set(strip(end_b)) if strip(end_a).get(k) != strip(end_b).get(k)])
    chk('保存のキーも増えていない', sorted(end_a.keys()) == sorted(end_b.keys()), sorted(set(end_a) ^ set(end_b)))
    ctx.close()

    # ===== 3. ✕ で抜ける =====
    ctx, pg = openp('', seed()); to_aurora(pg); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); pg.wait_for_timeout(900)
    pg.click('#aurX'); pg.wait_for_timeout(900); n = pg.evaluate(OV); i = pg.evaluate(INFO)
    chk('✕ で途中でも抜けて、地図へ(210)', (not i['on']) and i['last']['how'] == 'x' and n is None, (i, n))
    ctx.close()

    # ===== 4. 何もしないで最後まで(自然な終わり)。時間だけ早回し =====
    ctx, pg = openp('', seed()); to_aurora(pg); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000)
    pg.evaluate("()=>{window.__aurora._st().speed=35}"); ph = set()
    for k in range(60):
        i = pg.evaluate(INFO)
        if not i['on']: break
        ph.add(i['phase']); pg.wait_for_timeout(100)
    pg.wait_for_timeout(500); n = pg.evaluate(OV); i = pg.evaluate(INFO)
    chk('触らなくても 出はじめ→広がる→最盛期→消える→星空 を通って自然に終わり、夜の1枚へ', (not i['on']) and i['last']['how'] == 'end' and ph == {0, 1, 2, 3, 4} and n is None, (i, sorted(ph), n))
    ctx.close()

    # ===== 5. WebGL が使えない端末: 静止画で開く =====
    ctx, pg = openp('', seed() + NOGL); to_aurora(pg); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); pg.wait_for_timeout(1500)
    i = pg.evaluate(INFO)
    col = pg.evaluate("""()=>{var c=document.querySelector('#aur canvas'),g=c.getContext('2d'),w=c.width,h=c.height;function avg(y0,y1){var d=g.getImageData(0,Math.round(h*y0),w,Math.max(1,Math.round(h*(y1-y0)))).data,r=0,gg=0,b=0,n=d.length/4;for(var i=0;i<d.length;i+=4){r+=d[i];gg+=d[i+1];b+=d[i+2]}return [r/n,gg/n,b/n]}
      return {band:avg(.25,.45),low:avg(.55,.75),snow:avg(.85,.98),w:w,h:h}}""")
    okc = col['band'][1] > col['band'][0] * 1.3 and col['band'][1] > col['low'][1] * 2 and col['snow'][2] > col['low'][2]
    chk('WebGL なしでも場面が開く(静止画: 夜空＋薄い緑の帯＋雪原。二人と✕もある)', i['on'] and i['mode'] == 'fb' and i['why'] == 'nogl' and okc and pg.evaluate("()=>document.querySelector('#aur .kl .k').naturalWidth>0&&!!document.getElementById('aurX')"), (i['why'], col))
    NUM['fb_band_rgb'] = [round(x, 1) for x in col['band']]
    shot(pg, '07-fallback-still')
    pg.mouse.click(195, 400); pg.wait_for_timeout(1500); n = pg.evaluate(OV)
    chk('静止画はタップで終わり、地図へ(210)', n is None and not pg.evaluate(INFO)['on'], n)
    ctx.close()
    ctx, pg = openp('', seed() + NOGL); to_aurora(pg); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000)
    pg.evaluate("()=>{window.__aurora._st().speed=25}"); pg.wait_for_timeout(2600); n = pg.evaluate(OV); i = pg.evaluate(INFO)
    chk('静止画は触らなくても自然に終わり(20秒)、夜の1枚へ／✕でも抜けられる部品は同じ', (not i['on']) and i['last']['how'] == 'end' and n is None, (i, n))
    ctx.close()

    # ===== 6. チェックモード: 直行口・途中で WebGL が失われたとき・重い端末のまね =====
    ctx, pg = openp('&check=1&aurora=1'); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); pg.wait_for_timeout(1200)
    before = pg.evaluate(SNAP); i = pg.evaluate(INFO)
    chk('点検用の直行口 ?check=1&aurora=1 で開く', i['on'] and i['mode'] == 'gl', i)
    pg.evaluate("()=>{var g=window.__aurora._st().g.gl;g.getExtension('WEBGL_lose_context').loseContext()}"); pg.wait_for_timeout(900); i = pg.evaluate(INFO)
    chk('途中で WebGL が失われたら、その場で静止画に切りかわる(場面は開いたまま)', i['on'] and i['mode'] == 'fb' and i['why'] == 'lost', i)
    pg.click('#aurX'); pg.wait_for_timeout(700)
    chk('チェックモードでも保存データは変わらない', pg.evaluate(SNAP) == before and not pg.evaluate(INFO)['on'])
    ctx.close()
    ctx, pg = openp('&check=1&aurora=fb'); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); i = pg.evaluate(INFO)
    chk('点検用 ?check=1&aurora=fb で静止画のほうを開ける', i['mode'] == 'fb' and i['why'] == 'forced', i); ctx.close()
    ctx, pg = openp('&aurora=1'); pg.wait_for_timeout(1500)
    chk('ふつうのモードでは ?aurora=1 を打っても開かない(入口はオーロラの夜だけ)', not pg.evaluate(INFO)['on']); ctx.close()
    ctx, pg = openp('&check=1&aurora=1'); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000); pg.wait_for_timeout(600)
    i0 = pg.evaluate(INFO); pg.evaluate("()=>{window.__fakeDt=60}"); lv = []
    for k in range(40):
        pg.wait_for_timeout(250); i = pg.evaluate(INFO); lv.append((i['lv'], i['oct'], i['w'], i['h'], i['mode']))
        if i['lv'] >= 4: break
    pg.wait_for_timeout(1500); i = pg.evaluate(INFO)
    steps = []
    for x in lv:
        if not steps or steps[-1] != x: steps.append(x)
    chk('重い端末(1コマ60ms)では 解像度→反復の順に自動で軽くなる(4段まで。場面は動いたまま)', i['mode'] == 'gl' and i['lv'] == 4 and i['oct'] == 3 and i['w'] * i['h'] < i0['w'] * i0['h'] * .3, steps); NUM['levels'] = [(i0['lv'], i0['oct'], i0['w'], i0['h'])] + steps
    pg.evaluate("()=>{window.__fakeDt=260}")
    for k in range(60):
        pg.wait_for_timeout(250); i = pg.evaluate(INFO)
        if i['mode'] == 'fb': break
    chk('いちばん軽くしても遅すぎる(1コマ200ms超)ときは静止画にする', i['on'] and i['mode'] == 'fb' and i['why'] == 'slow', i); ctx.close()
    # チェックモードで rvn_hotel2 を最後まで: オーロラ → 地図へ(夜の1枚なし)
    ctx, pg = openp('&check=1'); pg.evaluate("()=>{var T=__T;T.startVid(T.PBY.rhotel,'rvn_hotel2',null)}"); pg.wait_for_timeout(600); ok = False
    for k in range(400):
        if pg.evaluate("()=>!!document.getElementById('aur')"): ok = True; break
        drive.step(pg); pg.wait_for_timeout(140)
    pg.wait_for_timeout(600); pg.click('#aurX'); pg.wait_for_timeout(900)
    chk('チェックモード: rvn_hotel2 を終えるとオーロラ → ✕ → 地図へもどる', ok and pg.evaluate("()=>__T.G.view") == 'map' and pg.evaluate(OV) is None, pg.evaluate("()=>__T.G.view")); ctx.close()

    # ===== 7. 小さい画面・横長の画面 =====
    for vp in [(375, 667), (320, 568), (1280, 720)]:
        ctx, pg = openp('&check=1&aurora=1', vp=vp); pg.wait_for_function("()=>window.__aurora.info().on", timeout=6000)
        pg.evaluate("()=>{var s=window.__aurora._st();s.speed=0;s.p=.57;s.T=59.85}"); pg.wait_for_timeout(700)
        r = pg.evaluate("""()=>{var k=document.querySelector('#aur .kl').getBoundingClientRect(),x=document.getElementById('aurX').getBoundingClientRect(),a=document.getElementById('aur').getBoundingClientRect(),i=window.__aurora.info();
          return {full:a.width===innerWidth&&a.height===innerHeight,kin:k.left>=0&&k.right<=innerWidth&&k.bottom<=innerHeight,xin:x.right<=innerWidth&&x.top>=0,apart:!(x.left<k.right&&x.bottom>k.top),w:i.w,h:i.h,mode:i.mode}}""")
        chk('画面 %dx%d: 全画面・二人と✕が画面内で重ならない' % vp, r['full'] and r['kin'] and r['xin'] and r['apart'] and r['mode'] == 'gl', r)
        shot(pg, '08-peak-%dx%d' % vp); ctx.close()
    br.close()
chk('ページのエラーなし', not ERR, ERR[:3])
print('NUM', json.dumps(NUM, ensure_ascii=False))
print('RESULT', 'NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
