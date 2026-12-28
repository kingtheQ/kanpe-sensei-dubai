# -*- coding: utf-8 -*-
"""ホテルの夜の作り直し(ロヴァニエミ・キング 2026-12-15)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_rvnnight.py  (画面も撮る: 末尾に shots)
見るもの: ロビーの会話のあとに ▶オーロラ/▶部屋 が出る(英文だけ)/オーロラの無作為3段階(暗い空・ちょろっと・全開)/部屋ルートのルルの誘い/戻って寝る前の会話が3通り/
          オーロラの色(鮮やかなエメラルドで、時間で色が変わる)/部屋の絵(本編のホテルの背景に別素材を重ねる・ベッドにキングとルルがいる)/寝る前の会話は無音/保存データに何も書かない。
  --part a: ▶の選択・外のオーロラ3段階・部屋ルート・色(1〜5。既定)。b: ベッドの絵・結果と窓の一致・WebGL なし・真夜中をまたぐ夜(6〜8)。ab=両方
    2026-12-28: 1本で約390〜410秒かかり、時間切れ(420秒)のすぐ手前だった。b は test_rvnnight_b.py に分けた(測る中身は同じ。CI では2本とも回る)
確認できないこと: 実機の速さ・音・指の感触・マイク(寝る前の会話はマイクを使わない)。"""
import os, re, sys, json, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import drive
from harness import serve
from playwright.sync_api import sync_playwright
from PIL import Image
SHOTS = os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'rvn-night-shots') if 'shots' in sys.argv[1:] else None
PART = sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv else 'a'
assert PART in ('a', 'b', 'ab'), PART
bad = []; NUM = {}
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
JA = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')

# ---------------- ソース ----------------
rj = rd('tour-src/rvnnight.js'); rbody = rj.split('*/', 1)[1]
rcode = re.sub(r'/\*.*?\*/', '', rbody, flags=re.S)
chk('rvnnight.js は保存・進行・マイクに触れない(localStorage・save・storeSave・finishScene・TRIP・SpeechRecognition・通信なし)',
    not re.search(r'localStorage|sessionStorage|indexedDB|storeSave|finishScene|\bsave\.|TRIP\.|SpeechRecognition|fetch\(|XMLHttpRequest', rcode))
strs = re.findall(r"'((?:[^'\\\n]|\\.)*)'", rcode)
chk('画面に出る文字列に日本語がない(英語だけ)', not any(JA.search(s) for s in strs), [s for s in strs if JA.search(s)])
pages = ['tour/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html'))]
have = [p for p in pages if 'window.__rvnNight={' in rd(p)]
chk('新しい夜の流れが入るのはロヴァニエミのページだけ(横展開なし)', have == ['tour/rovaniemi/index.html'], have)
aj = rd('tour-src/aurora.js')
chk('aurora.js の入口は rvnnight に渡す(なければ今までの "Look." → オーロラ)', "window.__rvnNight.run(S,k)" in aj and "lead(function(){if(!open(k))return})" in aj)
chk('オーロラは3段階(1=光0・2=ちょろっと・3=全開)', "LVL={1:{amp:0," in aj and "2:{amp:.6," in aj and "3:{amp:1,g:1,c:1,cyc:CYCLE}" in aj)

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
# 旅の時計(trip.js の now210 = Date.now()+__CLK210)を、開いたときのロヴァニエミの時刻 M(0時からの分)に合わせる。
# 合わせないと、テストの途中で都市の真夜中(日本の朝7時・夏は6時)をまたいだとき、ゲームは正しく「The day is over.」→夢→次の日へ進み、「地図へ戻る」の確認だけが落ちる(2026-12-28 の main の CI)。
# またいだときの流れは、下の「8. 真夜中をまたぐ夜」でいつも確かめる
def clock(m): return ("(function(){var o={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Helsinki',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(x){o[x.type]=+x.value});"
                      "window.__CLK210=(%d-(o.hour*60+o.minute))*60000})();" % m)
SNAP = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"

