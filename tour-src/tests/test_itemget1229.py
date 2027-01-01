# -*- coding: utf-8 -*-
"""2026-12-29 アイテムを手に入れた時の画面(tour-src/itemget1229.js・試作)。実ブラウザ(390px)で3種類(世界の地図・カラオケマイク・言葉の玉)を通す。
  流れ: 出る → 説明の声 → (聞く物だけ)入れるか声で選ぶ → ルルのポケットへ。選んだ時だけ、1回だけ残す
  音声認識・読み上げは作り物。実機のマイク・音は確かめられない。外への通信は全部止め、中継へ出ようとした回数も数える(アイテムの画面からは0回)。
使い方: python3 -B tour-src/tests/test_itemget1229.py   (Playwright の Chromium が要る。IG1229_SHOTS=<フォルダ> で写真を残す)"""
import glob, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); SHOTS = os.environ.get('IG1229_SHOTS')
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, SRC)
from play import serve
from playwright.sync_api import sync_playwright
import itemget1229_data as D
bad = []; n = 0
def chk(name, ok, detail=''):
    global n
    n += 1; print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:700]) if not ok else ''), flush=True)
    if not ok: bad.append(name)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---------- (1) 表とページ(ブラウザなし) ----------
JS = rd('tour-src/itemget1229.js')
PAGES = sorted(p for p in ['tour/index.html'] + [os.path.relpath(x, ROOT) for x in glob.glob(ROOT + '/tour/*/index.html')] if 'var IGET=' in rd(p))
chk('14都市のページに1つずつ入っている', len(PAGES) == 14 and all(rd(p).count('var IGET=') == 1 for p in PAGES), PAGES)
others = [p for p in ['world/index.html', 'tour/ending/index.html', 'guam/index.html', 'dubai/index.html', 'index.html'] if os.path.exists(os.path.join(ROOT, p)) and 'IGET' in rd(p)]
chk('タイトル・ドバイ・グアム・終わりのページには入っていない', not others, others)
VC = rd('tour-src/verbcompass0102.js'); VC = VC[VC.index('/* ---------- 2.'):]   # 2027-01-02: 動詞のコンパス(キングの依頼)だけが、この画面を1か所で呼ぶ。ほかの場面からは、まだ呼んでいない
call = [p for p in PAGES if len(re.findall(r'IGET\.get\(', rd(p).replace(JS[:JS.index('var IGET=')], '').replace(VC, ''))) > 0 or rd(p).count(VC) != 1]
chk('本編で呼んでいるのは、動詞のコンパスの1か所だけ', not call and len(re.findall(r'IGET\.get\(', VC)) == 1, call)
chk('外へつなぐ書き方がない', not re.search(r'fetch\(|XMLHttp|WebSocket|sendBeacon|https?://|import\(', JS))
for k, it in D.ITEMS.items():
    t = [x.replace('*', '') for x in it['say']]
    chk('%s: 説明は2文・1文8語まで・1文目に英語の名前' % k, len(t) == 2 and all(len(x.split()) <= 8 for x in t) and it['name'].lower() in t[0].lower(), t)
    jp = re.findall(r'[ぁ-んァ-ヶ一-龥]+', json.dumps([it['name'], it['say'], it.get('q', '')], ensure_ascii=False))
    chk('%s: 名前・説明・問いに日本語がない' % k, not jp, jp)
from PIL import Image
for k, it in D.ITEMS.items():
    f = os.path.join(ROOT, 'tour/assets/art', it['pic']); im = Image.open(f).convert('RGBA') if os.path.exists(f) else None
    chk('%s: 添付の絵・正方形・四すみが透明' % k, im and im.width == im.height and all(im.getpixel(c)[3] == 0 for c in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]), it['pic'])
chk('背景に放射のすじがない(グラデーションだけ)', 'createRadialGradient' in JS and 'function ray(' not in JS)
chk('画面に出さない言葉がない', not re.search('復習|テスト|測定|レッスン|AIと話す', json.dumps([D.ITEMS, D.Q, D.YES, D.NO], ensure_ascii=False)))
chk('言葉の玉だけ、スマホに残ることを1行で言う', [k for k, v in D.ITEMS.items() if v.get('note')] == ['wordball'])

