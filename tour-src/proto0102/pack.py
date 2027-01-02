# 絵と音をまとめる: pack.py <リポジトリの根> <作業の置き場>
import os,io,sys,base64,json,re,shutil,collections
from multiprocessing import Pool
from PIL import Image
A=os.path.abspath(sys.argv[1])+'/tour/assets/'; O=os.path.abspath(sys.argv[2])+'/out/'; os.makedirs(O,exist_ok=True)
P=[('NBO','nairobi|safari|market|java|artcaffe|nbo'),('DOH','doha|dqa|doh'),('RVN','rovaniemi|lapland|rvn'),('ATH','athens|ath'),('FCO','rome|rom'),('ZRH','zurich|zur'),('FRA','frankfurt|fra'),('LON','london|lon'),('LIS','lisbon|lis'),('JFK','newyork|nyc'),('HNL','honolulu|hnl'),('SYD','sydney|syd'),('SIN','singapore|sin'),('BKK','bangkok|pattaya|pty|bkk')]
def grp(r):
    b=os.path.basename(r)
    for c,x in P:
        if re.match('(?:%s)[-_0-9]'%x,b): return c
    return 'common'
def enc(r):
    d=open(A+'art/'+r,'rb').read()
    if len(d)>9000 and max(Image.open(io.BytesIO(d)).size)<16383:
        try:
            im=Image.open(io.BytesIO(d)); al='transparency' in im.info or im.mode in('RGBA','LA'); im=im.convert('RGBA' if al else 'RGB')
            if len(d)>30000: im=im.quantize(256,method=2 if al else 0,dither=1).convert('RGBA' if al else 'RGB')
            b=io.BytesIO(); im.save(b,'WEBP',lossless=True,quality=50,method=2)
            if b.tell()<len(d): d=b.getvalue()
        except Exception as e: print(r,e)
    return r,base64.b64encode(d).decode()
def snd():
    PF=dict((x.split('|')[-1],c) for c,x in P); S=collections.defaultdict(dict)
    for d in ('amb','mapmusic','snd'):
        for f in os.listdir(A+d): S[PF.get(re.split('[-.]',f)[0],'common')][d+'/'+f]=base64.b64encode(open(A+d+'/'+f,'rb').read()).decode()
    for c in [c for c in S if c in ('common','NBO','JFK','HNL','LON','SIN')]: json.dump(S[c],open(O+'snd-%s.json'%c,'w'),separators=(',',':'))
    print('音',{c:len(S[c]) for c in S},sorted(S['common']))
if __name__=='__main__' and sys.argv[3:]==['snd']: snd(); sys.exit()
if __name__=='__main__':
    L=[os.path.relpath(os.path.join(d,f),A+'art') for d,_,fs in os.walk(A+'art') for f in fs]
    L.sort(key=lambda r:-os.path.getsize(A+'art/'+r)); G=collections.defaultdict(dict)
    USE=set(('common NBO JFK HNL LON SIN').split()); L=[r for r in L if grp(r) in USE]
    with Pool(os.cpu_count()) as p:
        for r,b in p.imap_unordered(enc,L,2): G[grp(r)][r]=b
    IDX={}
    for f in os.listdir(O):
        if f.startswith('a-'): os.remove(O+f)
    for g in G:
        n=0;s=0;c={}
        def fl():
            json.dump(c,open(O+'a-%s-%d.json'%(g,n),'w'),separators=(',',':'))
            for k in c: IDX[k]='%s-%d'%(g,n)
        lim=5e6 if g=='common' else 12e6
        for k in sorted(G[g]):
            b=G[g][k]
            if s+len(b)>lim and c: fl();n+=1;s=0;c={}
            c[k]=b;s+=len(b)
        fl()
    json.dump(IDX,open(O+'index.json','w'),separators=(',',':'))
    snd()
    print({f:round(os.path.getsize(O+f)/1e6,1) for f in sorted(os.listdir(O)) if f.endswith('.json')},sum(os.path.getsize(O+f) for f in os.listdir(O) if f.endswith('.json'))/1e6)
