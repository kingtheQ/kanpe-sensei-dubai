import json,os,re,sys
ROOT,OUT,TAG=sys.argv[1:4]
sys.dont_write_bytecode=True
S=open('/tmp/ui.py',encoding='utf-8').read()
pre=S[S.index('HOOK = '):S.index("srv = serve(ROOT)")]
sys.path.insert(0,os.path.join(ROOT,'tour-src','tests','flow025'))
from play import serve
from playwright.sync_api import sync_playwright
exec(pre)
srv=serve(ROOT);BASE='http://127.0.0.1:%d'%srv.server_address[1]
AF=TAG=='after'
# (名前, ページ, 行き先, 話題before, 話題after, 国, 場面)
ENC=[('1-rvn-post','rovaniemi','rpost','fruit','','irl'),('5-rome-market','rome','mmarket','fruit','fruit','nzl'),('6-sydney-hotel','sydney','shotel','umbrella','','can'),('8-london-park','london','uwalk','menu','grass','gbr')]
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    def op(city,trip):
        ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script(INIT)
        if trip:ctx.add_init_script(TRIPST)
        pg=ctx.new_page();pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'),lambda r:r.abort())
        def hk(route):
            x=route.fetch();route.fulfill(response=x,body=x.text().replace(HOOK,"window.__T={ev:function(s){return eval(s)}};"+HOOK,1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'),hk)
        pg.goto(BASE+'/tour/%s/index.html?%s'%(city,'ev=off&fr=quiet&mr=0' if trip else 'check=1'));pg.wait_for_function('!!window.__T');pg.wait_for_timeout(900);return ctx,pg
    ev=lambda pg,s:pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}",s)
    def shot(pg,n):pg.screenshot(path='%s/%s-%s.jpg'%(OUT,n,TAG),type='jpeg',quality=72)
    for n,city,dest,tb,ta,nat in ENC:
        if n.startswith('7'):continue
        ctx,pg=op(city,False);t=ta if AF else tb
        print(n,ev(pg,"(function(){try{showMap()}catch(e){}G.view='map';return ENC.stranger(%s,{nat:'%s',topic:'%s'})})()"%(json.dumps(dest or None),nat,t)))
        for _ in range(60):
            if ev(pg,"G.phase==='opts'&&!!document.querySelector('#panel .dq')"):break
            ev(pg,"(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click()})()");pg.wait_for_timeout(200)
        ev(pg,"(function(){var S=G.scene,T=S.turns[0],o=T.opts.filter(function(x){return x.k==='can'})[0];ENC.branch(S,T,o);G.ti=1;evOpts(S.turns[1])})()");pg.wait_for_timeout(900)
        print(n,ev(pg,"[ENC.cur().topic,ENC.cur().info.bg,G.scene.turns[1].npc]"));shot(pg,n);ctx.close()
    ctx,pg=op('rovaniemi',True);ev(pg,START%'rvn_post2');pg.wait_for_timeout(6000);shot(pg,'2-pen')
    ev(pg,LAST)
    try:pg.wait_for_selector('.sr-u212',timeout=2500);pg.wait_for_timeout(900)
    except Exception:print('no card after traveler')
    shot(pg,'3-after-traveler');ctx.close()
    ctx,pg=op('rovaniemi',True);ev(pg,START%'rvn_post1');pg.wait_for_timeout(6000);ev(pg,LAST)
    try:pg.wait_for_selector('.sr-u212',timeout=15000);pg.wait_for_timeout(900)
    except Exception:print('no card after clerk')
    shot(pg,'4-after-clerk');ctx.close();br.close()
