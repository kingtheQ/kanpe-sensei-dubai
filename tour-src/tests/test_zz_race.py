# 作業用: main のCIの16番目が落ちる原因の再現(古い読み方と新しい読み方を30回ずつ)
import os,re,sys
sys.path.insert(0,'tour-src/tests')
src=open('tour-src/tests/test_doha023.py',encoding='utf-8').read()
exec(compile(src[:src.index('def main():')],'x','exec'))
srv=serve(ROOT);base='http://127.0.0.1:%d'%srv.server_address[1]
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    for how in ('old','new'):
        ng=0;msg=''
        for k in range(40):
            ctx=br.new_context();ctx.add_init_script(INIT);p=ctx.new_page();p.route(re.compile(r'/world/'),lambda r:r.continue_());p.goto(base+'/tour/doha/index.html');p.wait_for_timeout(300)
            try:
                with p.expect_navigation(timeout=20000):
                    p.evaluate("()=>{setTimeout(function(){location.href='../../world/?map=1'},200)}")
                    t1=time.time()
                    while time.time()-t1<6:p.evaluate("()=>{if(location.pathname.indexOf('/world/')>=0)throw new Error('x')}");p.wait_for_timeout(k%8)
            except Exception as e:pass
            try:
                if how=='new':settled(p)
                a=p.url;w=p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-world-v1')||'null')");s=p.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'null')")
            except Exception as e:ng+=1;msg=str(e)[:120]
            url=p.url;ctx.close()
        print('NG' if how=='new' and ng else 'FAIL-RATE',how,ng,'/40',msg,url,flush=True)
