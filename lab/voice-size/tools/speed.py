import json, threading, http.server, socketserver, functools, time
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/work/serve')
class Q(H.func):
    def log_message(self,*a): pass
H=functools.partial(Q,directory='/home/claude/work/serve')
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.ThreadingTCPServer(('127.0.0.1',8765),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
open('/home/claude/work/serve/t.html','w').write('<html><body>t</body></html>')
PROF={'Fast4G':(1125000,170),'Slow4G':(200000,150),'3G':(50000,400)}
JS="""async (a)=>{const [dir,ext,n,conc]=a;const ac=new (window.AudioContext||window.webkitAudioContext)();
 const t0=performance.now();
 // 1) first line: fetch + decode
 let r=await fetch(`/${dir}/000.${ext}?c=${Math.random()}`);let b=await r.arrayBuffer();const t1=performance.now();
 const buf=await ac.decodeAudioData(b);const t2=performance.now();
 // 2) whole city pack fetch (parallel conc), no decode
 const T=performance.now();let i=0,bytes=0;
 async function w(){while(i<n){const k=i++;const rr=await fetch(`/${dir}/${String(k).padStart(3,'0')}.${ext}?c=${Math.random()}`);bytes+=(await rr.arrayBuffer()).byteLength}}
 await Promise.all(Array.from({length:conc},w));const T2=performance.now();
 // 3) decode cost of 20 files (cached)
 const D=performance.now();for(let k=0;k<20;k++){const rr=await fetch(`/${dir}/${String(k).padStart(3,'0')}.${ext}`);await ac.decodeAudioData(await rr.arrayBuffer())}const D2=performance.now();
 return {first_fetch:t1-t0,first_decode:t2-t1,line_sec:buf.duration,pack_ms:T2-T,pack_bytes:bytes,dec20_ms:D2-D}}"""
out=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for pn,(bps,lat) in PROF.items():
        for d,ext in [('opus24','ogg'),('mp3_48','mp3'),('mp3_96','mp3'),('mp3_192_48k','mp3')]:
            full=(pn=='Fast4G') or (pn=='Slow4G' and d in('opus24','mp3_48')) or (pn=='3G' and d=='opus24')
            ctx=br.new_context(); pg=ctx.new_page(); pg.goto('http://127.0.0.1:8765/t.html')
            cdp=ctx.new_cdp_session(pg); cdp.send('Network.enable'); cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
            cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':lat,'downloadThroughput':bps,'uploadThroughput':bps})
            n=190 if full else 0
            r=pg.evaluate(JS,[d,ext,n,6]); r.update(profile=pn,fmt=d); out.append(r)
            open('/home/claude/work/speed.log','a').write(pn+' '+d+' '+json.dumps(r)+'\n'); print(pn,d,{k:round(v,1) for k,v in r.items() if isinstance(v,(int,float))},flush=True); ctx.close()
    br.close()
json.dump(out,open('/home/claude/work/speed.json','w'))
