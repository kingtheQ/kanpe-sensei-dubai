# -*- coding: utf-8 -*-
"""試作ページを実ブラウザ(390px)で開いて、53場面を全部、にせのマイクで最後まで通す。書きかえた69文が画面に出て、言えたかを数え、その瞬間の写真を撮る。
play0101.py <out> <写真の置き場> i/n   外への通信は全部止めて数える(中継へは1回も行かない)"""
import json,os,re,sys,time
sys.dont_write_bytecode=True
from functools import partial
import threading,http.server
from playwright.sync_api import sync_playwright
O,OUT=os.path.abspath(sys.argv[1]),sys.argv[2]; pi,pn=(int(x) for x in sys.argv[3].split('/')); os.makedirs(OUT,exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=O)); threading.Thread(target=srv.serve_forever,daemon=True).start(); base='http://127.0.0.1:%d'%srv.server_address[1]
EXPOSE="window.__T={G:G,PBY:PBY,DLG:DLG};"
HK="setTimeout(function(){var m=/[?&]nc="
nz=lambda s:re.sub(r'^good (morning|afternoon|evening) ','',re.sub(r'[^a-z0-9]+',' ',s.lower()).strip())   # あいさつは現地の時刻で入れかわる
INIT=r"""window.__errs=window.__errs||[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}
if(window.parent===window){window.__heard=[];window.__want={};window.__hit='';
(function(){function D(){var f=document.querySelector('#box iframe');return f&&f.contentDocument}
var nz=function(s){return s.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim().replace(/^good (morning|afternoon|evening) /,'')};
function FS(){this.k=1}
FS.prototype.start=function(){var me=this,n=0;function go(){if(!me.k)return;var d=D();if(!d){setTimeout(function(){if(me.onaudiostart)me.onaudiostart({})},50);return}
 var t=[].map.call(d.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
 if(!t.trim()&&n++<8){setTimeout(go,100);return}
 if(!t.trim()){try{var w=document.querySelector('#box iframe').contentWindow.__T,q=w.G.scene.turns[w.G.ti];t=q&&q.cue?String(q.cue).replace(/\*/g,''):''}catch(e){}}
 var k=nz(t);if(window.__want[k]){window.__hit=k;setTimeout(go,100);return}
 window.__heard.push(k);var rs=[{transcript:t,confidence:.95}];rs.isFinal=true;
 try{if(me.onaudiostart)me.onaudiostart({});if(t&&me.onresult)me.onresult({results:[rs]})}catch(e){window.__errs.push('sr '+e.message)}setTimeout(function(){if(me.k&&me.onend)me.onend({})},20)}setTimeout(go,60)};
FS.prototype.abort=FS.prototype.stop=function(){this.k=0};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})()}"""
STATE="()=>{if(!window.__T)return null;var G=__T.G,S=G.scene;return {view:G.view,ph:G.phase,ti:G.ti,vid:S&&S.vid,n:S&&S.turns&&S.turns.length,opts:document.querySelectorAll('#panel .dqbox .dq,#panel .jcards .jcard').length,m:(document.getElementById('msg')||{}).innerText||'',er:window.__errs}}"
OVER="()=>{var c=document.querySelector('#panel .cue');if(!c)return [];var r=c.getBoundingClientRect().right;return [].filter.call(c.querySelectorAll('.w'),function(w){return w.getBoundingClientRect().right>r-1}).map(function(w){return w.textContent})}"
h=open(O+'/index.html',encoding='utf-8').read(); T=json.loads(re.search(r'const T=(\[.*?\]),TOP=',h,re.S)[1]); S=[(t['c'],s['v'],[l['n'] for l in s['l']]) for t in T for s in t['s']]
SN={};B={};bad=[];ok=0;said=0;tot=0;gone=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); ctx=br.new_context(viewport={'width':390,'height':844}); ctx.add_init_script(INIT); pg=ctx.new_page()
    def stop(r): k=re.sub(r'^https?://([^/]+).*$',r'\1',r.request.url); B[k]=B.get(k,0)+1; r.abort()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'),stop)
    pg.on('response',lambda r: SN.__setitem__(r.url.split('/')[-1],r.status) if 'snd-' in r.url or 'assets/' in r.url else None)
    def hk(r):
        b=open(O+'/'+r.request.url.split('/')[-1],encoding='utf-8').read(); assert b.count(HK)==1; r.fulfill(body=b.replace(HK,EXPOSE+HK,1),content_type='text/html; charset=utf-8')
    pg.route(re.compile(r'.*/p-[A-Z]+\.html'),hk); pg.on('pageerror',lambda e:bad.append('PAGEERR '+str(e)[:200]))
    snap=lambda n: pg.screenshot(path=os.path.join(OUT,n+'.jpg'),type='jpeg',quality=60)
    pg.goto(base+'/index.html'); pg.wait_for_timeout(1200)
    if pi==0:
        snap('0_top'); print('横にはみ出し',pg.evaluate('()=>document.documentElement.scrollWidth-innerWidth')); pg.evaluate('()=>scrollTo(0,620)'); pg.wait_for_timeout(200); snap('0_list')
        pg.evaluate("()=>{var d=document.querySelector('#tHNL');d.open=true;d.scrollIntoView()}"); pg.wait_for_timeout(200); snap('0_hnl')
        b=pg.locator('#tHNL article button[aria-pressed]').first; b.click(); print('戻したい文',repr(pg.input_value('#out'))); b.click(); print('もう一度押すと消える',repr(pg.input_value('#out')))
    for c,v,L in S[pi::pn]:
        want=set(nz(x) for x in L); tot+=len(L); got=set(); fin=0
        for rnd in range(3):
            if want<=got and fin: break
            pg.evaluate("()=>{window.__heard=[];window.__hit='';window.__want={};document.querySelectorAll('details').forEach(d=>d.open=true)}"); pg.evaluate('(w)=>{w.forEach(x=>window.__want[x]=1)}',list(want-got))
            try:
                pg.click('#s_'+v); pg.wait_for_selector('#box iframe',timeout=40000); f=None; t0=time.time(); last='';same=0; started=0; note=''
                while time.time()-t0<170:
                    pg.wait_for_timeout(100); f=next((x for x in pg.frames if x!=pg.main_frame),None)
                    if not f: continue
                    try: st=f.evaluate(STATE)
                    except Exception: continue
                    if not st: continue
                    if st['vid']==v and st['view']=='scene': started=1
                    elif started: fin=1; break
                    if started and st['ph']=='clear' and st['ti']>=st['n']: fin=1; pg.wait_for_timeout(300); break   # 5往復を言い終えて「Clear!」
                    hit=pg.evaluate("()=>window.__hit")
                    if hit:
                        pg.wait_for_timeout(250); ov=f.evaluate(OVER); 
                        if ov: bad.append('はみ出し %s %s'%(v,ov))
                        snap('%s_%d'%(v,[nz(x) for x in L].index(hit))); got.add(hit); pg.evaluate("()=>{delete window.__want[window.__hit];window.__hit=''}"); continue
                    if st['ph']=='opts' and st['opts']:
                        if same==0 or same%12==0: f.evaluate("(i)=>{var b=document.querySelectorAll('#panel .dqbox .dq,#panel .jcards .jcard');var x=b[i%b.length];x&&x.click()}",rnd)
                    elif same%25==24:
                        f.evaluate("()=>{var m=document.getElementById('msg');if(m&&__T.G.phase!=='opts')m.click();var o=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&/^(GO[!！]|OK|▼|Next|つぎへ|とじる)$/.test(x.textContent.trim())})[0];if(o)o.click()}")
                    k=(st['ti'],st['ph'],st['m'],st['opts']); same=same+1 if k==last else 0; last=k
                if st and st['er']: bad.append('%s エラー %s'%(v,st['er'][:2]))
                if not fin: snap('ng_%s_%d'%(v,rnd)); note=json.dumps(st,ensure_ascii=False)[:300]; bad.append('%s 最後まで行かない(%d回目) %s'%(v,rnd+1,note))
            except Exception as ex: bad.append('%s %s'%(v,str(ex)[:200]))
            pg.click('#bBack'); pg.wait_for_timeout(150)
        said+=len(got); ok+=bool(fin); 
        if want-got: bad.append('%s 出なかった文 %s'%(v,sorted(want-got)))
    if pi==0:
        pg.click('#mS'); pg.click('#top_nyc_immig1'); pg.wait_for_selector('#box iframe'); pg.wait_for_timeout(3500); snap('0_silent')
    br.close()
print('通した場面 %d/%d 言えた文 %d/%d'%(ok,len(S[pi::pn]),said,tot)); print('音の読みこみ',SN); print('止めた外への通信',json.dumps(B),'中継',sum(n for k,n in B.items() if 'workers.dev' in k or 'relay' in k))
for b in bad: print('NG',b)
print('失敗',len(bad))
