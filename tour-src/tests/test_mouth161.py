# -*- coding: utf-8 -*-
"""タスク161(口の形 u-e・ルルの実演・テスト版)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_mouth161.py [スクショの出力先]
(1) 入口: 通常モードに CHECK も入口もない・チェックモードの tour/ だけに「口の形 u-e(合宿)」があり、他の都市ページ(ドーハ)にはない
(2) 素材: 4コマ(mouth-anim-1〜4.png)が tour/assets/art/mouth161/ にあり、同梱の素材と同じ
(3) 通し: ビフォー録音 → 口の実演(イ→途中→途中→ウ を声に合わせて) → "you" の口まね → 9語(you/put/a/cube/of/sugar/in/my/coffee) → アフター録音 → 聞き比べ(ビフォー→アフター自動再生・ボタン) → OK で地図
(4) 同期: 声(テストでは 0.9秒の音)が実際に鳴り始めてからコマ送りが始まり、各コマが音声の再生位置どおりの時刻に切りかわる。ブラウザの読み上げの経路(speaking)でも、鳴り始めから動く
(5) タップで再生し直せる(大きいパネル・小さいパネル)
(6) ビフォー/アフターは合否を見せない: 言い違えても ブザーも お手本も言い直しもなく先へ進み、声は録られる
(7) 禁止: ゲーム画面の文字に日本語の説明・数字・点数・合否が出ない(既存の「カンペ」ラベルを除く)
(8) 保存: localStorage は専用の記録(chk1:)の外が変わらない・声は IndexedDB の chk1:kanpe-mouth161-v1 にだけ置かれる・「専用の記録を消す」で消える
(9) タスク163: 161セッションの4画面(ビフォー録音／口の実演／単語練習／聞き比べ)すべてで、案内役が先生ルル(強化合宿・フォニックス画面の絵の複製)・背景が黒板の教室で、
    マッスルルルとジムの背景が出ない。161のあとに合宿(camp_demo1)へ入ると、マッスルルル・ジムの背景が従来どおり出る(巻き添えで消えていない)。元の絵(#phoView)は変わらない
マイク・実際の声・実機の音の遅れは確認できない(このテストの音声認識・マイク・声は偽物)。"""
import os, sys, re, io, json, math, struct, wave, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT as FAKE_INIT, ROOT
from playwright.sync_api import sync_playwright

SHOTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/m161'
os.makedirs(SHOTS, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,PREF:PREF,Snd:Snd,MTH:MTH,"
          "get GS(){return typeof GS!=='undefined'?GS:null},get MT(){return typeof MT!=='undefined'?MT:null},get AZV(){return typeof AZV!=='undefined'?AZV:null}};")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
