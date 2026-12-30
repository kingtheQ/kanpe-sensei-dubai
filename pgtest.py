import sys; from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w,h in((412,780),(360,640)):
        p=b.new_context(viewport={'width':w,'height':h}).new_page(); er=[]; p.on('pageerror',lambda e:er.append(str(e))); p.goto('file:///home/runner/work/kanpe-sensei-dubai/kanpe-sensei-dubai/pg_index.html'); p.wait_for_timeout(900)
        p.screenshot(path='/tmp/shots/pg%d-a.jpg'%w,type='jpeg',quality=60); p.click('#b0'); p.wait_for_timeout(200); p.screenshot(path='/tmp/shots/pg%d-b.jpg'%w,type='jpeg',quality=60)
        n=0;bad=[]
        for g in range(p.evaluate("document.querySelectorAll('#sel option').length")):
            p.select_option('#sel',str(g))
            for k in range(int(p.inner_text('#no').split('/')[1])):
                p.click('#b%d'%(k%2)); r=p.evaluate("()=>{const c=document.getElementById('cue'),W=[...c.querySelectorAll('.w')].map(w=>w.getBoundingClientRect()),C=c.getBoundingClientRect();return [document.documentElement.scrollWidth<=innerWidth,Math.max(...W.map(r=>r.right))<=C.right+1,document.documentElement.scrollHeight<=innerHeight+1,c.scrollHeight<=c.clientHeight+1]}"); n+=1
                if not all(r): bad.append((g,k,r))
                p.click('#nx') if k+1<int(p.inner_text('#no').split('/')[1]) else None
        p.select_option('#sel','20'); p.wait_for_timeout(200); p.screenshot(path='/tmp/shots/pg%d-c.jpg'%w,type='jpeg',quality=60)
        print('page',w,h,'n',n,'bad',len(bad),bad[:5],'err',er[:2])
    b.close()
