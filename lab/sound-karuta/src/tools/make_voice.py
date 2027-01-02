"""lines.json の文(ルルの読み上げ)と単語(お手本)を、Kokoro v1.0(Apache-2.0)の合成音声で mp3 にする。だれかの声の録音・コピーではない。
使い方: make_voice.py <Kokoroのフォルダ>   語の始まりの時刻(ミリ秒)は、合成のときの音の長さから出して times.json に書く。声のファイルはリポジトリに入れない(.gitignore)"""
import sys,os,json,re,subprocess,numpy as np,onnxruntime as ort
D=sys.argv[1];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');R=24000;FR=600
TOK={}
for l in open(D+'/tokens.txt',encoding='utf-8'):
    k=l.rstrip('\n').rsplit(' ',1);TOK[k[0] if k[0] else ' ']=int(k[1])
VO=np.fromfile(D+'/voices.bin',dtype=np.float32).reshape(-1,510,1,256);LX={}
for l in open(D+'/lexicon-us-en.txt',encoding='utf-8'):
    a=l.rstrip('\n').split(' ');LX.setdefault(a[0],''.join(a[1:]))
OV={'a':'ɐ','lulu':'lˈulu','fries':'fɹˈIz',"grandpa's":'ɡɹˈændpɑz'};V,SP,PI=3,.8,1.1          # ルルの声(電話の試作と同じ番号と高さ)。読み上げは少しゆっくり
S=ort.InferenceSession(D+'/model.onnx')
def make(t,sp,f,V=V,PI=PI):
    ws=re.findall(r"[A-Za-z']+[.,!?]*",t);p='';at=[]
    for w in ws:
        if p:p+=' '
        at.append(len(p));b=re.sub(r'[.,!?]','',w).lower();p+=(OV.get(b) or LX[b])+w[len(b):]
    ids=[TOK[c] for c in p]
    a,d=S.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':VO[V][len(ids)],'speed':np.array([sp/PI],np.float32)})
    a=a.reshape(-1).astype(np.float64);d=d.reshape(-1);assert len(d)==len(ids)+2 and int(d.sum())*FR==len(a),(len(d),len(ids),d.sum()*FR,len(a))
    st=np.concatenate([[0],np.cumsum(d)])*FR;on=[st[1+i] for i in at]
    e=np.where(np.abs(a)>.012*np.abs(a).max())[0];c=max(0,e[0]-500);a=a[c:e[-1]+1500];a[-700:]*=np.linspace(1,0,700)
    a=np.interp(np.arange(0,len(a)-1,PI),np.arange(len(a)),a);a/=np.sqrt(np.mean(a[np.abs(a)>.05*np.abs(a).max()]**2));a=np.clip(a*.13,-.97,.97)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','40k',H+'/voice/'+f+'.mp3'],input=a.astype(np.float32).tobytes(),check=True)
    return [max(0,round((x-c)/PI/R*1000)) for x in on],round(len(a)/R*1000)
os.makedirs(H+'/voice',exist_ok=True);rd=lambda f:json.load(open(H+'/'+f,encoding='utf-8'));B=rd('battles.json');L=rd('lines.json')+[x for b in B for x in b['L'] if isinstance(x,dict)];T={}
for x in L:T[x['id']]=make(x['t'],SP,x['id'])
W=sorted({w[0].lower() for x in L for w in x['S'].values()})
for w in W:T['w_'+w]=make(w+'.',.82,'w_'+w)
for b in B:          # 相手の台詞(声は相手ごと)
    Q=b['say']['in']+[b['say']['win'],b['say']['lose']]
    for i,(t,_) in enumerate(Q):T[f"{b['id']}_{'in%d'%i if i<len(Q)-2 else ('win','lose')[i-len(Q)+2]}"]=make(t,1,f"{b['id']}_{'in%d'%i if i<len(Q)-2 else ('win','lose')[i-len(Q)+2]}",b['v'],1)
json.dump(T,open(H+'/times.json','w'),separators=(',',':'));print(len(T),'本',round(sum(v[1] for v in T.values())/1000),'秒')