def tone(ms=900, sr=22050):
    b = io.BytesIO(); w = wave.open(b, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(b''.join(struct.pack('<h', int(6000 * math.sin(2 * math.pi * 330 * i / sr))) for i in range(int(sr * ms / 1000)))); w.close()
    return b.getvalue()
WAV = tone()
WORDS = ['you', 'put', 'a', 'cube', 'of', 'sugar', 'in', 'my', 'coffee']
SENT = 'You put a cube of sugar in my coffee.'

SETUP = """
window.__perr=[];window.addEventListener('error',function(e){window.__perr.push(String(e.message))});
localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));
window.__trs=[];window.__texts=[];window.__jing=[];window.__wrong=0;
(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){
  var t=[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ');
  if(window.__wrong&&/sugar/.test(t))t='banana';   /* ビフォー/アフターで言い違えたとき */
  window.__trs.push(t);var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;
  if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},700)};
 FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
setInterval(function(){try{var s=document.getElementById('sceneView');if(s&&!s.hidden)window.__texts.push([s.innerText||'',(document.getElementById('panel')||{}).innerText||''].join('\\n'))}catch(e){}},80);
/* 声: Azure の声の経路を、テスト用の 0.9秒の音(/__you.wav)で鳴らす(実際の audio 要素の再生位置で同期を確かめるため) */
window.__fakeAz=function(){var A=__T.AZV;if(!A)return false;A.who=function(){return 'lulu'};A.voiceOf=function(){return {v:'en-US-Test',p:''}};A.enabled=function(){return true};
 A.get=function(vo,text){window.__said=(window.__said||[]);window.__said.push(text);return Promise.resolve({url:'/__you.wav?'+encodeURIComponent(text),src:'pre'})};A.note=function(){};return true};
/* ブラウザの読み上げの経路: speaking が 900ms 立つ偽物 */
window.__fakeNative=function(){var sp=false;try{Object.defineProperty(speechSynthesis,'speaking',{configurable:true,get:function(){return sp}})}catch(e){}
 speechSynthesis.speak=function(u){window.__said=(window.__said||[]);window.__said.push(u.text);setTimeout(function(){sp=true;window.__natStart=performance.now()},120);setTimeout(function(){sp=false;if(u.onend)u.onend({})},1020)}};
"""
def mk(br, vp=(390, 780)):
    ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}, permissions=['microphone'])
    ctx.add_init_script(FAKE_INIT); ctx.add_init_script(SETUP)
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())   # 外への通信は出さない
    ctx.route(re.compile(r'.*/__you\.wav.*'), lambda r: r.fulfill(status=200, body=WAV, headers={'Content-Type': 'audio/wav'}))
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked); p.on('pageerror', lambda e: print('PAGEERR', str(e)[:150])); return p
def open_mouth(p, base, native=False):
    p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    p.evaluate("()=>window.__fakeNative()" if native else "()=>window.__fakeAz()")
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    p.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return /口の形/.test(b.textContent)})[0].click()}"); p.wait_for_timeout(900)
def step(p): return p.evaluate("()=>__T.MT&&__T.MT.step")
def wait_step(p, s, sec=60): p.wait_for_function("(s)=>__T.MT&&__T.MT.step===s", arg=s, timeout=sec * 1000)
def wait_map(p, sec=120):
    for i in range(sec * 10):
        p.wait_for_timeout(100)
        if p.evaluate("()=>__T.G.view") == 'map': return True
    return False

# ---- タスク163: 舞台の確認(先生ルル＋黒板の教室 / マッスルルル・ジム背景なし) ----
STAGE163 = """()=>{
 var out={}, st=document.querySelector('#sceneView .stage'), sr=st.getBoundingClientRect();
 var t=document.getElementById('mtTch'), src=document.querySelector('#phoView .phostage > svg:not(#phoLips) .lulu');
 var tr=t&&t.getBoundingClientRect(), cs=t&&getComputedStyle(t);
 out.teacher=!!t&&!!t.closest('#gsLulu')&&tr.width>60&&tr.height>40&&cs.visibility==='visible'&&cs.display!=='none';
 out.same=!!t&&!!src&&t.querySelector('.lulu').innerHTML===src.innerHTML;   /* 先生ルルは、ドリル側の絵そのものの複製 */
 out.glasses=!!t&&!!t.querySelector('.lulu path[fill="#f4f1e8"]');
 var imgs=[].slice.call(document.querySelectorAll('#gsLulu img.fr'));
 out.macho=imgs.length>0&&imgs.every(function(i){var r=i.getBoundingClientRect();return getComputedStyle(i).display==='none'||(r.width===0&&r.height===0)});
 out.noMachoAnywhere=![].slice.call(document.querySelectorAll('img')).some(function(i){var r=i.getBoundingClientRect();return /macho/.test(i.getAttribute('src')||'')&&getComputedStyle(i).display!=='none'&&r.width>0&&r.height>0});
 var b=document.getElementById('mtBg'), br=b&&b.getBoundingClientRect();
 out.bg=!!b&&b.parentNode===st&&Math.abs(br.width-sr.width)<2&&Math.abs(br.height-sr.height)<2;
 out.bgRoom=!!b&&!b.querySelector('.lulu')&&!b.querySelector('.hero')&&!!b.querySelector('path[fill="#f4f1e8"]')&&!!b.querySelector('path[fill="#8a5a34"]');   /* 黒板と木の床があり、人物はいない */
 var cv=st.querySelector('canvas'); out.gymHidden=!!cv&&getComputedStyle(cv).visibility==='hidden';
 out.srcKept=!!document.querySelector('#phoView .phostage > svg:not(#phoLips) .lulu')&&!!document.querySelector('#phoView .phostage > svg:not(#phoLips) .hero');
 out.n=[t&&1,b&&1].length;
 return out}"""
