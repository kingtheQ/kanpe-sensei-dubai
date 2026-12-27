import sys,os,json,threading,functools,http.server
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=json.loads(sys.argv[1])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Cross-Origin-Opener-Policy','same-origin');s.send_header('Cross-Origin-Embedder-Policy','credentialless');super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();O='http://127.0.0.1:%d'%srv.server_port
JS="""async([th,fast])=>{const ctx=new OfflineAudioContext(1,24000,24000),x=(await ctx.decodeAudioData(await(await fetch('/fx/j.wav')).arrayBuffer())).getChannelData(0);const m=await import('/ptts/index.js');
if(fast){const W=window.Worker;window.Worker=function(u,o){return new W('/lab/crystal-ball/fast.js',o)}}
const t=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:th});let a=performance.now();await t.load();const o={th,fast,load:Math.round(performance.now()-a),clone:{}};let v;
for(const s of [10,6]){const p=MVCORE.prepRef(x.subarray(0,s/1.3*24000|0),24000,1.3);a=performance.now();v=await t.cloneVoice(p.pcm.slice(),{inputSampleRate:24000});o.clone[s]=Math.round(performance.now()-a);a=performance.now();const g=await t.generate("I had ramen with my friend yesterday, and it was so good. The soup was hot, and we talked for a long time.",{voice:v});o['g'+s]={sec:g.audioDuration,ms:Math.round(performance.now()-a),lm:Math.round(g.lm/g.fr),dec:Math.round(g.dec/g.fr),rtf:+((performance.now()-a)/1000/g.audioDuration).toFixed(2)}}return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);c=b.new_context();g=c.new_page();open(R+'/x.html','w').write('<script src="/lab/myvoice-en/core.js"></script>');g.set_default_timeout(400000)
    for a in A:
        g.goto(O+'/x.html')
        try:print('EXP',json.dumps(g.evaluate(JS,a)),flush=True)
        except Exception as e:print('EXP fail',a,str(e)[:300],flush=True)
