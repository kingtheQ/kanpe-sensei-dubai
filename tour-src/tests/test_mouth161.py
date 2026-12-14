# -*- coding: utf-8 -*-
"""タスク161(口の形 u-e・ルルの実演・テスト版)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_mouth161.py [スクショの出力先]
(1) 入口: 通常モードに CHECK も入口もない・チェックモードの tour/ に「口の形 u-e(合宿)」がある(タスク168から他の都市ページ・ドーハにもある)
(2) 素材: 本番5コマ(mouth-v2-ju-f1〜f5.png)が tour/assets/art/mouth161/ にあり、同梱の素材と同じ
(3) 通し: ビフォー録音 → 口の実演(イ→途中→途中→ウ を声に合わせて) → "you" の口まね → 9語(you/put/a/cube/of/sugar/in/my/coffee) → アフター録音 → 聞き比べ(ビフォー→アフター自動再生・ボタン) → OK で地図
(4) 同期: 声(テストでは 0.9秒の音)が実際に鳴り始めてからコマ送りが始まり、各コマが音声の再生位置どおりの時刻に切りかわる。ブラウザの読み上げの経路(speaking)でも、鳴り始めから動く
(5) タップで再生し直せる(大きいパネル・小さいパネル)
(6) ビフォー/アフターは合否を見せない: 言い違えても ブザーも お手本も言い直しもなく先へ進み、声は録られる
(7) 禁止: ゲーム画面の文字に日本語の説明・数字・点数・合否が出ない(既存の「カンペ」ラベルを除く)
(8) 保存: localStorage は専用の記録(chk1:)の外が変わらない・声は IndexedDB の chk1:kanpe-mouth161-v1 にだけ置かれる・「専用の記録を消す」で消える
(9) タスク163: 161セッションの4画面(ビフォー録音／口の実演／単語練習／聞き比べ)すべてで、案内役が先生ルル(強化合宿・フォニックス画面の絵の複製)・背景が黒板の教室で、
    マッスルルルとジムの背景が出ない。161のあとに合宿(camp_demo1)へ入ると、マッスルルル・ジムの背景が従来どおり出る(巻き添えで消えていない)。元の絵(#phoView)は変わらない
(10) タスク164: マイクの点検・空のアフター・速さ・弱形
    10a ビフォー/アフターは録音だけ(認識を使わない)・単語は認識だけ(録音のマイクを同時に開かない)・マイクを開くのは声が鳴りやんでから
    10b 認識が始まらないまま終わったら黙って聞き直す(2回まで)・候補のどれかに目標の語があれば通る・単語で聞き取れないのが続いても止まらない
    10c アフターが無音(空)なら 録り直し(上限3回)→褒めない・アフターのボタンは押せない・空の声は残さない
    10d ルルの台詞は rate .95(本編で 1.15 に置きかわる値)・声の先読み・間の短縮
    10e 弱形: 1語の a / of は文中の音(IPA)・端末の読み上げは uh。ほかの語・weakOn=false では変わらない
マイク・実際の声・実機の音の遅れは確認できない(このテストの音声認識・マイク・声は偽物)。"""
import glob, os, sys, re, io, json, math, struct, wave, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT as FAKE_INIT, ROOT
from playwright.sync_api import sync_playwright

SHOTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/m161'
os.makedirs(SHOTS, exist_ok=True)
HOOK = "requestAnimationFrame(frame);\n})();"
CAMPJS = ("MTH.flow='old';"   # タスク206: このテストは単語練習つきの従来の流れ(将来の別場面用の部品)を確かめる。本番(カール)は MTH.flow='read'
          "window.__campOpen=function(v){if(MODE!=='camp')setMode('camp');G.at='camp';showMap();G.evCont=null;startVid(PBY.camp,v||'camp_demo1',null)};"   # タスク202: 点検パネルの旧デモ入口を消したので、テストだけが合宿の場面・部品(カールの練習が使う)を直接開く
          "window.__rhyOpen=function(){rhyEnter(function(){window.__campOpen()})};window.__mthOpen=function(){mthEnter(function(){window.__campOpen()})};")
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,PREF:PREF,Snd:Snd,MTH:MTH,say:say,"
          "get GS(){return typeof GS!=='undefined'?GS:null},get MT(){return typeof MT!=='undefined'?MT:null},get AZV(){return typeof AZV!=='undefined'?AZV:null}};")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + CAMPJS + HOOK, 1))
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
(function(){function FS(){}FS.prototype.start=function(){var me=this,plan=(window.__srplan&&window.__srplan.length)?window.__srplan.shift():'normal';
  window.__srLive=me;window.__srn=(window.__srn||0)+1;window.__srBusy=window.__srBusy||[];window.__srplans=window.__srplans||[];window.__srplans.push(plan);
  window.__srBusy.push(!!((window.AZV&&AZV.audio&&!AZV.audio.paused&&!AZV.audio.ended)||speechSynthesis.speaking));
  function end(){if(window.__srLive===me)window.__srLive=null;if(me.onend)me.onend({})}
  setTimeout(function(){
  if(me.dead)return;
  if(plan==='ghost'){end();return}
  if(me.onaudiostart)me.onaudiostart();
  if(plan==='silent'){setTimeout(end,100);return}
  var t=[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ');
  if(window.__wrong&&/sugar/.test(t))t='banana';   /* ビフォー/アフターで言い違えたとき */
  window.__trs.push(t);var rs=[{transcript:t,confidence:.9}];
  if(plan==='alts')rs=[{transcript:'ewe',confidence:.4},{transcript:t,confidence:.6}];
  rs.isFinal=true;
  if(me.onresult)me.onresult({results:[rs]});setTimeout(end,20)},700)};
 FS.prototype.abort=FS.prototype.stop=function(){this.dead=true;if(window.__srLive===this)window.__srLive=null};window.__GAP213OLD=1;window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
/* マイク取得の記録(同時に認識が動いていたか)と、無音のマイク(window.__silent=1 のとき) */
(function(){var md=navigator.mediaDevices,g=md.getUserMedia.bind(md);window.__gum=[];
 md.getUserMedia=function(c){window.__gum.push([window.__T&&__T.MT?__T.MT.step:'',window.__srLive?1:0,window.__T&&__T.GS&&__T.GS.cur?(__T.GS.cur.take?'take':'word'):'']);
  if(window.__silent){var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),gn=ac.createGain();gn.gain.value=0;o.connect(gn);gn.connect(d);o.start();return Promise.resolve(d.stream)}
  return g(c)}})();
setInterval(function(){try{var s=document.getElementById('sceneView');if(s&&!s.hidden)window.__texts.push([s.innerText||'',(document.getElementById('panel')||{}).innerText||''].join('\\n'))}catch(e){}},80);
/* 声: Azure の声の経路を、テスト用の 0.9秒の音(/__you.wav)で鳴らす(実際の audio 要素の再生位置で同期を確かめるため) */
window.__fakeAz=function(){var A=__T.AZV;if(!A)return false;A.who=function(){return 'lulu'};A.voiceOf=function(){return {v:'en-US-Test',p:'',r:1.15}};A.enabled=function(){return true};
 A.get=function(vo,text,rate){window.__said=(window.__said||[]);window.__said.push(text);window.__aget=(window.__aget||[]);window.__aget.push([text,rate,vo.ph||'']);return Promise.resolve({url:'/__you.wav?'+encodeURIComponent(text),src:'pre'})};A.note=function(){};return true};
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
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__mthOpen()}"); p.wait_for_timeout(900)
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
 /* タスク173: 先生ルルは新デザイン(キング作画 2026-12-11)のドット画 PNG(84×87)。旧SVG(ドリル側の絵の複製)ではない */
 var ti=t&&t.querySelector('img'),px=null;
 if(ti&&ti.complete&&ti.naturalWidth){var cv0=document.createElement('canvas');cv0.width=ti.naturalWidth;cv0.height=ti.naturalHeight;var x0=cv0.getContext('2d');x0.drawImage(ti,0,0);var d0=x0.getImageData(0,0,cv0.width,cv0.height).data,nv=0,tl=0,og=0,tp=0;
  for(var k=0;k<d0.length;k+=4){if(d0[k+3]<128){tp++;continue}var r=d0[k],g=d0[k+1],b2=d0[k+2];if(r<40&&g<40&&b2<70)nv++;else if(Math.abs(r-13)<20&&Math.abs(g-192)<20&&Math.abs(b2-173)<20)tl++;else if(Math.abs(r-248)<20&&Math.abs(g-115)<25&&b2<40)og++}
  px={w:ti.naturalWidth,h:ti.naturalHeight,navy:nv,teal:tl,orange:og,clear:tp}}
 out.px=px;
 out.same=!!ti&&/assets\/art\/teacher-lulu-v1\.png$/.test(ti.getAttribute('src')||'')&&!!px&&px.w===84&&px.h===87&&px.navy>300&&px.teal>400&&px.orange>100&&px.clear>1000&&!t.querySelector('svg');   /* 新デザインの絵(輪郭・ティール・オレンジのマフラー・透明の背景)で、旧SVGは残っていない */
 out.glasses=!!ti&&(function(){var r=ti.getBoundingClientRect();return r.width>60&&r.height>60&&getComputedStyle(ti).imageRendering==='pixelated'})();   /* ドット画のまま拡大(ぼやけない) */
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
    chk('9 %s: 案内役=先生ルル(新デザインのドット画PNG・メガネと指し棒つき)・背景=黒板の教室・マッスルルルとジム背景は出ない' % tag, ok, o)

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
src = open(os.path.join(ROOT, 'tour-src/mouth.js'), encoding='utf-8').read()
# ---------- (2) 素材 ----------
PACK = os.environ.get('PACK166', '/home/claude/t166/pack166/assets')
same = []
for i in range(1, 6):
    f = os.path.join(ROOT, 'tour/assets/art/mouth161/mouth-v2-ju-f%d.png' % i)
    g = os.path.join(PACK, 'mouth-v2-ju-f%d.png' % i)
    same.append(os.path.exists(f) and (not os.path.exists(g) or hashlib.md5(open(f, 'rb').read()).digest() == hashlib.md5(open(g, 'rb').read()).digest()))
chk('2a 本番5コマ(mouth-v2-ju-f1〜f5.png・704×704)が tour/assets/art/mouth161/ にあり、同梱の素材と同じ(仮コマは無い)', all(same) and not glob.glob(os.path.join(ROOT, 'tour/assets/art/mouth161/mouth-anim-*')), same)
chk('2b mouth.js に localStorage への書きこみがない(声は IndexedDB の専用の置き場だけ。チェックモードでないときは書かない)', not re.search(r'localStorage|sessionStorage', src) and 'if(!window.__CHK)return' in src)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    # ---------- (1) 入口 ----------
    pn = mk(br); pn.goto(base + '/tour/index.html'); pn.wait_for_timeout(1500)
    chk('1a 通常モード: CHECK ボタンも入口もない・口のパネル・カードがない', pn.evaluate("()=>!document.getElementById('chkBtn')&&!/口の形/.test(document.body.innerText)&&!document.querySelector('.mtM')&&!document.getElementById('mtCard')"))
    pd = mk(br); pd.goto(base + '/tour/doha/index.html?check=1'); pd.wait_for_timeout(1500); pd.mouse.click(4, 450); pd.wait_for_timeout(500)
    pd.evaluate("()=>document.getElementById('chkBtn').click()"); pd.wait_for_timeout(200)
    chk('1b 他の都市ページ(ドーハ)の点検パネルにも「口の形(合宿)」の入口は無い(タスク202。入口はカールの遭遇だけ)', pd.evaluate("()=>!/口の形|旧デモ/.test(document.getElementById('chkPan').innerText)"))
    pd.close(); pn.close()
    p = mk(br); p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(600)
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(200)
    chk('1c チェックモードの tour/ にも「口の形 u-e(合宿)」の入口は無い(タスク202)', p.evaluate("()=>!/口の形|旧デモ/.test(document.getElementById('chkPan').innerText)"))
    # 合宿の通常の入口(場面一覧の camp_demo1)からは、口の流れにならない
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__campOpen()}"); p.wait_for_timeout(900)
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
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__mthOpen()}"); p.wait_for_timeout(900)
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
    p.wait_for_function("()=>__T.MT.log.some(function(x){return x.f===4})", timeout=10000)
    p.wait_for_timeout(150); p.screenshot(path=SHOTS + '/b_mouth_u.png'); stage163(p, '(b) 口の実演')
    rec = p.evaluate("()=>({saved:Object.assign({},__T.MT.saved),rec:Object.keys(__T.MT.rec).filter(function(k){return __T.MT.rec[k]})})")
    chk('3c ① ビフォーの声が録れて、専用の置き場に入った', rec['rec'] == ['before'] and rec['saved'].get('before') == 1, rec)
    big = p.evaluate("()=>{var b=document.querySelector('#panel .mtM.big'),r=b&&b.getBoundingClientRect(),ims=b?[].map.call(b.querySelectorAll('img'),function(i){var q=i.getBoundingClientRect();return [i.getAttribute('src'),Math.round(q.width),Math.round(q.height),Math.round(q.left+q.width/2),Math.round(q.top+q.height/2),getComputedStyle(i).objectFit]}):[];return {w:r&&Math.round(r.width),h:r&&Math.round(r.height),ims:ims}}")
    sameBox = len(big['ims']) == 5 and len(set((x[1], x[2], x[3], x[4]) for x in big['ims'])) == 1
    chk('3d ② 大きな口のパネル(%sx%s px): 5コマ(f1→f5)を同じ固定の箱・同じ位置と大きさに重ねる(704×704の固定キャンバス)' % (big['w'], big['h']), sameBox and [x[0].split('/')[-1] for x in big['ims']] == ['mouth-v2-ju-f%d.png' % i for i in range(1, 6)], big)
    # タスク166: 固定キャンバスの表示位置・大きさ(唇の外接を実寸の画素で計って、箱に入っているか・中心がそろうか)
    from PIL import Image
    bx = p.evaluate("()=>{var b=document.querySelector('#panel .mtM.big'),r=b.getBoundingClientRect(),i=b.querySelector('img').getBoundingClientRect();return {l:r.left,t:r.top,w:r.width,h:r.height,il:i.left,it:i.top,iw:i.width,ih:i.height}}")
    sc = bx['iw'] / 704.0; rows = []
    for i in range(1, 6):
        bb = Image.open(os.path.join(ROOT, 'tour/assets/art/mouth161/mouth-v2-ju-f%d.png' % i)).getchannel('A').getbbox()
        rows.append((bx['il'] + bb[0] * sc, bx['it'] + bb[1] * sc, bx['il'] + bb[2] * sc, bx['it'] + bb[3] * sc))
    in_l, in_t, in_r, in_b = bx['l'] + 3 + 8, bx['t'] + 3 + 8, bx['l'] + bx['w'] - 3 - 8, bx['t'] + bx['h'] - 3 - 8
    fit = all(r[0] >= in_l - .6 and r[1] >= in_t - .6 and r[2] <= in_r + .6 and r[3] <= in_b + .6 for r in rows)
    ucx = (min(r[0] for r in rows) + max(r[2] for r in rows)) / 2; ucy = (min(r[1] for r in rows) + max(r[3] for r in rows)) / 2
    bcx = (in_l + in_r) / 2; bcy = (in_t + in_b) / 2
    maxh = max(r[3] - r[1] for r in rows)
    chk('3d2 (タスク166) 唇の外接は全5コマとも箱の内側(上下左右8px)に収まり、全コマの和の中心が箱の中心(ずれ %.1f,%.1f px ≦ 1.5)・いちばん高いコマが内側の高さの %d%%' % (ucx - bcx, ucy - bcy, round(100 * maxh / (in_b - in_t))), fit and abs(ucx - bcx) <= 1.5 and abs(ucy - bcy) <= 1.5 and maxh / (in_b - in_t) >= .97, {'rows': [[round(v, 1) for v in r] for r in rows], 'inner': [in_l, in_t, in_r, in_b]})
    # 同期: 1回目の実演の記録
    p.wait_for_function("()=>__T.MT.sync.length>=2&&__T.MT.sync[1].src", timeout=20000)
    sy = p.evaluate("()=>__T.MT.sync.slice(0,2)")
    chk('4a 同期: 声が鳴り始めた瞬間からコマ送り(経路=Azure の audio・鳴り始めまで %sms 待った)・アニメの長さ %sms(0.8〜1.2秒)' % (sy[0].get('lag'), sy[0].get('D')), all(x.get('src') == 'azure' and 800 <= x.get('D', 0) <= 1200 for x in sy), sy)
    # コマの切りかわりの時刻を、音声の再生位置で見る(各コマの切りかわりに audio.currentTime を記録)
    p.wait_for_function("()=>__T.MT.wait", timeout=15000)
    p.evaluate("""()=>{window.__fl=[];var m=__T.GS.mtBig,o=new MutationObserver(function(){var i=[].findIndex.call(m.el.querySelectorAll('img'),function(x){return x.className==='on'});var a=__T.AZV.audio;window.__fl.push([i,a?Math.round(a.currentTime*1000):-1,a?a.paused:true,performance.now()])});
      [].forEach.call(m.el.querySelectorAll('img'),function(x){o.observe(x,{attributes:true})});window.__said=[];}""")
    p.locator('#panel .mtM.big').dispatch_event('pointerdown')
    p.wait_for_function("()=>window.__fl.some(function(x){return x[0]===4})", timeout=10000)
    p.wait_for_timeout(200)
    fl = p.evaluate("()=>{var o=[],l=-1;window.__fl.forEach(function(x){if(x[0]!==l){o.push(x);l=x[0]}});return o}")
    D = p.evaluate("()=>__T.MT.sync[__T.MT.sync.length-1].D")
    exp = [round(k * D) for k in (0, .12, .28, .42, .55)]
    seq = [x[0] for x in fl]
    errs = [abs(x[1] - exp[x[0]]) for x in fl if x[0] > 0]
    chk('5a 大きいパネルをタップ: もう一度お手本 "you" が鳴り、口が 1→2→3→4→5 と動く(声 %s)' % p.evaluate("()=>window.__said"), seq[-5:] == [0, 1, 2, 3, 4] and p.evaluate("()=>window.__said.indexOf('you')>=0"), fl)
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
    p.evaluate("()=>{document.getElementById('chkPan').hidden=true;window.__campOpen()}"); p.wait_for_timeout(1200)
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
    chk('6b ビフォーは認識を使わず録音だけ(言い違いの判定がない): ブザー・お手本・言い直しなしで実演へ進み、声は録れている', q['trs'] == [] and not [j for j in q['jing'] if j[0] in ('buzz', 'pass')] and q['rec'] and SENT not in q['said'], q)
    p.close()
    # ---------- (4) ブラウザの読み上げの経路 ----------
    p = mk(br); open_mouth(p, base, native=True)
    p.click('.btn.go'); wait_step(p, 'show', 40)
    p.wait_for_function("()=>__T.MT.sync.length>=1&&__T.MT.sync[0].src", timeout=20000)
    sy = p.evaluate("()=>__T.MT.sync[0]")
    chk('4d ブラウザの読み上げの経路: 鳴り始め(speaking、テストでは120ms後)を見てからコマ送り(待った %sms・長さ %sms)' % (sy.get('lag'), sy.get('D')), sy.get('src') == 'native' and 100 <= sy.get('lag', 0) <= 250, sy)
    p.close()

    # ---------- (10) タスク164 ----------
    p = mk(br); open_mouth(p, base)
    p.evaluate("()=>{var M=__T.MTH;M.recSilenceMs=500;M.recNoVoiceMs=2500;M.recMaxMs=6000;window.__srplan=['ghost','ghost','alts','silent','silent','silent'];var o=__T.Snd.jingle;__T.Snd.jingle=function(n){window.__jing.push([n,__T.MT&&__T.MT.step]);return o.apply(this,arguments)}}")
    chk('10d0 定数: 台詞の速さ=.95(本編で1.15に置きかわる値)・台詞のあとの間≦200ms・実演のあとの待ち≦1500ms', p.evaluate("()=>[__T.MTH.rateLine,__T.MTH.gapMs,__T.MTH.idleMs]") [0] == .95 and p.evaluate("()=>__T.MTH.gapMs<=200&&__T.MTH.idleMs<=1500"))
    p.click('.btn.go'); wait_step(p, 'before', 30); p.wait_for_timeout(1800)
    ag = p.evaluate("()=>(window.__aget||[]).map(function(x){return x.join('|')})")
    warm_ok = all(any(x.startswith(t + '|') for x in ag) for t in ('And after!', 'See you next time.', 'Watch my mouth.', 'Your turn!', 'coffee', 'a', 'of'))
    chk('10d1 声の先読み: ビフォーの録音のあいだに、あとで使う台詞・語の声を先に作っている(%d本)' % len(ag), warm_ok and p.evaluate("()=>__T.MT.warm") >= 18, ag[:6])
    wait_step(p, 'you', 90)
    p.wait_for_function("()=>__T.MT.ghosts>=2", timeout=30000)
    wait_step(p, 'words', 60)
    wait_step(p, 'after', 200)
    q = p.evaluate("()=>({ghosts:__T.MT.ghosts,skipped:__T.MT.skipped,plans:window.__srplans.slice(0,7),busy:window.__srBusy.slice(),gum:window.__gum.slice(),jing:window.__jing.slice(),aget:window.__aget.map(function(x){return x.slice()})})")
    chk('10b1 認識が始まらないまま終わったら(onaudiostart なし)黙って聞き直す(2回)・3回目の候補(ewe, you)で "you" が通る', q['ghosts'] == 2 and q['plans'][:3] == ['ghost', 'ghost', 'alts'] and [j for j in q['jing'] if j[1] == 'you' and j[0] == 'pass'], {k: q[k] for k in ('ghosts', 'plans')})
    chk('10b2 単語で聞き取れなかったのが3回続いたら止まらず先へ(その単語はルルが言って次へ)', q['skipped'] == 1 and q['plans'][3:6] == ['silent'] * 3, {k: q[k] for k in ('skipped', 'plans')})
    gm = q['gum']
    chk('10a1 マイクの取得は ビフォー/アフターの録音のときだけ・認識と同時には開かない(単語では1回も開かない) %s' % gm, gm and all(x[2] == 'take' and x[1] == 0 for x in gm) and not [x for x in gm if x[0] in ('you', 'words')], gm)
    chk('10a2 認識(単語)を始めるとき、直前の声は鳴りやんでいる(マイクは声の直後に開かない)', q['busy'] and not any(q['busy']), q['busy'])
    ag = q['aget']
    lines_at = [x for x in ag if x[0] in ('Try this one.', 'Watch my mouth.', 'Your turn!', 'Now, word by word.', 'Now, the whole sentence.')]
    chk('10d2 ルルの台詞は rate .95 → 本編の 1.15(.85 では呼ばれない)', lines_at and all(abs(x[1] - 1.15) < 1e-6 for x in lines_at) and not [x for x in ag if abs(x[1] - .85) < 1e-6 and x[0] not in ('you', 'cube')], [x for x in ag if x[1] != 1.15][:10])
    chk('10e1 Azure に渡す語: a=ə・of=əv(弱形)。ほか(cube・put)は弱形なし', {x[0]: x[2] for x in ag if x[0] in ('a', 'of', 'cube', 'put')} == {'a': 'ə', 'of': 'əv', 'cube': '', 'put': ''}, [x for x in ag if x[0] in ('a', 'of', 'cube', 'put')])
    # アフターが無音(空)
    p.evaluate("()=>{window.__silent=1}")
    wait_step(p, 'cmp', 120)
    p.wait_for_selector('#panel .mtCmp .btn.go:not([hidden])', timeout=30000)
    r = p.evaluate("""()=>({tries:__T.MT.tries,log:__T.MT.log.filter(function(x){return x.take}),recAfter:!!__T.MT.rec.after,recBefore:!!__T.MT.rec.before,
      btn:[].map.call(document.querySelectorAll('#panel .mtCmp button'),function(b){return [b.textContent,b.disabled]}),noPraise:__T.MT.noPraise,
      txt:window.__texts.join('\\n')})""")
    chk('10c1 アフターが無音: 録り直しの声かけ(One more time.)で2回やり直し、3回目で先へ(上限)', r['tries'].get('after') == 3 and [x['ok'] for x in r['log'] if x['take'] == 'after'] == [False, False, False] and r['txt'].count('One more time.') >= 2, {k: r[k] for k in ('tries', 'log')})
    chk('10c2 無音のアフターのとき、褒めない(Wow! Great job! も Great job! も出ない)・See you next time. が出る・アフターのボタンは押せない', 'Wow! Great job!' not in r['txt'] and 'And after!' not in r['txt'].split('Listen. Before...')[-1] and 'See you next time.' in r['txt'] and r['btn'] == [['▶ Before', False], ['▶ After', True], ['OK', False]] and r['noPraise'], {k: r[k] for k in ('btn', 'noPraise')})
    chk('10c3 空の録音は残さない: 専用の置き場に after がない(ビフォーはある)', p.evaluate("()=>new Promise(function(res){var q=indexedDB.open('kanpe-mouth161-v1',1);q.onsuccess=function(){var db=q.result,t=db.transaction('rec','readonly').objectStore('rec'),o={};var a=t.get('after'),b=t.get('before');a.onsuccess=function(){o.after=!!a.result;if('before' in o)res(o)};b.onsuccess=function(){o.before=!!b.result;if('after' in o)res(o)}};q.onerror=function(){res('err')}})") == {'before': True, 'after': False})
    chk('10c4 ビフォーは声が入っている(音量の判定: voiced=True・ピークあり)', [x for x in r['log'] if x['take'] == 'before'][0]['ok'] and [x for x in r['log'] if x['take'] == 'before'][0]['voiced'] is True, [x for x in r['log'] if x['take'] == 'before'])
    p.click('#panel .mtCmp .btn.go'); wait_map(p, 30)
    p.close()
    # ---------- 弱形(10e) ----------
    p = mk(br); open_mouth(p, base, native=True)
    p.click('.btn.go'); wait_step(p, 'before', 30)
    w = p.evaluate("""()=>{var A=__T.AZV,vo={v:'en-US-AnaNeural',p:'-6%',r:1.15},o={};
      o.on=A.weakOn;var wa=A.withWeak(vo,'a');o.ssmlA=A.ssml(wa,'a',1.15);o.ssmlOf=A.ssml(A.withWeak(vo,'of'),'of',1.15);o.ssmlCube=A.ssml(A.withWeak(vo,'cube'),'cube',1.15);o.ssmlPhrase=A.ssml(A.withWeak(vo,'a cube'),'a cube',1.15);
      o.keyA=A.keyStr(wa,'a',1.15);o.keyPlain=A.keyStr(vo,'a',1.15);o.nat=[A.natText('a'),A.natText('of'),A.natText('cube')];
      window.__said=[];__T.say('a',1,1,function(){},'demo');o.said=window.__said.slice();
      return o}""")
    chk('10e2 弱形(Azure): 1語の a → <phoneme ph="ə">・of → əv・cube や 2語の "a cube" は変えない・キーは別(従来の式のまま)', w['on'] and '<phoneme alphabet="ipa" ph="ə">a</phoneme>' in w['ssmlA'] and 'ph="əv">of<' in w['ssmlOf'] and 'phoneme' not in w['ssmlCube'] and 'phoneme' not in w['ssmlPhrase'] and w['keyA'] != w['keyPlain'] and w['keyPlain'] == 'en-US-AnaNeural|-6%|1.15|a', w)
    chk('10e3 弱形(端末の読み上げ・おてほんボタンの経路): 1語の a は uh で読む(文字名のエイにならない)・of・cube はそのまま', w['nat'] == ['uh', 'of', 'cube'] and w['said'] == ['uh'], w)
    off = p.evaluate("()=>{var A=__T.AZV;A.weakOn=false;var vo={v:'x',p:'',r:1};return [A.natText('a'),A.withWeak(vo,'a')===vo]}")
    chk('10e4 weakOn=false(本編・ほかの画面)では a も変わらない', off == ['a', True], off)
    p.evaluate("()=>{var gs=__T.GS;}")
    p.close()
    br.close()
print('\n' + ('すべて OK' if not bad else 'NG: %s' % bad)); sys.exit(1 if bad else 0)