HOLD = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []
def shot(pg, name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + '.png'))
PNG1 = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360f8cfc0f01f0005000201a52a0f400000000049454e44ae426082')

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def openp(q='', init='', vp=(390, 780), room_png=False, at=18 * 60):   # at=開いたときの都市の時刻(分)
        ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=1); ctx.add_init_script(INIT + clock(at) + init); pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERR.append(str(e)[:200])); pg.on('console', lambda m: ERR.append('console:'+m.text[:160]) if m.type=='error' and 'Failed to load resource' not in m.text else None)
        if room_png:   # 差し替え画を置いたつもり(1x1のPNG)
            pg.route(re.compile(r'.*rovaniemi-hotel-(room|bed)-v1\.png.*'), lambda r: r.fulfill(status=200, content_type='image/png', body=PNG1))
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/rovaniemi/index.html?mr=0&fr=quiet%s' % (BASE, q)); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(700)
        return ctx, pg
    def to_menu(pg):
        """10日目の朝の1枚を閉じ、ホテルの夜に入り、ロビーの会話を最後まで遊ぶ。▶選択(#rn .mn)が出たら止まる"""
        o = pg.evaluate(OV); assert o and 'DAY 10' in o, o
        pg.evaluate("()=>document.querySelector('.trip-ov').click()"); pg.wait_for_timeout(500)
        pg.evaluate("()=>{var b=document.querySelector('.trip-ask .trip-opt[data-k=stay]');if(b)b.click()}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>{window.__snd=[];var g=window.__ambGo;window.__ambGo=function(k){window.__snd.push(k);if(g)g(k)}}")
        pg.evaluate("()=>{__T.setMode('stay')}"); pg.wait_for_timeout(200)
        pg.evaluate("()=>document.querySelector('.node[data-id=\"rhotel\"]').click()"); pg.wait_for_timeout(1200)
        vid = pg.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        for i in range(600):
            if pg.evaluate("()=>!!document.querySelector('#rn .mn')"): return vid, True
            pg.evaluate("()=>{if(__T.G.view==='scene')[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.textContent.trim()==='◀'}).forEach(function(x){x.disabled=true})}")   # 運転手が「戻る」を押して場面から出てしまわないように(最後の語を押したあと声の判定を待つ間など)
            if pg.evaluate("()=>{var c=[].slice.call(document.querySelectorAll('.jcards .jcard')).filter(function(x){return x.offsetParent&&!x.disabled});if(c.length){c[0].click();return true}return false}"):   # 日本語の単語カード(1場面に1回)
                pg.wait_for_timeout(500); continue
            btns = pg.evaluate("()=>[].slice.call(document.querySelectorAll('button')).filter(function(x){return !x.disabled&&x.offsetParent}).map(function(x){return x.textContent.trim()})")
            if pg.evaluate("()=>__T.G.view") == 'scene' and set(btns) <= {'◀', 'せってい', '🔊', ''}:   # 相手が話している間(押せるのは戻る・設定だけ)は待つ。◀を押して場面から出てしまわない
                pg.wait_for_timeout(250); continue
            a = drive.step(pg); pg.wait_for_timeout(250)
            if os.environ.get('DBG'): print('STEP', i, a, pg.evaluate("()=>[__T.G.view,__T.G.phase,!!document.getElementById('rn'),!!document.getElementById('aur')]"))
        print('DIAG', pg.evaluate("()=>{try{var d=window.__aurora.due({pl:{id:'rhotel'},d:{}});window.__rvnNight.run({pl:{id:'rhotel'},d:{}},function(){});return [d,!!document.getElementById('rn')]}catch(e){return String(e)+(e.stack||'').slice(0,300)}}"))
        print('MENU NOT FOUND', ERR[-3:], pg.evaluate(drive.STATE), pg.evaluate("()=>({rn:!!document.getElementById('rn'),aur:!!document.getElementById('aur'),errs:window.__errs})"))
        return vid, False
    def tts(pg): return pg.evaluate("()=>window.__tts.slice()")
    def wait_stage(pg, stage, ms=15000):
        pg.wait_for_function("(s)=>{var i=window.__rvnNight.info();return i.on&&i.stage===s}", arg=stage, timeout=ms)
    def tap_through(pg, n):
        """寝る前の会話を、声が終わるのを待ちながらタップで進める。n行ぶん"""
        seen = []
        for _ in range(n + 2):
            pg.wait_for_timeout(1200)
            t = pg.evaluate("()=>{var e=document.querySelector('#rn .bx .tx');return e?e.textContent:null}")
            if t is None: break
            seen.append(t); pg.mouse.click(195, 300); pg.wait_for_timeout(250)
        return seen

    if 'a' in PART:
        # ===== 1. ▶の選択 =====
        ctx, pg = openp('', seed())
        vid, ok = to_menu(pg)
        chk('ロビーの会話(rvn_hotel1/2)を終えると ▶の選択が出る', ok and vid in ('rvn_hotel1', 'rvn_hotel2'), vid)
        m = pg.evaluate("""()=>{var rows=[].slice.call(document.querySelectorAll('#rn .mn .dq')),box=document.querySelectorAll('#rn .mn .dqbox');
          return {n:rows.length,boxes:box.length,txt:rows.map(function(b){return b.textContent}),sel:rows.map(function(b){return b.classList.contains('sel')}),q:document.querySelector('#rn .mq').textContent,
            bd:getComputedStyle(box[0]).borderStyle,cur:rows.map(function(b){return getComputedStyle(b.querySelector('.cur')).visibility})}}""")
        chk('選択肢は2つ(オーロラ・部屋)。1つの二重枠・最初は先頭が選択・▶は選んでいる行だけ', m['n'] == 2 and m['boxes'] == 1 and m['bd'] == 'double' and m['sel'] == [True, False] and m['cur'] == ['visible', 'hidden'], m)
        chk('選択肢は英文だけ(日本語なし)', m['txt'] == ['▶Go and see the aurora.', '▶Go to the room.'] and not JA.search(' '.join(m['txt'] + [m['q']])), m['txt'])
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(100)
        chk('キーの↓で選択が動く', pg.evaluate("()=>window.__rvnNight.info().sel") == 1)
        shot(pg, '01-menu')
        base_snap = pg.evaluate(HOLD)
        t_before = len(tts(pg))
        ctx.close()

        # ===== 2. オーロラへ(3段階それぞれ)→ 部屋 → 寝る前の会話 =====
        for L in (1, 2, 3):
            ctx, pg = openp('&rvnaur=%d' % L, seed())
            vid, ok = to_menu(pg); assert ok
            snap0 = pg.evaluate(HOLD)
            pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=aur]').click()")
            pg.wait_for_function("()=>window.__aurora.info().on", timeout=12000); pg.wait_for_timeout(1500)
            i0 = pg.evaluate("()=>window.__aurora.info()")
            chk('段階%d: ▶オーロラを選ぶと外のオーロラの場面が開く(level=%d)' % (L, L), i0['level'] == L and i0['mode'] == 'gl', i0)
            chk('段階%d: 選んだ1文だけが読み上げられる("Go and see the aurora.")' % L, 'Go and see the aurora.' in tts(pg) and 'Go to the room.' not in tts(pg), tts(pg)[-3:])
            g = pg.evaluate("""()=>{var k=document.querySelector('#aur .kl .k'),l=document.querySelector('#aur .kl .l');return {k:!!k&&k.naturalWidth>0,l:!!l&&l.naturalWidth>0,cls:document.getElementById('aur').className}}""")
            chk('段階%d: 外にキングとルルが立っている' % L, g['k'] and g['l'], g)
            pg.wait_for_timeout(800)
            # 段階を進めて、いちばん光る(最盛期)ところの画面を撮って色を測る
            pg.evaluate("()=>{var s=window.__aurora._st();s.p=.55;s.T=40}"); pg.wait_for_timeout(1200)
            shot(pg, '02-outside-level%d-peak' % L)
            p = '/tmp/rvn246_L%d.png' % L; pg.screenshot(path=p); im = Image.open(p).convert('RGB'); W, H = im.size
            px = [im.getpixel((x, y)) for x in range(0, W, 3) for y in range(0, int(H * .75), 3)]
            bright = [c for c in px if max(c) > 70]; greeny = [c for c in bright if c[1] > c[0] * 1.25 and c[1] > c[2] * 1.05 and c[1] > 90]
            mx = max((c[1] for c in px), default=0)
            NUM['L%d' % L] = {'bright': len(bright), 'green': len(greeny), 'maxG': mx}
            if L == 1: NUM['L1b'] = len(bright)
            if L == 1:
                chk('段階1: 暗い空で何も起こらない(明るい緑の画素がほぼない)', len(greeny) < 5, NUM['L1'])
            elif L == 2:
                chk('段階2: ちょろっと出る(うっすら光るが、全開よりずっと少ない)', len(bright) > 200 and len(bright) < NUM['L3b'] / 3 if 'L3b' in NUM else len(bright) > 200, NUM['L2'])
            else:
                chk('段階3: 全開(鮮やかな緑が画面の広い範囲に出る)', len(greeny) > NUM.get('L2', {}).get('green', 0) * 2 and mx > 150, NUM['L3'])
            pg.click('#aurX'); pg.wait_for_function("()=>window.__rvnNight.info().on&&window.__rvnNight.info().stage==='bed'", timeout=8000); pg.wait_for_timeout(600)
            hs = pg.evaluate(HOLD)
            chk('段階%d: オーロラのあと、部屋に戻ってベッドの場面になる(夜の1枚はまだ)' % L, pg.evaluate(OV) is None and pg.evaluate("()=>!!document.querySelector('#rn .sc canvas')"))
            chk('段階%d: ここまで保存データは1文字も変わらない' % L, hs == snap0)
            shot(pg, '03-bed-level%d' % L)
            seen = tap_through(pg, len(rj and [0] * 5))
            want = [t for _, t in json.loads(pg.evaluate("()=>JSON.stringify(window.__rvnNight.LINES[%d])" % L))]
            chk('段階%d: 寝る前の会話はその段階の台詞(5行・英語だけ)' % L, seen == want and not any(JA.search(t) for t in seen), seen)
            chk('段階%d: 寝る前の会話は無音(声を出さない。文字だけ)' % L, not any(t in tts(pg) for t in want), [t for t in want if t in tts(pg)])
            chk('段階%d: 夜の1枚のルルの一言が見えた量に合う' % L, pg.evaluate("()=>window.__rvnNightLine") == json.loads(pg.evaluate("()=>JSON.stringify(window.__rvnNight.NIGHT)"))[str(L)], pg.evaluate("()=>window.__rvnNightLine"))
            pg.wait_for_timeout(2500)
            for _ in range(40):   # もとの流れ(212の「上達したね」の一言などの旅の1枚)を閉じながら、地図へ戻るのを待つ
                if pg.evaluate("()=>!document.getElementById('rn')&&__T.G.view==='map'"): break
                pg.evaluate("()=>{var o=document.querySelector('.sr-ov,.trip-ov');if(o){var b=o.querySelector('button');if(b)b.click();else o.click()}}"); pg.wait_for_timeout(400)
            chk('段階%d: 会話のあと暗転して、もとの流れ(地図)へ戻る' % L, pg.evaluate("()=>!document.getElementById('rn')&&__T.G.view==='map'"), pg.evaluate("()=>({rn:!!document.getElementById('rn'),v:__T.G.view,ov:(document.querySelector('.trip-ov')||{}).innerText})"))
            ctx.close()
        chk('段階の見え方(明るい画素)が 1 < 2 < 3 の順に増え、2は3の三分の一より少ない', NUM['L1']['bright'] < NUM['L2']['bright'] < NUM['L3']['bright'] and NUM['L2']['bright'] < NUM['L3']['bright'] / 3, NUM)
        # 部屋のベッドの絵: ルルが左のベッド・キングが右のベッドにいる(寝顔=頭が見える)。窓の見え方は見えた量どおり

        # ===== 3. 部屋へ → ルルが誘う → 外 → 戻る =====
        ctx, pg = openp('&rvnaur=3', seed()); vid, ok = to_menu(pg); assert ok
        pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=room]').click()"); wait_stage(pg, 'room', 8000); pg.wait_for_timeout(1300)
        t = pg.evaluate("()=>document.querySelector('#rn .bx .tx').textContent"); nmx = pg.evaluate("()=>document.querySelector('#rn .bx .nm').textContent")
        chk('▶部屋を選ぶと部屋の場面。ルルが「Look at the window! Let\'s go see the aurora!」と言う', t == "Look at the window! Let's go see the aurora!" and nmx == 'LULU' and "Look at the window! Let's go see the aurora!" in tts(pg), (t, nmx))
        chk('部屋の場面は本編のホテルの背景の上に、キングとルルが立っている(絵 #rn .sc canvas・人物の画素がある)', pg.evaluate("""()=>{var c=document.querySelector('#rn .sc canvas');if(!c)return false;var g=c.getContext('2d'),a=g.getImageData(620-68,928-248,137,248).data,b=g.getImageData(480-69,928-184,138,184).data,n=0,m=0;for(var i=0;i<a.length;i+=4)if(a[i+3]>0&&a[i]<40&&a[i+1]<40&&a[i+2]<40)n++;for(i=0;i<b.length;i+=4)if(b[i]<60&&b[i+1]>150&&b[i+2]>130)m++;return n>300&&m>300}"""))
        shot(pg, '04-room-look')
        pg.wait_for_timeout(1500); pg.mouse.click(195, 300)
        pg.wait_for_function("()=>window.__aurora.info().on", timeout=10000)
        chk('ルルの誘いのあと、外のオーロラの場面へ', pg.evaluate("()=>window.__aurora.info().level") == 3)
        pg.evaluate("()=>{window.__aurora._st().speed=40}")
        pg.wait_for_function("()=>window.__rvnNight.info().on&&window.__rvnNight.info().stage==='bed'", timeout=15000)
        chk('オーロラが自然に終わると、部屋に戻ってベッドの場面へ(部屋ルートも同じ)', True)
        ctx.close()

        # ===== 4. 無作為(三分の一ずつ) =====
        ctx, pg = openp('', seed())
        cnt = pg.evaluate("()=>{var c={1:0,2:0,3:0};for(var i=0;i<3000;i++)c[window.__rvnNight.pick()]++;return c}")
        chk('見えた量の抽選は3段階とも出る(3000回で各 800〜1200)', all(800 <= cnt[str(k)] <= 1200 for k in (1, 2, 3)), cnt)
        u = pg.evaluate("()=>[1,2,3].map(function(l){var u=window.__aurora._uni(.6,l);return [u.S,u.G,u.C]})")
        chk('光の強さは 1=0 < 2 < 3=1(最盛期)', u[0][0] == 0 and 0 < u[1][0] < u[2][0] == 1 and u[1][2] == 0 and u[2][2] > 0, u)
        ctx.close()

        # ===== 5. オーロラの色: 鮮やかなエメラルドで、時間で色が変わる =====
        ctx, pg = openp('', seed(), vp=(390, 780)); vid, ok = to_menu(pg); assert ok
        pg.evaluate("()=>window.__aurora.close&&0"); pg.evaluate("()=>document.getElementById('rn').remove()")
        pg.evaluate("()=>window.__aurora.open(null,{level:3})"); pg.wait_for_timeout(1500)
        def meas(T):
            pg.evaluate("(T)=>{var s=window.__aurora._st();s.p=.55;s.T=T}", T); pg.wait_for_timeout(700)
            p = '/tmp/rvn246_col.png'; pg.screenshot(path=p); im = Image.open(p).convert('RGB'); W, H = im.size
            px = [im.getpixel((x, y)) for x in range(0, W, 3) for y in range(0, int(H * .75), 3)]
            br = [c for c in px if max(c) > 90]; n = max(1, len(br))
            emer = [c for c in br if c[1] > 130 and c[0] < 110 and c[1] > c[2] * 1.15]
            mag = [c for c in br if c[0] > c[1] * 1.05 and c[2] > c[1] * 1.05]
            return {'bright': len(br), 'emerald': len(emer), 'magenta': len(mag), 'r': sum(c[0] for c in br) / n, 'g': sum(c[1] for c in br) / n, 'b': sum(c[2] for c in br) / n}
        a = meas(30); b = meas(42); c3 = meas(54); NUM['colA'] = a; NUM['colB'] = b; NUM['colC'] = c3
        chk('全開の色は鮮やかなエメラルドグリーンが主(緑が赤・青より強く、エメラルドの画素が多い)', a['emerald'] > 150 and a['g'] > a['r'] * 1.3 and a['g'] > a['b'] * 1.1, a)
        chk('時間がたつと色合いが変わる(赤・青の割合かピンクの画素数が動く)', max(abs(x['magenta'] - y['magenta']) for x, y in ((a, b), (b, c3), (a, c3))) > 100 or max(abs(x['r'] / x['g'] - y['r'] / y['g']) for x, y in ((a, b), (b, c3), (a, c3))) > .03, (a, b, c3))
        shot(pg, '05-color-A'); ctx.close()

    if 'b' in PART:
        # ===== 6. ベッドの絵: 本編のホテルの背景そのもの+別素材。キングとルルがいる。窓は見えた量どおり =====
        def bed_shot(L):
            ctx, pg = openp('&rvnaur=%d' % L, seed()); vid, ok = to_menu(pg); assert ok
            pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=aur]').click()"); pg.wait_for_function("()=>window.__aurora.info().on", timeout=12000); pg.wait_for_timeout(1200)
            pg.click('#aurX'); pg.wait_for_function("()=>window.__rvnNight.info().on&&window.__rvnNight.info().stage==='bed'", timeout=8000); pg.wait_for_timeout(1300)
            px = pg.evaluate("""()=>{var c=document.querySelector('#rn .sc canvas'),g=c.getContext('2d');function cnt(x,y,w,h,f){var a=g.getImageData(x,y,w,h).data,n=0;for(var i=0;i<a.length;i+=4)if(f(a[i],a[i+1],a[i+2]))n++;return n}
              return {size:[c.width,c.height],rs:getComputedStyle(c).imageRendering,
               lulu:cnt(441,632,138,108,function(r,gg,b){return gg>170&&b>150&&r<90}),king:cnt(667,600,137,150,function(r,gg,b){return r<50&&gg<50&&b<50}),kface:cnt(667,600,137,150,function(r,gg,b){return r>160&&gg>90&&b<120}),
               win:cnt(0,0,1536,352,function(r,gg,b){return gg>150&&r<140&&b<170&&gg>b}),blank:cnt(196,752,372,90,function(r,gg,b){return b>120&&r<90}),blank2:cnt(656,752,364,90,function(r,gg,b){return b>120&&r<90})}}""")
            ctx.close(); return px
        BP = {L: bed_shot(L) for L in (1, 2, 3)}
        chk('ベッドの絵: 1536×960 を最近傍で出す(ぼかさない)', BP[3]['size'] == [1536, 960] and BP[3]['rs'] == 'pixelated', BP[3])
        chk('ベッドの絵: ルル(左のベッド)の頭が見える・キング(右のベッド)の頭(帽子と顔)が見える', all(BP[L]['lulu'] > 500 and BP[L]['king'] > 400 and BP[L]['kface'] > 200 for L in (1, 2, 3)), BP)
        chk('ベッドの絵: 毛布が2台のベッドそれぞれにかかっている', all(BP[L]['blank'] > 5000 and BP[L]['blank2'] > 5000 for L in (1, 2, 3)), BP)
        chk('ベッドの絵: 窓のオーロラは見えた量どおり(1=ほぼ無し・2=うすい・3=濃い。緑の画素 1 < 2 < 3)', BP[1]['win'] < 300 and BP[1]['win'] < BP[2]['win'] < BP[3]['win'], [BP[L]['win'] for L in (1, 2, 3)])
        ctx, pg = openp('&rvnaur=2', seed()); vid, ok = to_menu(pg); assert ok
        pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=room]').click()"); wait_stage(pg, 'room', 8000); pg.wait_for_timeout(900)
        chk('コード描画の古い部屋(160×90 のドット)は出さない(#rn canvas.rb も画像 img.ri も無い)', not pg.evaluate("()=>!!document.querySelector('#rn canvas.rb, #rn img.ri')") and pg.evaluate("()=>!!document.querySelector('#rn .sc canvas')"))
        ctx.close()

        # ===== 6. 結果(星だけ/少し/よく見える)と、窓の絵・台詞が必ず一致する(2026-12-16 キング実機: 「星だけ」と言うのに窓にオーロラが見えた) =====
        EMER = "(function(c,h){var g=c.getContext('2d'),W=c.width,H=Math.round(c.height*h),d=g.getImageData(0,0,W,H).data,n=0;for(var i=0;i<d.length;i+=4){var r=d[i],gg=d[i+1],b=d[i+2];if(gg>170&&r<150&&gg>b*1.3&&gg>r*1.6)n++}return n})"
        WIN = {1: None, 2: 'rovaniemi-hotel-aurora-1-strip.png', 3: 'rovaniemi-hotel-aurora-3-strip.png'}   # 結果→窓に出す別素材(1=なし・2=うすい・3=濃い)
        WANT = {1: "Look at the window! So many stars! Let's go outside!", 2: "Look at the window! I see a little green light! Let's go see it!", 3: "Look at the window! Let's go see the aurora!"}
        EM = {}
        for L in (1, 2, 3):
            ctx, pg = openp('&rvnaur=%d' % L, seed()); vid, ok = to_menu(pg); assert ok
            lobby = pg.evaluate("()=>(%s)(document.getElementById('sceneA'),352/960)" % EMER)
            chk('段階%d: ロビーの会話(結果が決まる前・台詞は「星だけ/運しだい」)の窓にオーロラは出ない(緑の画素 %d)' % (L, lobby), lobby == 0, lobby)
            tbl = json.loads(pg.evaluate("()=>JSON.stringify({w:[1,2,3].map(window.__rvnNight.winStrip),l:window.__rvnNight.WINDOW_LINES})"))
            chk('段階%d: 窓の表(winStrip)と誘いの台詞の表が期待どおり' % L, tbl['w'] == [WIN[1], WIN[2], WIN[3]] and {int(k): v for k, v in tbl['l'].items()} == WANT, tbl)
            pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=room]').click()"); wait_stage(pg, 'room', 8000); pg.wait_for_timeout(1400)
            w = pg.evaluate("()=>window.__rvnNight.info().win"); t = pg.evaluate("()=>document.querySelector('#rn .bx .tx').textContent")
            chk('段階%d: 部屋の窓の素材が結果どおり(%s)' % (L, WIN[L]), w and w['mode'] == 'room' and w['level'] == L and w['strip'] == WIN[L], w)
            chk('段階%d: 部屋のルルの台詞が結果と合う' % L, t == WANT[L] and WANT[L] in tts(pg), t)
            room_em = pg.evaluate("()=>(%s)(document.querySelector('#rn .sc canvas'),352/960)" % EMER)
            EM[('room', L)] = room_em
            pg.mouse.click(195, 300)
            pg.wait_for_function("()=>window.__aurora.info().on", timeout=10000)
            chk('段階%d: 外のオーロラの段階も同じ結果(level=%d)' % (L, L), pg.evaluate("()=>window.__aurora.info().level") == L)
            pg.evaluate("()=>{window.__aurora._st().speed=40}")
            wait_stage(pg, 'bed', 15000); pg.wait_for_timeout(1400)
            w = pg.evaluate("()=>window.__rvnNight.info().win"); bed_em = pg.evaluate("()=>(%s)(document.querySelector('#rn .sc canvas'),352/960)" % EMER)
            EM[('bed', L)] = bed_em
            chk('段階%d: ベッドの窓の素材が結果どおり(%s)・部屋と同じ' % (L, WIN[L]), w and w['mode'] == 'bed' and w['level'] == L and w['strip'] == WIN[L], w)
            seen = tap_through(pg, 5)
            chk('段階%d: ベッドの会話が結果と合う(%s)' % (L, seen[0] if seen else None), seen and seen == [t for _, t in json.loads(pg.evaluate("()=>JSON.stringify(window.__rvnNight.LINES[%d])" % L))], seen)
            ctx.close()
        chk('星だけ(1): 部屋の窓にもベッドの窓にも緑の画素がない', EM[('room', 1)] == 0 and EM[('bed', 1)] == 0, EM)
        chk('少し(2)と濃い(3): 窓に緑がある。濃いほうが多い(部屋・ベッドとも 1 < 2 < 3)',
            0 < EM[('room', 2)] < EM[('room', 3)] and 0 < EM[('bed', 2)] < EM[('bed', 3)], EM)
        chk('部屋とベッドで同じ結果なら窓の見え方が同じ(緑の画素が±35%以内。雪・コマ送りの差だけ)',
            all(abs(EM[('room', L)] - EM[('bed', L)]) <= 0.35 * max(1, EM[('bed', L)]) for L in (2, 3)), EM)

        # ===== 7. WebGL なしでも流れる(静止画) =====
        ctx, pg = openp('&rvnaur=3', seed() + NOGL); vid, ok = to_menu(pg); assert ok
        pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=aur]').click()"); pg.wait_for_function("()=>window.__aurora.info().on", timeout=12000); pg.wait_for_timeout(1200)
        chk('WebGL なし: 静止画のオーロラが開き、タップで終わって部屋へ', pg.evaluate("()=>window.__aurora.info().mode") == 'fb')
        pg.mouse.click(195, 400); pg.wait_for_function("()=>window.__rvnNight.info().on&&window.__rvnNight.info().stage==='bed'", timeout=8000)
        ctx.close()

        # ===== 8. 真夜中をまたぐ夜: 会話の間に都市の日付が変わったら、その日が終わり → 夢 → 次の日の朝 → 地図(止まらない) =====
        ctx, pg = openp('&rvnaur=2', seed(), at=23 * 60 + 40); vid, ok = to_menu(pg); assert ok
        pg.evaluate("()=>document.querySelector('#rn .dq[data-rn=aur]').click()"); pg.wait_for_function("()=>window.__aurora.info().on", timeout=12000); pg.wait_for_timeout(1200)
        pg.click('#aurX'); wait_stage(pg, 'bed', 8000); pg.wait_for_timeout(600)
        pg.evaluate("()=>{window.__CLK210+=3600000}")   # 23:40 → 0:40(次の日)
        tap_through(pg, 5); pg.wait_for_timeout(2500)
        cards = []; dream = []; back = False
        for _ in range(400):
            x = pg.evaluate("()=>{var o=document.querySelector('.trip-ov');return {v:__T.G.view,p:__T.G.phase,s:__T.G.scene&&__T.G.scene.vid,ti:__T.G.ti,o:o?o.innerText.replace(/\\s+/g,' ').trim():null,sr:!!document.querySelector('.sr-ov')}}")
            if x['o'] and (not cards or cards[-1] != x['o']): cards.append(x['o'])
            if x['s'] == 'dream_1' and x['ti'] not in dream: dream.append(x['ti'])
            if x['o'] and 'DAY 11' in x['o']: back = x['v'] == 'map'; break
            if x['sr']: pg.evaluate("()=>document.querySelector('.sr-ov').click()")
            elif x['o'] or (x['s'] == 'dream_1' and x['p'] in ('cue', 'retry', 'opts')): drive.step(pg)   # 相手が話している間は待つ(設定や◀を押して場面を止めてしまわない)
            pg.wait_for_timeout(400)
        order = [next((i for i, c in enumerate(cards) if w in c), -1) for w in ('The day is over.', 'Good night, King.', 'We saw a little green light.', 'A letter from Athens.', 'DAY 11')]
        chk('真夜中をまたぐと、その日が終わり → 夜の1枚(見えた量どおり) → 次の都市の手紙 → 次の日の朝 の順に出る', min(order) >= 0 and order == sorted(order), [c[:40] for c in cards])
        chk('真夜中をまたいだ夜の夢は、最後の台詞まで進む', dream and max(dream) >= 1, dream)
        chk('夢のあと、地図へ戻って次の日(DAY 11)の朝になる(止まらない)', back, cards[-1:] )
        tr = pg.evaluate("()=>{var s=TRIP.state();return {days:s.days.length,td:s.td}}")
        chk('真夜中をまたいだ日は、記録に1日ぶんだけ入る', tr == {'days': 1, 'td': 11}, tr)
        ctx.close()
    chk('ページのエラーなし', not ERR, ERR[:3])
print('NUM', json.dumps(NUM)); print('FAILED:' if bad else 'ALL OK', bad)
sys.exit(1 if bad else 0)
