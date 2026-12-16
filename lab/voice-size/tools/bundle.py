import json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
H=functools.partial(Q,directory='/home/claude/work/serve')
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.ThreadingTCPServer(('127.0.0.1',8766),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
PROF={'Fast4G':(1125000,170),'Slow4G':(200000,150),'3G':(50000,400)}
JS="""async (n)=>{const t=performance.now();const r=await fetch('/bundle_'+n+'.bin?c='+Math.random());const b=await r.arrayBuffer();return [performance.now()-t,b.byteLength]}"""
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox'])
    for pn,(bps,lat) in PROF.items():
        for d in ['opus24','mp3_48','mp3_96','mp3_192_48k']:
            if pn=='3G' and d not in('opus24','mp3_48'): continue
            ctx=br.new_context(); pg=ctx.new_page(); pg.goto('http://127.0.0.1:8766/t.html')
            cdp=ctx.new_cdp_session(pg); cdp.send('Network.enable'); cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
            cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':lat,'downloadThroughput':bps,'uploadThroughput':bps})
            ms,by=pg.evaluate(JS,d); open('/home/claude/work/bundle.log','a').write(json.dumps([pn,d,round(ms),by])+'\n'); ctx.close()
    br.close()
