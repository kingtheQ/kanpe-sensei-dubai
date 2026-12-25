import sys,os,json,base64,threading,functools,http.server,subprocess
from playwright.sync_api import sync_playwright
V=sys.argv[1];R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();O='http://127.0.0.1:%d'%srv.server_port
JS=r"""async V=>{
const EN=["What made me happy was Lulu taking my hand and showing me the sea.","It was so beautiful.","I was surprised when a big elephant walked right next to me.","I couldn't say a word.","I can't wait to climb a mountain with Lulu next week."],MAP=[0,0,1,1,2],EX=EN.map(s=>s.replace(/\.$/,'!'));
const ctx=new OfflineAudioContext(1,24000,24000),C={};for(const m of ['flat','live'])C[m]=await Promise.all(['joy','wow','hope'].map(async k=>MVCORE.trimSilence((await ctx.decodeAudioData(await(await fetch('/fx/'+V+'-'+m+'-'+k+'.wav')).arrayBuffer())).getChannelData(0),24000,.02)));
const gap=new Float32Array(7200),cat=(...a)=>MVCORE.concat(a.flatMap(x=>[x,gap])),cut=(x,s)=>x.subarray(0,s*24000|0);
const m=await import('/ptts/index.js'),t=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});await t.load();
const L=C.live,F=C.flat,short=L.map(x=>cut(x,2.4)),pr=(x,st)=>MVCORE.prepRef(x,24000,st);
const all=x=>{const p=pr(cat(...x),1.3);return [p,p,p]};
const tail=(o,x,st)=>{const e=MVCORE.stretch(x,24000,st),r=cat(...o),n=Math.max(0,24000*9.8-e.length-gap.length)|0;return {pcm:MVCORE.concat([r.subarray(Math.max(0,r.length-n)),gap,e]),rate:24000}};
const K={A_flat_old:[all(F),EN],B_live_old:[all(L),EN],C_each13:[L.map(x=>pr(x,1.3)),EN],D_each10:[L.map(x=>pr(x,1)),EN],E_each115:[L.map(x=>pr(x,1.15)),EN],F_short13:[short.map(x=>pr(x,1.3)),EN],G_shorttail:[short.map((x,i)=>tail(short.filter((_,k)=>k!==i),x,1.15)),EN],H_each115ex:[L.map(x=>pr(x,1.15)),EX]};
const out=[];for(const k in K){const [rf,en]=K[k],a=performance.now(),v=[];for(const p of rf)v.push(p===rf[0]&&v.length?v[0]:await t.cloneVoice(p.pcm.slice(),{inputSampleRate:24000}));const c=performance.now()-a;for(let i=0;i<en.length;i++){const ch=[],b=performance.now();await t.generate(en[i],{voice:v[MAP[i]],onChunk:x=>ch.push(new Float32Array(x))});const raw=MVCORE.concat(ch),y=MVCORE.paceOut(raw,24000,MVCORE.wordsOf(en[i]),150),q=new Int16Array(y.pcm.length);for(let j=0;j<q.length;j++)q[j]=Math.max(-1,Math.min(1,y.pcm[j]))*32767;let s='';const u=new Uint8Array(q.buffer);for(let j=0;j<u.length;j+=24576)s+=btoa(String.fromCharCode.apply(null,u.subarray(j,j+24576)));out.push([k,i,s,Math.round(performance.now()-b),Math.round(c),+(raw.length/24000).toFixed(2),Math.round(y.before)])}}return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);g=b.new_page();open(R+'/x.html','w').write('<script src="/lab/myvoice-en/core.js"></script>');g.set_default_timeout(900000);g.goto(O+'/x.html');r=g.evaluate(JS,V)
for k,i,s,ms,c,sec,w in r:
    print('EXP',json.dumps([k,i,ms,c,sec,w]));m=subprocess.run(['ffmpeg','-loglevel','error','-f','s16le','-ar','24000','-ac','1','-i','-','-b:a','64k','-f','mp3','-'],input=base64.b64decode(s),capture_output=True).stdout;z=base64.b64encode(m).decode()
    for n in range(0,len(z),30000):print('SHOT64|%s_%d|%03d|%s'%(k,i,n//30000,z[n:n+30000]))
