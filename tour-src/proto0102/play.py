# -*- coding: utf-8 -*-
"""試作ページを実ブラウザ(390px・360px)で開き、にせのマイクで、ルルの誘い→英会話カフェ→もらう→使う→ためす→説明→先生のメニュー→自由な会話→消す→ルルのポケット と、オンのままの場面を通す。play.py <out> <写真の置き場>"""
import json,os,re,sys,time,threading,http.server
from functools import partial
from playwright.sync_api import sync_playwright
O,OUT=os.path.abspath(sys.argv[1]),sys.argv[2];os.makedirs(OUT,exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=O));threading.Thread(target=srv.serve_forever,daemon=True).start();base='http://127.0.0.1:%d'%srv.server_address[1]
INIT=r"""window.__errs=window.__errs||[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},60)};speechSynthesis.cancel=function(){}}catch(e){}
if(window.parent===window){(function(){function FS(){this.k=1}
FS.prototype.start=function(){var me=this;setTimeout(function(){if(!me.k)return;var f=document.querySelector('#box iframe'),d=f&&f.contentDocument;if(me.onaudiostart)me.onaudiostart({});if(!d){return}
 var t=[].map.call(d.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' '),rs=[{transcript:t,confidence:.95}];rs.isFinal=true;if(t&&me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.k&&me.onend)me.onend({})},20)},300)};
FS.prototype.abort=FS.prototype.stop=function(){this.k=0};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})()}"""
ST="()=>({t:(document.querySelector('#msgText')||{}).textContent,vb:[].map.call(document.querySelectorAll('#msgText .vb'),x=>x.textContent),ic:!!(document.querySelector('#vcIcon')||{}).offsetParent,inv:(document.querySelector('.vcinv .q span')||{}).textContent,sch:!!document.querySelector('#sch208:not([hidden]) .opt button'),cue:[].map.call(document.querySelectorAll('.cue .w'),x=>x.textContent).join(' '),vbc:[].map.call(document.querySelectorAll('.cue .w.vbc'),x=>x.textContent),way:(document.querySelector('.vcway')||{}).textContent,menu:[].map.call(document.querySelectorAll('[data-k242]'),x=>x.textContent).join(' / '),use:!!document.querySelector('[data-vc=use]'),ok:!!document.querySelector('#vcOk'),map:!(document.querySelector('#mapView')||{}).hidden,er:window.__errs})"
B={};bad=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for W,HH in ((390,844),(360,740)):
        ctx=br.new_context(viewport={'width':W,'height':HH});ctx.add_init_script(INIT);pg=ctx.new_page()
        def stop(r): k=re.sub(r'^https?://([^/]+).*$',r'\1',r.request.url);B[k]=B.get(k,0)+1;r.abort()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'),stop);pg.on('pageerror',lambda e:bad.append(str(e)[:200]))
        snap=lambda n: pg.screenshot(path=os.path.join(OUT,'p_%s-%d.jpg'%(n,W)),type='jpeg',quality=65)
        pg.goto(base+'/index.html');pg.wait_for_timeout(900);snap('top');print(W,'はみ出し',pg.evaluate('()=>document.documentElement.scrollWidth-innerWidth'))
        fr=lambda: next((x for x in pg.frames if x!=pg.main_frame),None)
        def wait(f,s=60):
            t0=time.time();x=None
            while time.time()-t0<s:
                pg.wait_for_timeout(120);q=fr()
                try: x=q.evaluate(ST) if q else None
                except Exception: x=None
                if x and f(x): return x
                if q and s>100:
                    try: q.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel .dq:not([data-vc]),#panel .jcard,#panel .btn.go'),function(q){return q.offsetParent&&!q.disabled})[0];if(b)b.click()}")
                    except Exception: pass
            return x
        for b,city in (('#get','NBO'),('#lon','LON')):
            if b=='#lon': pg.click('#bBack')
            pg.click(b);x=wait(lambda s:s['inv'],40);print(W,city,'ルルの誘い',x and x['inv'],x and x['er']);snap('inv-'+city)
            if not(x and x['inv']): snap('ng');continue
            fr().click('#wait242 .opt button:nth-child(2)');pg.wait_for_timeout(300);snap('yay-'+city)
            x=wait(lambda s:s['sch'] or 'caf' in s['t'] or s['cue'],40);snap('walkin-'+city)
            if x and x['sch']: print(W,city,'先生を選ぶ画面',fr().evaluate("()=>[].map.call(document.querySelectorAll('#sch208 .opt button'),x=>x.textContent)"));pg.wait_for_timeout(700);snap('pick-'+city);fr().evaluate("()=>{var a=[].slice.call(document.querySelectorAll('#sch208 .opt button'));(a.filter(x=>/Cafe teacher/.test(x.textContent))[0]||a[0]).click()}")
            x=wait(lambda s:s['use'],170);print(W,city,'カフェであいさつ→もらう→使うの選択',bool(x and x['use']),x and x['t'],x and x['er']);snap('choose-'+city)
            if not(x and x['use']): continue
            fr().click('[data-vc=use]');x=wait(lambda s:len(s['vb'])==3 and s['cue']);print(W,'ためす',x and x['vb'],x and x['vbc'],x and x['ic']);snap('try-'+city)
            x=wait(lambda s:s['ok'] and s['t'].endswith('してね'));print(W,'説明',bool(x and x['ok']));snap('how-'+city);fr().click('#vcOk');x=wait(lambda s:s['menu'],30);print(W,'先生のメニューへ',x and x['menu'],x and x['ic'],x and x['er']);snap('menu-'+city)
            if city=='NBO':
                fr().click('[data-k242=free]')
                for _ in range(40):
                    pg.wait_for_timeout(250)
                    if fr().evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#panel button'),q=>q.offsetParent&&q.textContent==='はなす')[0];if(b)b.click();return !!document.querySelector('.ftbox .vcway')}"): break
                x=wait(lambda s:s['way'] and 'カンペなし' in s['way'],40);print(W,'自由な会話の印',x and x['way'],x and x['t']);snap('free')
                fr().click('#vcIcon');pg.wait_for_timeout(200);snap('off');fr().click('#vcToast');pg.wait_for_timeout(500);print(W,'消す→押す→ルルのポケット',fr().evaluate("()=>document.querySelector('#setBody .vctool button').getAttribute('aria-checked')"));snap('bag');fr().click('#setBody .vctool button');print(W,'もう一度オン',fr().evaluate(ST)['ic'])
        for b in pg.query_selector_all('#list button'):
            i=b.get_attribute('id');pg.click('#bBack') if pg.evaluate("()=>document.querySelector('#play').classList.contains('on')") else None
            pg.click('#'+i);x=wait(lambda s:s['vb'] and s['ic'] and (s['vbc'] or s['way']),101);print(W,i,x and x['vb'],x and x['t'],'|',x and x['cue'],x and x['vbc'],x and x['way'],x and x['er']);snap(i)
        ctx.close()
    br.close()
print('外へ出ようとした数',B,'エラー',bad[:5])
