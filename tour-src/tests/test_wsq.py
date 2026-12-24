import os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(HERE,'..','..'));sys.path.insert(0,os.path.join(HERE,'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
OUT=os.path.join(ROOT,'ci-results','ws');os.makedirs(OUT,exist_ok=True)
HOOK="requestAnimationFrame(frame);\n})();"
P={'nbo':'','doh':'doha/','rvn':'rovaniemi/','ath':'athens/','rom':'rome/','zur':'zurich/','fra':'frankfurt/','lon':'london/','lis':'lisbon/','nyc':'newyork/','hnl':'honolulu/','syd':'sydney/','sin':'singapore/','bkk':'bangkok/'}
srv=serve(ROOT);B='http://127.0.0.1:%d'%srv.server_address[1]
JS="""([v,who])=>{var ev=__T.ev;ev("try{showMap()}catch(e){};G.view='map';window.__pk=WK1222.pick;");ev("WK1222._D().w.forEach(function(w){w.g0=w.g0||w.g;w.g=w.k==='"+who+"'?(WK1222._D().st[DLG['"+v+"'].sp]||'m'):'x'})");
 ev("(function(){var p=null;Object.keys(PBY).forEach(function(k){if(!p&&PBY[k].v&&PBY[k].v.length)p=PBY[k]});startVid(p,'"+v+"','stalk')})()")}"""
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    def shot(html,v,who,name):
        ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}window.__CARL_OFF=1;")
        pg=ctx.new_page()
        def hk(r):
            if '127.0.0.1' not in r.request.url: return r.abort()
            if '.html' in r.request.url:
                x=r.fetch();return r.fulfill(response=x,body=x.text().replace(HOOK,"window.__T={ev:function(s){return eval(s)}};"+HOOK,1))
            r.continue_()
        pg.route('**/*',hk);pg.goto(B+'/tour/'+html+'?check=1');pg.wait_for_timeout(1000)
        pg.evaluate(JS,[v,who]);pg.wait_for_timeout(5500);pg.screenshot(path=os.path.join(OUT,name+'.png'),clip={'x':0,'y':0,'width':390,'height':300})
        print(name,pg.evaluate("()=>__T.ev('JSON.stringify([G.scene&&G.scene.vid,G.scene&&G.scene.wk1222&&G.scene.wk1222.last])')"));ctx.close()
    for who in ('gshirt','pshirt','yjacket'):
        shot('doha/old1225.html','doh_chat2',who,'0old-doh-'+who);shot('doha/index.html','doh_chat2',who,'1new-doh-'+who)
    for c in P: shot(P[c]+'index.html',c+'_chat2','yjacket','c-'+c)