# ---------- (2) 実ブラウザ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({silent:0}));
window.__tts=[];window.__say=[];window.__sr=0;window.__srlive=0;
Object.defineProperty(window,'speechSynthesis',{value:{getVoices:function(){return[{lang:'en-US',name:'x',localService:true}]},cancel:function(){},pause:function(){},resume:function(){},addEventListener:function(){},speak:function(u){window.__tts.push(u.text);setTimeout(function(){if(u.onstart)u.onstart({})},10);if(!window.__mute)setTimeout(function(){if(u.onend)u.onend({})},200+u.text.length*40)}}});
(function(){function R(){}R.prototype.start=function(){var me=this,s=window.__say.shift();window.__sr++;window.__srlive++;me.on=1;setTimeout(function(){if(me.on&&me.onaudiostart)me.onaudiostart({})},40);
  setTimeout(function(){if(!me.on)return;if(s==='DENY'){if(me.onerror)me.onerror({error:'not-allowed'})}else if(s){var o=[{transcript:s,confidence:.9}];o.isFinal=true;if(me.onresult)me.onresult({resultIndex:0,results:[o]})}me.fin()},500)};
 R.prototype.fin=function(){if(!this.on)return;this.on=0;window.__srlive--;if(this.onend)this.onend({})};R.prototype.stop=R.prototype.fin;R.prototype.abort=function(){if(this.on){this.on=0;window.__srlive--}};
 window.SpeechRecognition=R;window.webkitSpeechRecognition=R})();
