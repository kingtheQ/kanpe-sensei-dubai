import json,sys,re,base64,zlib,numpy as np
from kokoro import KPipeline
sh,of=int(sys.argv[1]),int(sys.argv[2]); L=json.load(open('stress_lines.json')); R=24000
P={'a':KPipeline(lang_code='a',repo_id='hexgrad/Kokoro-82M')}
def f0(x):
    if len(x)<720: return 0
    best=0
    for i in range(0,len(x)-720,240):
        s=x[i:i+720]-x[i:i+720].mean(); e=(s*s).sum()
        if e<1e-3: continue
        ac=np.correlate(s,s,'full')[719:]; lo,hi=60,340; k=lo+int(np.argmax(ac[lo:hi]))
        if ac[k]>.45*ac[0]: best=max(best,R/k)
    return best
out=[]
def run(i,y,v):
    t=y.replace('*',''); n=0
    for r in P['a'](t,voice=v,speed=1,split_pattern=None):
        a=r.audio.numpy().astype(np.float64) if hasattr(r.audio,'numpy') else np.asarray(r.audio,float)
        for k in r.tokens:
            if not re.search('[A-Za-z0-9]',k.text) or k.start_ts is None or k.end_ts is None: continue
            s,e=int(k.start_ts*R),int(k.end_ts*R); x=a[s:e]
            if len(x)<200: out.append([i,v[:2],k.text,k.phonemes or '',round(k.end_ts-k.start_ts,3),-99,0]); continue
            m=len(x)//240; fr=np.sqrt((x[:m*240].reshape(m,240)**2).mean(1)+1e-9) if m else np.array([1e-4])
            out.append([i,v[:2],k.text,k.phonemes or '',round(k.end_ts-k.start_ts,3),round(20*np.log10(fr.max()),1),round(f0(x))])
for i,y in enumerate(L):
    if i%of!=sh: continue
    try:
        run(i,y,'af_heart')
        if (i//of)%4==0: run(i,y,'am_michael')
    except Exception as e: print('ERR',i,str(e)[:100])
s=base64.b64encode(zlib.compress(json.dumps(out,ensure_ascii=False,separators=(',',':')).encode(),9)).decode()
print('### words',len(out))
for i in range(0,len(s),6000): print('SHOT64|v%02d.z|%d|%s'%(sh,i//6000,s[i:i+6000]))
