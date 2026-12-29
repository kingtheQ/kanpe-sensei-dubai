"""5都市の試作ページに要る絵と音だけを集める。 pack.py code... → out/a-<組>-n.json, out/index.json, out/tour/assets"""
import os,io,base64,json,re,sys,shutil
from multiprocessing import Pool
from PIL import Image
W0=os.environ.get('NCW','/home/user/nc'); O=W0+'/proto/out/'; PG=dict(mad='madrid',lim='lima',cuz='cusco',mia='miami',dfw='dallas')
DROP=re.compile(r'^(honolulu|hnl|nairobi|nbo|athens|ath|rovaniemi|rvn|rome|rom|doha|doh|sin|nyc|london|lon|lis|zurich|lisbon|bkk|zur|fra|pty|newyork|frankfurt|singapore|bangkok|haneda|hnd|tokyo|sydney)[-_0-9]')
def enc(a):
    f,small=a; d=open(f,'rb').read()
    if len(d)>9000:
        try:
            im=Image.open(io.BytesIO(d)); al='transparency' in im.info or im.mode in('RGBA','LA'); im=im.convert('RGBA' if al else 'RGB')
            if len(d)>30000: im=im.quantize(256,method=2 if al else 0,dither=1).convert('RGBA' if al else 'RGB')
            b=io.BytesIO(); im.save(b,'WEBP',lossless=True,quality=60,method=3)
            if b.tell()<len(d): d=b.getvalue()
        except Exception as e: print(f,e)
    return base64.b64encode(d).decode()
if __name__=='__main__':
    U={}; snd=set(); src={}
    for c in sys.argv[1:]:
        A=W0+'/s_%s/tour/assets/'%c; h=open(W0+'/s_%s/tour/%s/index.html'%(c,PG[c]),encoding='utf-8').read(); toks=set(re.findall(r"[A-Za-z0-9_@.-]+",h))
        for d,_,fs in os.walk(A,followlinks=True):
            for f in fs:
                p=os.path.join(d,f); r=os.path.relpath(p,A)
                if r.startswith('art/'):
                    if '/' not in r[4:] and DROP.match(f): continue
                    st=f.rsplit('.',1)[0]
                    if not(f in toks or st in toks or r.startswith(('art/words/','art/mouth','art/carl','art/teacher'))): continue
                    U.setdefault(r[4:],set()).add(c); src[r[4:]]=p
                elif r.startswith(('amb/','mapmusic/','snd/','song/')) and (f in toks or f.rsplit('.',1)[0] in toks): snd.add(r); src[r]=p
    K=sorted(U); os.makedirs(O,exist_ok=True)
    with Pool(4) as P: R=dict(zip(K,P.map(enc,[(src[k],0) for k in K],8)))
    G={}
    for k in K: G.setdefault(list(U[k])[0] if len(U[k])==1 and len(sys.argv)>2 or k.startswith(tuple(p+'-nc-' for p in PG.values())) else 'common',{})[k]=R[k]
    for f in os.listdir(O):
        if f.startswith('a-'): os.remove(O+f)
    IDX={}
    for g in G:
        n=0;s=0;c={}
        def fl():
            json.dump(c,open(O+'a-%s-%d.json'%(g,n),'w'),separators=(',',':'))
            for k in c: IDX[k]='%s-%d'%(g,n)
        for k,b in G[g].items():
            if s+len(b)>12e6 and c: fl();n+=1;s=0;c={}
            c[k]=b;s+=len(b)
        fl()
    json.dump(IDX,open(O+'index.json','w'),separators=(',',':'))
    for r in snd: os.makedirs(os.path.dirname(O+'tour/assets/'+r),exist_ok=True); shutil.copyfile(src[r],O+'tour/assets/'+r)
    print(len(K),'絵',{f:round(os.path.getsize(O+f)/1e6,1) for f in sorted(os.listdir(O)) if f.startswith('a-')},'音',len(snd),round(sum(os.path.getsize(O+'tour/assets/'+r) for r in snd)/1e6,1))