"""
SETUP = r"""()=>__T.ev(`(function(){window.__duck=[];window.__store=0;window.__res=[];window.__put=0;window.__jing=0;
 var d0=Snd.duck,s0=storeSave,f0=Snd.fxp;Snd.duck=function(v){window.__duck.push(v);return d0.apply(this,arguments)};storeSave=function(){window.__store++;return s0.apply(this,arguments)};Snd.fxp=function(f){window.__jing++;return f0.apply(this,arguments)};
 window.__scene=function(bg){G.sid++;clearTimers();stopSay();resetOUT();var pl={id:'ig',name:'',v:[]};G.scene={id:'ig',vid:null,pl:pl,d:{id:'ig',bg:bg,who:'',lines:[]},turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};speaker=null;applyCtx({bg:bg,who:'',sp:null,hero:'blue',lulu:'plain',gold:0});cam=0;spX=360;G.view='scene';G.ti=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;clearPanel();G.phase='ig0'};
 window.__leave=function(){showMap()};window.__save=function(){return save};window.__pref=function(v){PREF.silent=v};window.__phase=function(){return G.phase}})()`)"""
STATE = "()=>{var s=IGET.state()||{},f=document.querySelector('#micFab');return {ph:s.ph||'',finger:!!s.finger,mic:!!s.mic,n:s.n,q:s.q,text:document.querySelector('#msgText').textContent,who:document.querySelector('#who').textContent,rows:[].map.call(document.querySelectorAll('#panel .dq'),function(x){return x.textContent}),nm:(document.querySelector('#iget .nm')||{}).textContent||'',ov:document.querySelectorAll('#iget').length,panel:document.querySelector('#panel').textContent,res:window.__res,put:window.__put,store:window.__store,keep:JSON.parse(JSON.stringify(window.__save().keep||{})),duck:window.__duck,sr:window.__sr,live:window.__srlive,err:IGET.err||null,errs:window.__errs,tts:window.__tts,phase:window.__phase()}}"
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
outside = []
class P:
    """1つの画面。時計は作り物なので、待ち時間は実際には待たない"""
    def __init__(s, br, **k):
        s.ctx = br.new_context(viewport={'width': k.pop('w', 390), 'height': k.pop('h', 844)}, **k); s.ctx.add_init_script(INIT); s.g = s.ctx.new_page(); s.g.clock.install(time=1767000000000)
        def off(r): outside.append(r.request.url); r.abort()
        s.g.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), off)
        def hk(route):
            x = route.fetch(); b = x.text(); assert b.count(HOOK) == 1; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK))
        s.g.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        s.g.goto(BASE + '/tour/index.html?ev=off&check=1'); s.g.wait_for_function('!!window.__T&&!!window.IGET'); s.g.wait_for_timeout(300); s.g.evaluate(SETUP); s.g.clock.pause_at(1767000600000)
    def scene(s, bg='tdesk'):
        s.g.evaluate("b=>{__scene(b);__res=[];__put=0;__store=0;__duck=[];__tts.length=0;__sr=0;__say=[]}", bg); s.go(300)
    def go(s, ms): s.g.clock.run_for(ms)
    def st(s): return s.g.evaluate(STATE)
    def get(s, *ids, say=(), put='ok(true)'): s.g.evaluate("a=>{__say=a[1].slice();a[0].forEach(function(id){IGET.get(id,{put:function(ok){__put++;eval(a[2])}},function(r){__res.push(r)})})}", [list(ids), list(say), put])
    def until(s, f, mx=30000, fine=False):   # ふだんは0.1秒ずつ飛ばす。fine=文字が出きる所まで見る時は、実際と同じ細かさで進める
        t = 0; x = s.st(); ph = [x['ph']]
        while t < mx and not f(x):
            (s.go if fine else s.g.clock.fast_forward)(100); t += 100; x = s.st()
            if x['ph'] != ph[-1]: ph.append(x['ph'])
        s.ph = ph; return x
    def shot(s, nme):
        if SHOTS: s.g.wait_for_timeout(80); s.g.screenshot(path=os.path.join(SHOTS, nme + '.png'))
end = lambda x: not x['ph'] and x['res']
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    p = P(br); out0 = len(outside)
    v = p.g.evaluate("a=>a.map(function(t){return IGET.judge(t)})", ['yes please', 'Yes', 'sure', 'okay', 'no thank you', 'No.', "I don't know", 'maybe', 'yes no', 'hello', '', 'now thank you', "please don't"])
    chk('はい・いいえの聞き分け(どちらともとれる時は決めない)', v == [True, True, True, True, False, False, False, None, None, None, None, False, None], v)

    # 世界の地図: 聞かずに入る
    p.scene(); p.get('worldmap'); p.go(900); x = p.st(); p.shot('worldmap-1')
    chk('地図: 出た瞬間は全画面に絵と英語の名前だけ・短い音が1回・黒い窓に文なし', x['ph'] == 'pop' and x['nm'] == 'World Map' and x['ov'] == 1 and x['text'] == '' and p.g.evaluate("()=>{var r=document.querySelector('#iget').getBoundingClientRect();return __jing===1&&r.width===innerWidth&&r.height===innerHeight}"), x)
    x = p.until(lambda s: s['ph'] == 'tell'); p.go(900); x = p.st(); p.shot('worldmap-2')
    chk('地図: 説明は場面の絵の所に絵・黒い窓に Lulu の文', x['who'] == 'Lulu' and x['text'] == "It's a world map!" and p.g.evaluate("()=>!!document.querySelector('#sceneView .stage>#iget.st')"), x)
    x = p.until(lambda s: s['ph'] == 'in'); p.go(700); p.shot('worldmap-3'); x = p.until(end)
    chk('地図: 説明の声は2文 → ポケットの一言。同じ文は2回言わない', x['tts'] == ["It's a world map!", 'Open it, and see our trip.', 'Into my pocket!'], x['tts'])
    chk('地図: 聞かない(マイク0回)・記録は変えない・1回だけ終わる・場面の状態は元どおり', x['sr'] == 0 and x['store'] == 0 and x['res'] == [{'id': 'worldmap', 'kept': True, 'had': False}] and x['phase'] == 'ig0' and x['ov'] == 0 and x['text'] == '' and x['panel'] == '', x)

    # カラオケマイク: 声で選ぶ
    p.scene(); p.get('karamic', say=['no thank you']); p.until(lambda s: s['ph'] == 'ask'); x = p.until(lambda s: s['mic'], fine=True); p.go(200); p.shot('karamic-ask'); x = p.st()
    chk('マイク: 入れるか聞く。▶の2つだけ・指では選べない・聞いている間だけ環境音を下げる', x['ph'] == 'ask' and x['text'] == D.Q and [r.lstrip('▶') for r in x['rows']] == [D.YES, D.NO] and not x['finger'] and x['duck'] and x['duck'][-1] == 1, x)
    chk('マイク: 聞くまでは何も残っていない', x['store'] == 0 and not x['keep'].get('it_karamic'), x)
    x = p.until(lambda s: s['ph'] == 'away'); p.go(500); p.shot('karamic-no'); x = p.until(end)
    chk('マイク「No, thank you」: 残さない・マイクを閉じて環境音を戻す', x['res'] == [{'id': 'karamic', 'kept': False, 'had': False}] and x['store'] == 0 and not x['keep'].get('it_karamic') and x['duck'][-1] == 0 and x['live'] == 0 and x['text'] == '', x)
    p.scene(); p.get('karamic', say=['maybe', 'yes please']); x = p.until(end)
    chk('マイク: あいまいな返事は、入れずにもう一度聞く → 「Yes, please」で1回だけ残す', x['res'] == [{'id': 'karamic', 'kept': True, 'had': False}] and x['store'] == 1 and x['keep'].get('it_karamic') == 1 and x['sr'] == 2 and x['tts'].count(D.Q) == 2 and x['tts'][-1] == D.INTO, x)
    chk('マイク: 記録はスマホの中(localStorage)に残る', p.g.evaluate("()=>/\"it_karamic\":1/.test(__T.ev('localStorage.getItem(SAVEKEY)'))"))
    p.scene(); p.get('karamic'); p.go(200); x = p.st()
    chk('マイク: もう持っている時は出さない(二重にもらわない)', x['ov'] == 0 and x['store'] == 0 and x['res'] == [{'id': 'karamic', 'kept': True, 'had': True}], x)
    rows = p.g.evaluate("()=>{__leave();PKMAP.menu([{t:'A',f:function(){}}]);var a=document.body.innerText;return [/Karaoke Mic/.test(a),IGET.pocket().map(function(r){return r.t})]}"); p.go(400); p.shot('pocket')
    chk('ポケットの画面に、入れたマイクが1行だけ増える', rows == [True, ['Karaoke Mic']], rows)
    p.g.evaluate("()=>{delete __save().keep.it_karamic}"); r0 = p.g.evaluate("()=>IGET.pocket().length"); chk('何も入れていない時、ポケットの画面には何も足さない', r0 == 0, r0)
    p.ctx.close()

    p = P(br); out1 = len(outside)
    p.scene('sage'); p.get('karamic', say=['', '', '', 'yes please']); x = p.until(lambda s: s['sr'] == 3 and not s['mic']); p.go(4000); x = p.st()
    chk('だまっている: 3回でマイクを休ませ、答えるまで待つ(何も残さない)', x['ph'] == 'ask' and x['sr'] == 3 and x['live'] == 0 and x['store'] == 0 and x['duck'][-1] == 0, x)
    p.g.evaluate("()=>document.querySelector('.igmic').click()"); x = p.until(end); chk('休んだマイクを押すと、また聞く', x['sr'] == 4 and x['res'][0]['kept'] and x['store'] == 1, x)
    p.g.evaluate("()=>{delete __save().keep.it_karamic}"); p.scene(); p.get('karamic', say=['maybe', 'hello', 'what']); x = p.until(lambda s: s['finger']); p.g.click('.dqbox .dq[data-k=no]'); x = p.until(end)
    chk('3回聞き取れない時だけ、指でも選べる', p.ph and not x['res'][0]['kept'] and x['store'] == 0 and x['sr'] == 3, x)
    p.scene(); p.get('karamic', say=['DENY']); x = p.until(lambda s: s['finger']); p.g.click('.dqbox .dq[data-k=yes]'); x = p.until(end)
    chk('マイクが使えない時は、指で選べる', x['res'][0]['kept'] and x['store'] == 1 and x['duck'][-1] == 0, x)
    p.g.evaluate("()=>{delete __save().keep.it_karamic;__pref(1)}"); p.scene(); p.get('karamic'); x = p.until(lambda s: s['ph'] == 'ask'); p.go(1500); x = p.st(); p.shot('karamic-silent')
    chk('話せないモード: マイクを開かず、指で選ぶ', x['finger'] and x['sr'] == 0 and len(x['rows']) == 2, x)
    p.g.click('.dqbox .dq[data-k=yes]'); p.g.evaluate("()=>{var b=document.querySelector('.dqbox .dq');if(b)b.click()}"); x = p.until(end); chk('続けて2回押しても、残すのは1回だけ', x['store'] == 1 and len(x['res']) == 1, x)
    p.g.evaluate("()=>{delete __save().keep.it_karamic;__pref(0)}")

    # 言葉の玉: 必ず聞く・選んだ時だけ残す(残す所は呼ぶ側)
    p.scene('sage'); p.get('wordball', say=['no thanks']); x = p.until(lambda s: s['ph'] == 'ask'); p.go(300); x = p.st(); p.shot('wordball-ask'); a = x
    box = p.g.evaluate("()=>{var a=document.querySelector('.dqbox').getBoundingClientRect(),m=document.querySelector('#msg').getBoundingClientRect();return [a.top,a.bottom,m.top,m.bottom,innerHeight]}")
    x = p.until(end); chk('言葉の玉「No」: 1度も残さない', a['put'] == 0 and x['put'] == 0 and x['store'] == 0 and not x['res'][0]['kept'], x)
    chk('言葉の玉: スマホに残ることを1行だけ添える', a['panel'].count(D.ITEMS['wordball']['note']) == 1 and D.ITEMS['wordball']['note'] not in a['text'], a)
    p.scene('sage'); p.get('wordball', say=['yes']); x = p.until(end); chk('言葉の玉「Yes」: 1回だけ残す', x['put'] == 1 and x['res'] == [{'id': 'wordball', 'kept': True, 'had': False}], x)
    p.scene('sage'); p.get('wordball', say=['yes'], put='ok(false)'); x = p.until(end); chk('残せなかった時は、入ったと言わない', not x['res'][0]['kept'] and x['tts'][-1] == D.FULL and D.INTO not in x['tts'], x)
    p.scene('sage'); p.get('wordball', say=['yes'], put='0'); x = p.until(end); chk('残す所から返事が来なくても、止まらずに終わる', not x['res'][0]['kept'] and x['tts'][-1] == D.FULL, x)

    # 途中で離れる・続けて2つ・タップで進める・声が出ない
    for ph in ('pop', 'tell', 'ask', 'in'):
        p.scene(); p.get('karamic', 'worldmap', say=[''] * 9 if ph != 'in' else ['yes']); p.until(lambda s: s['ph'] == ph and (ph != 'ask' or s['mic'])); p.g.evaluate("()=>__leave()"); p.go(3000); x = p.st()
        chk('途中(%s)で離れる: 画面・マイク・残りの順番が片づき、環境音が戻る。%s' % (ph, '入れた物は1回だけ残る' if ph == 'in' else '何も残らない'), x['ov'] == 0 and x['ph'] == '' and x['live'] == 0 and (not x['duck'] or x['duck'][-1] == 0) and x['store'] == (1 if ph == 'in' else 0) and not x['res'], x)
        p.g.evaluate("()=>{delete __save().keep.it_karamic}")
    p.scene(); p.get('worldmap', 'karamic', say=['yes']); x = p.until(lambda s: len(s['res']) == 2); chk('続けて2つ: 1つずつ順番に出る', [r['id'] for r in x['res']] == ['worldmap', 'karamic'] and x['store'] == 1, x); p.g.evaluate("()=>{delete __save().keep.it_karamic}")
    p.scene(); p.get('worldmap'); t = 0
    for _ in range(12):
        p.go(500); t += 500; p.g.evaluate("()=>{var e=document.querySelector('#iget');if(e)e.click()}")
        if end(p.st()): break
    x = p.st(); chk('タップで先へ進める(%.1f秒で終わる)・終わりは1回だけ' % (t / 1000), end(x) and len(x['res']) == 1 and t <= 5000, (t, x))
    p.g.evaluate("()=>{__mute=1}"); p.scene(); p.get('worldmap'); x = p.until(end, 60000); chk('読み上げの終わりの合図が来なくても、止まらない', bool(end(x)), x); p.g.evaluate("()=>{__mute=0}")
    # 裏へ回す
    p.scene(); p.get('karamic', say=['', 'yes']); p.until(lambda s: s['mic'])
    p.g.evaluate("()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"); p.go(5000); a = p.st()
    p.g.evaluate("()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"); x = p.until(end)
    chk('アプリを裏にする: マイクを閉じて待ち、戻ると同じ所から', a['ph'] == 'ask' and a['live'] == 0 and a['store'] == 0 and x['res'] and x['res'][0]['kept'], (a, x))
    chk('動きの途中のエラーなし', x['err'] is None and not x['errs'], (x['err'], x['errs']))
    # 音: 3kHzより上がほとんどない・短い
    r = p.g.evaluate("""async()=>{var R=44100,a=new OfflineAudioContext(1,R*3,R);__T.ev('Snd').fxp=function(f){f(a,a.destination)};__scene('tdesk');IGET.get('worldmap');var b=(await a.startRendering()).getChannelData(0),N=4096,lo=0,hi=0,pk=0,last=0;for(var i=0;i<b.length;i++){pk=Math.max(pk,Math.abs(b[i]));if(Math.abs(b[i])>.004)last=i}
      for(var s=0;s<6;s++)for(var k=20;k<1400;k+=3){var re=0,im=0,o=2000+s*9000,w=2*Math.PI*k/N;for(i=0;i<N;i+=1){var h=.5-.5*Math.cos(2*Math.PI*i/N);re+=b[o+i]*h*Math.cos(w*i);im+=b[o+i]*h*Math.sin(w*i)}var e=re*re+im*im;if(k*R/N>3000)hi+=e;else lo+=e}return {hi:hi/(hi+lo),pk:pk,sec:last/R}}""")
    chk('短い音楽: 1〜2.3秒・3kHzより上は3%%まで・音割れなし(%.2f秒・%.2f%%・最大%.2f)' % (r['sec'], r['hi'] * 100, r['pk']), 1 < r['sec'] < 2.3 and r['hi'] < .03 and .05 < r['pk'] < .95, r)
    p.ctx.close(); out2 = len(outside)
    page = rd('tour/index.html').replace(JS[JS.index('var IGET='):], ''); new = sorted({re.sub(r'^https?://([^/?]+).*', r'\1', u) for u in outside} - set(re.findall(r'https?://([a-z0-9.\-]+)', page)))
    chk('アイテムの画面で、外への新しい行き先が増えない(ルルの声が、本編と同じ道を試すだけ。全部止めた)', not new, new)

    # 動きを減らす設定・小さい画面と大きい画面で、窓と箱がはみ出さない
    p = P(br, reduced_motion='reduce', w=360, h=640); p.scene('sage'); p.get('wordball', say=['', 'yes']); p.until(lambda s: s['ph'] == 'ask'); p.go(400); p.shot('small-ask')
    fit = "()=>{var a=document.querySelector('.dqbox').getBoundingClientRect(),m=document.querySelector('#msg').getBoundingClientRect(),h=innerHeight;return a.top>=0&&a.bottom<=h&&m.top>=0&&m.bottom<=h&&a.left>=0&&a.right<=innerWidth&&(a.bottom<=m.top+1||a.top>=m.bottom-1)&&document.documentElement.scrollWidth<=innerWidth}"
    ok = p.g.evaluate(fit); x = p.until(end); chk('360x640・動きを減らす設定: 箱と窓が重ならず・はみ出さず、最後まで進む', ok and x['res'][0]['kept'], (ok, x)); p.ctx.close()
    p = P(br, w=412, h=915); p.scene(); p.get('karamic', say=['', 'yes']); p.until(lambda s: s['ph'] == 'ask'); p.go(400); ok = p.g.evaluate(fit); x = p.until(end); chk('412x915: 箱と窓が重ならず・はみ出さず、最後まで進む', ok and x['res'][0]['kept'], (ok, x)); p.ctx.close()
    br.close()
real = [u for u in outside if re.search(r'workers\.dev|speech|azure|groq|open-meteo', u)]
print('外への通信: 止めた数 %d(うち中継・声・天気 %d。どれも本編がもともと使う行き先)。中継の本物の呼び出し 0件' % (len(outside), len(real)))
print('結果: %d/%d 合格' % (n - len(bad), n)); sys.exit(1 if bad else 0)