def stage163(p, tag):
    o = p.evaluate(STAGE163)
    ok = all(o[k] for k in ('teacher', 'same', 'glasses', 'macho', 'noMachoAnywhere', 'bg', 'bgRoom', 'gymHidden', 'srcKept'))
    chk('9 %s: 案内役=先生ルル(ドリル側の絵の複製・メガネ)・背景=黒板の教室・マッスルルルとジム背景は出ない' % tag, ok, o)

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
src = open(os.path.join(ROOT, 'tour-src/mouth.js'), encoding='utf-8').read()
# ---------- (2) 素材 ----------
PACK = os.environ.get('PACK161', '/home/claude/t161/pack161/assets')
same = []
for i in range(1, 5):
    f = os.path.join(ROOT, 'tour/assets/art/mouth161/mouth-anim-%d.png' % i)
    g = os.path.join(PACK, 'mouth-anim-%d.png' % i)
    same.append(os.path.exists(f) and (not os.path.exists(g) or hashlib.md5(open(f, 'rb').read()).digest() == hashlib.md5(open(g, 'rb').read()).digest()))
chk('2a 4コマ(mouth-anim-1〜4.png)が tour/assets/art/mouth161/ にあり、同梱の素材と同じ', all(same), same)
chk('2b mouth.js に localStorage への書きこみがない(声は IndexedDB の専用の置き場だけ。チェックモードでないときは書かない)', not re.search(r'localStorage|sessionStorage', src) and 'if(!window.__CHK)return' in src)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # ---------- (1) 入口 ----------
    pn = mk(br); pn.goto(base + '/tour/index.html'); pn.wait_for_timeout(1500)
    chk('1a 通常モード: CHECK ボタンも入口もない・口のパネル・カードがない', pn.evaluate("()=>!document.getElementById('chkBtn')&&!/口の形/.test(document.body.innerText)&&!document.querySelector('.mtM')&&!document.getElementById('mtCard')"))
    pd = mk(br); pd.goto(base + '/tour/doha/index.html?check=1'); pd.wait_for_timeout(1500); pd.mouse.click(4, 450); pd.wait_for_timeout(500)
    pd.evaluate("()=>document.getElementById('chkBtn').click()"); pd.wait_for_timeout(200)
    chk('1b 他の都市ページ(ドーハ)の点検パネルには入口が出ない', pd.evaluate("()=>!/口の形/.test(document.getElementById('chkPan').innerText)"))
    pd.close(); pn.close()
    p = mk(br); p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    chk('1c チェックモードの tour/ には「口の形 u-e(合宿)」がある', p.evaluate("()=>/口の形 u-e\\(合宿\\)/.test(document.getElementById('chkPan').innerText)"))
    # 合宿の通常の入口(場面一覧の camp_demo1)からは、口の流れにならない
    p.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='camp_demo1'})[0].click()}"); p.wait_for_timeout(900)
    s = p.evaluate("()=>({mth:!!(__T.GS&&__T.GS.mth),card:!!document.getElementById('mtCard'),cls:document.getElementById('sceneView').classList.contains('mth')})")
    chk('1d 合宿の通常の入口(camp_demo1)からは口の流れにならない(合宿はいつもどおり)', s == {'mth': False, 'card': False, 'cls': False}, s)
    p.close()
    # ---------- (3)(4)(5) 通し(Azure の声の経路) ----------
    p = mk(br)
    p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    keys0 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    p.evaluate("()=>window.__fakeAz()")
    p.evaluate("()=>{var o=__T.Snd.jingle;__T.Snd.jingle=function(n){window.__jing.push([n,__T.MT&&__T.MT.step]);return o.apply(this,arguments)}}")
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    p.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return /口の形/.test(b.textContent)})[0].click()}"); p.wait_for_timeout(900)
    s = p.evaluate("()=>({view:__T.G.view,gs:document.getElementById('sceneView').classList.contains('gs'),mth:!!(__T.GS&&__T.GS.mth),card:document.querySelector('#mtCard .ms')&&document.querySelector('#mtCard .ms').textContent})")
    chk('3a 入口から合宿の場面に入り、文のカードが出る', s == {'view': 'scene', 'gs': True, 'mth': True, 'card': SENT}, s)
    p.click('.btn.go')
    wait_step(p, 'before')
    p.wait_for_selector('#panel .cue', timeout=20000); p.wait_for_timeout(250)
    st = p.evaluate("()=>({cue:[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),msg:document.getElementById('msg')?document.getElementById('msg').innerText:''})")
    chk('3b ① ビフォー: 文のカード＋カンペ(文)が出て、マイクで録る', st['cue'] == SENT, st)
    p.screenshot(path=SHOTS + '/a_before.png'); stage163(p, '(a) ビフォー録音')
    wait_step(p, 'show', 30)
    p.wait_for_timeout(150); p.screenshot(path=SHOTS + '/b_mouth_i.png')
    chk('3d0 ② 実演のあいだ、カードは語(you)だけ・口は下の大きいパネルだけ', p.evaluate("()=>!document.querySelector('#mtCard .mtM')&&!!document.querySelector('#panel .mtM.big')&&document.querySelector('#mtCard .mw').textContent==='you'"))
    p.wait_for_function("()=>__T.MT.sync.length>=1&&__T.MT.sync[0].src", timeout=20000)
    p.wait_for_function("()=>__T.MT.log.some(function(x){return x.f===2})", timeout=10000)
    p.screenshot(path=SHOTS + '/b_mouth_mid.png')
    p.wait_for_function("()=>__T.MT.log.some(function(x){return x.f===3})", timeout=10000)
    p.wait_for_timeout(150); p.screenshot(path=SHOTS + '/b_mouth_u.png'); stage163(p, '(b) 口の実演')
    rec = p.evaluate("()=>({saved:Object.assign({},__T.MT.saved),rec:Object.keys(__T.MT.rec).filter(function(k){return __T.MT.rec[k]})})")
    chk('3c ① ビフォーの声が録れて、専用の置き場に入った', rec['rec'] == ['before'] and rec['saved'].get('before') == 1, rec)
    big = p.evaluate("()=>{var b=document.querySelector('#panel .mtM.big'),r=b&&b.getBoundingClientRect(),ims=b?[].map.call(b.querySelectorAll('img'),function(i){var q=i.getBoundingClientRect();return [i.getAttribute('src'),Math.round(q.width),Math.round(q.height),Math.round(q.left+q.width/2),Math.round(q.top+q.height/2),getComputedStyle(i).objectFit]}):[];return {w:r&&Math.round(r.width),h:r&&Math.round(r.height),ims:ims}}")
    sameBox = len(big['ims']) == 4 and len(set((x[1], x[2], x[3], x[4]) for x in big['ims'])) == 1 and all(x[5] == 'contain' for x in big['ims'])
    chk('3d ② 大きな口のパネル(%sx%s px): 4コマ(1→4)を同じ固定の箱に重ね、contain・中央寄せ' % (big['w'], big['h']), sameBox and [x[0].split('/')[-1] for x in big['ims']] == ['mouth-anim-%d.png' % i for i in range(1, 5)], big)
    # 同期: 1回目の実演の記録
    p.wait_for_function("()=>__T.MT.sync.length>=2&&__T.MT.sync[1].src", timeout=20000)
    sy = p.evaluate("()=>__T.MT.sync.slice(0,2)")
    chk('4a 同期: 声が鳴り始めた瞬間からコマ送り(経路=Azure の audio・鳴り始めまで %sms 待った)・アニメの長さ %sms(0.8〜1.2秒)' % (sy[0].get('lag'), sy[0].get('D')), all(x.get('src') == 'azure' and 800 <= x.get('D', 0) <= 1200 for x in sy), sy)
    # コマの切りかわりの時刻を、音声の再生位置で見る(各コマの切りかわりに audio.currentTime を記録)
    p.wait_for_function("()=>__T.MT.wait", timeout=15000)
    p.evaluate("""()=>{window.__fl=[];var m=__T.GS.mtBig,o=new MutationObserver(function(){var i=[].findIndex.call(m.el.querySelectorAll('img'),function(x){return x.className==='on'});var a=__T.AZV.audio;window.__fl.push([i,a?Math.round(a.currentTime*1000):-1,a?a.paused:true,performance.now()])});
      [].forEach.call(m.el.querySelectorAll('img'),function(x){o.observe(x,{attributes:true})});window.__said=[];}""")
    p.locator('#panel .mtM.big').dispatch_event('pointerdown')
    p.wait_for_function("()=>window.__fl.some(function(x){return x[0]===3})", timeout=10000)
    p.wait_for_timeout(200)
    fl = p.evaluate("()=>{var o=[],l=-1;window.__fl.forEach(function(x){if(x[0]!==l){o.push(x);l=x[0]}});return o}")
    D = p.evaluate("()=>__T.MT.sync[__T.MT.sync.length-1].D")
    exp = [round(k * D) for k in (0, .15, .35, .55)]
    seq = [x[0] for x in fl]
    errs = [abs(x[1] - exp[x[0]]) for x in fl if x[0] > 0]
    chk('5a 大きいパネルをタップ: もう一度お手本 "you" が鳴り、口が 1→2→3→4 と動く(声 %s)' % p.evaluate("()=>window.__said"), seq[-4:] == [0, 1, 2, 3] and p.evaluate("()=>window.__said.indexOf('you')>=0"), fl)
    chk('4b 同期: 各コマは音声の再生位置どおりに切りかわる(予定 %s ms / 実際 %s ms・誤差 最大 %s ms ≦ 40ms)' % (exp[1:], [x[1] for x in fl if x[0] > 0], max(errs) if errs else None), errs and max(errs) <= 40, fl)
    wait_step(p, 'you', 30)
    p.wait_for_selector('#panel .cue', timeout=20000)
    st = p.evaluate("()=>({cue:[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' '),sm:!!document.querySelector('#mtCard .mtM.sm'),score:document.querySelector('#panel').innerText})")
    chk('3e ③ "you" の口まね: カンペ you・カードに小さい口(点数なし)', st['cue'] == 'you' and st['sm'] and not re.search(r'\d', st['score']), st)
    # 聞き取り中に小さいパネルをタップ: 口だけ動く(声は出さない)
    p.evaluate("()=>{window.__said=[]}")
    n0 = p.evaluate("()=>__T.MT.sync.length")
    p.locator('#mtCard .mtM.sm').dispatch_event('pointerdown'); p.wait_for_timeout(120)
    q = p.evaluate("(n)=>({n:__T.MT.sync.length-n,said:window.__said.slice(),src:__T.MT.sync[__T.MT.sync.length-1].src})", n0)
    chk('5b 聞き取り中に小さいパネルをタップ: 口だけもう一度動く・声は出さない(マイクがお手本を拾わない)', q['n'] == 1 and q['said'] == [], q)
    wait_step(p, 'words', 30)
    cards = []; shot = False
    for i in range(2400):
        c = p.evaluate("()=>{var w=document.querySelector('#mtCard .mw');return w?[w.textContent,!!document.querySelector('#mtCard .mtM.sm'),__T.MT.step]:null}")
        if c and c[2] == 'words' and (not cards or cards[-1][0] != c[0]): cards.append(c[:2])
        if c and c[0] == 'cube' and not shot and p.evaluate("()=>__T.MT.log.length&&__T.MT.log[__T.MT.log.length-1].f===2"):
            p.screenshot(path=SHOTS + '/c_words_cube.png'); shot = True; stage163(p, '(c) 単語練習')
        if step(p) != 'words': break
        p.wait_for_timeout(50)
    chk('3f ④ 1語ずつ: %s・小さい口は you と cube だけ' % [c[0] for c in cards], [c[0] for c in cards] == WORDS and [c[0] for c in cards if c[1]] == ['you', 'cube'], cards)
    cubeSync = p.evaluate("()=>__T.MT.sync.filter(function(x){return x.w==='cube'})")
    chk('4c cube も声に合わせて動く(声の %sms あたりから [juː])' % (cubeSync[0].get('from') if cubeSync else '?'), cubeSync and cubeSync[0].get('src') == 'azure', cubeSync)
    wait_step(p, 'after', 60)
    p.wait_for_selector('#panel .cue', timeout=20000)
    chk('3g ⑤ アフター: 文のカード＋カンペ(文)', p.evaluate("()=>[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ')") == SENT)
    wait_step(p, 'cmp', 30)
    p.wait_for_function("()=>__T.MT.played.length>=2", timeout=30000)
    p.wait_for_selector('#panel .mtCmp .btn.go:not([hidden])', timeout=20000)
    cm = p.evaluate("()=>({played:__T.MT.played.slice(),from:[__T.MT.cmp.before&&__T.MT.cmp.before.from,__T.MT.cmp.after&&__T.MT.cmp.after.from],btn:[].map.call(document.querySelectorAll('#panel .mtCmp button'),function(b){return [b.textContent,b.disabled]}),panel:document.getElementById('panel').innerText})")
    chk('3h ⑥ 聞き比べ: ビフォー→アフターの順に続けて再生(専用の置き場から読んだ声)・ボタン ▶ Before / ▶ After / OK・数字なし', cm['played'][:2] == ['before', 'after'] and cm['from'] == ['idb', 'idb'] and [b[0] for b in cm['btn']] == ['▶ Before', '▶ After', 'OK'] and not re.search(r'\d', cm['panel']), cm)
    p.screenshot(path=SHOTS + '/d_compare.png'); stage163(p, '(d) 聞き比べ')
    p.click('#panel .mtCmp button[data-k=before]'); p.wait_for_function("()=>__T.MT.played.length>=3", timeout=15000)
    chk('3i ⑥ ▶ Before を押すと、もう一度ビフォーが鳴る', p.evaluate("()=>__T.MT.played[2]") == 'before')
    jg = p.evaluate("()=>window.__jing")
    chk('6a ビフォー/アフターでは合否の音(pass/buzz)を鳴らさない(単語の口まねは従来どおり)', not [j for j in jg if j[1] in ('before', 'after', 'cmp') and j[0] in ('pass', 'buzz')], jg)
    p.click('#panel .mtCmp .btn.go')
    fin = wait_map(p, 30)
    st = p.evaluate("()=>({view:__T.G.view,errs:window.__perr,card:!!document.getElementById('mtCard'),cls:document.getElementById('sceneView').classList.contains('mth')})")
    chk('3j OK で締め(クリア音)→地図へ戻る・エラーなし・口の画面は片づく', fin and st == {'view': 'map', 'errs': [], 'card': False, 'cls': False}, st)
    txt = '\n'.join(p.evaluate("()=>window.__texts"))
    jp = sorted(set(re.findall(r'[぀-ヿ一-鿿]+', txt)))
    chk('7a ゲーム画面に日本語の説明・点数・合否が出ない(%d回サンプル。出た日本語=%s ※「カンペ」「おてほん」は既存のカンペ枠のラベル)' % (len(p.evaluate("()=>window.__texts")), jp), set(jp) <= {'カンペ', 'おてほん'} and not re.search(r'\d+ ?%|スコア|点数|合格|不合格|PERFECT|MISS', txt), jp)
    keys1 = p.evaluate("()=>Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0}).sort().map(function(k){return [k,localStorage.getItem(k)]})")
    chk('8a localStorage: 専用の記録(chk1:)の外は何も変わっていない(通常のセーブに触れない)', keys0 == keys1)
    dbs = p.evaluate("()=>indexedDB.databases().then(function(d){return d.map(function(x){return x.name}).sort()})")
    chk('8b 声の置き場: IndexedDB は chk1:kanpe-mouth161-v1 だけ(通常の名前 kanpe-mouth161-v1 はない) %s' % dbs, 'chk1:kanpe-mouth161-v1' in dbs and 'kanpe-mouth161-v1' not in dbs, dbs)
    p.evaluate("()=>window.__chkReset()"); p.wait_for_timeout(500)
    dbs2 = p.evaluate("()=>indexedDB.databases().then(function(d){return d.map(function(x){return x.name}).sort()})")
    chk('8c 「専用の記録を消す」で声の置き場も消える', 'chk1:kanpe-mouth161-v1' not in dbs2, dbs2)
    # ---- タスク163: 161のあとで合宿(ジム)へ入ると、マッスルルルとジムの背景が従来どおり出る(巻き添えで消えていない) ----
    pho0 = p.evaluate("()=>document.querySelector('#phoView').innerHTML.length")
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    p.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='camp_demo1'})[0].click()}"); p.wait_for_timeout(1200)
    gy = p.evaluate("""()=>{var st=document.querySelector('#sceneView .stage'),cv=st.querySelector('canvas'),on=[].slice.call(document.querySelectorAll('#gsLulu img.fr.on')),r=on[0]&&on[0].getBoundingClientRect();
      return {gs:document.getElementById('sceneView').classList.contains('gs'),mth:document.getElementById('sceneView').classList.contains('mth'),
        macho:on.length===1&&/macho-dumbbell/.test(on[0].getAttribute('src'))&&r.width>100&&r.height>100&&getComputedStyle(on[0]).display!=='none',
        noTeacher:!document.getElementById('mtTch')&&!document.getElementById('mtBg'),canvas:getComputedStyle(cv).visibility==='visible',phoLen:document.querySelector('#phoView').innerHTML.length}}""")
    p.screenshot(path=SHOTS + '/e_gym_macho.png')
    chk('9 ジム(合宿 camp_demo1): マッスルルル(macho-dumbbell)・ジムの背景が従来どおり出る・先生ルルと教室背景は出ない・ドリル側の元の絵は変わらない', gy['gs'] and not gy['mth'] and gy['macho'] and gy['noTeacher'] and gy['canvas'] and gy['phoLen'] == pho0, gy)
    p.close()
    # ---------- (6) 言い違えても(ビフォー/アフター) ----------
    p = mk(br); open_mouth(p, base)
    p.evaluate("()=>{window.__wrong=1;var o=__T.Snd.jingle;__T.Snd.jingle=function(n){window.__jing.push([n,__T.MT&&__T.MT.step]);return o.apply(this,arguments)}}")
    p.click('.btn.go'); wait_step(p, 'show', 40)
    q = p.evaluate("()=>({trs:window.__trs.slice(),jing:window.__jing.slice(),rec:!!__T.MT.rec.before,said:(window.__said||[]).slice()})")
    chk('6b ビフォーで言い違えても(聞こえた=banana): ブザー・お手本・言い直しなしで実演へ進み、声は録れている', q['trs'] == ['banana'] and not [j for j in q['jing'] if j[0] in ('buzz', 'pass')] and q['rec'] and SENT not in q['said'], q)
    p.close()
    # ---------- (4) ブラウザの読み上げの経路 ----------
    p = mk(br); open_mouth(p, base, native=True)
    p.click('.btn.go'); wait_step(p, 'show', 40)
    p.wait_for_function("()=>__T.MT.sync.length>=1&&__T.MT.sync[0].src", timeout=20000)
    sy = p.evaluate("()=>__T.MT.sync[0]")
    chk('4d ブラウザの読み上げの経路: 鳴り始め(speaking、テストでは120ms後)を見てからコマ送り(待った %sms・長さ %sms)' % (sy.get('lag'), sy.get('D')), sy.get('src') == 'native' and 100 <= sy.get('lag', 0) <= 250, sy)
    p.close()
    br.close()
print('\n' + ('すべて OK' if not bad else 'NG: %s' % bad)); sys.exit(1 if bad else 0)
