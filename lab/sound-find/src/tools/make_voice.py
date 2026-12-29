"""lines.json を Kokoro v1.0(Apache-2.0)の合成音声で mp3 にする。だれかの声の録音・コピーではない。使い方: make_voice.py <Kokoroのフォルダ> <ear.js> <net.json>
物の声は、2つの音がはっきり分かれる声を選んだ(pick.js)。口の絵を合わせるため、母音が始まって終わる時刻を times.json に書く"""
import sys,os,json,re,subprocess,numpy as np,onnxruntime as ort
from multiprocessing import Pool
D=sys.argv[1];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');O=H+'/voice';R=24000
TOK={}
for l in open(D+'/tokens.txt',encoding='utf-8'):
    k=l.rstrip('\n').rsplit(' ',1);TOK[k[0] if k[0] else ' ']=int(k[1])
VO=np.fromfile(D+'/voices.bin',dtype=np.float32).reshape(-1,510,1,256);LX={}
for l in open(D+'/lexicon-us-en.txt',encoding='utf-8'):
    a=l.rstrip('\n').split(' ');LX.setdefault(a[0],''.join(a[1:]))
V=dict(a=(11,.82),b=(0,.82),uncle=(16,.95),girl=(5,.95),frog=(18,1.0),magic=(10,.95),mom=(22,.95));OV={'a':'ɐ','ta':'tə','da':'dˈɑ','haha':'hɑhˈɑ','oh':'ˈO','wow':'wˈW'}
def ph(t):
    o=[]
    for w in re.findall(r"[A-Za-z']+|[.,!?]",t):
        if w in '.,!?':o[-1]+=w;continue
        o.append(OV.get(w.lower()) or LX[w.lower()])
    return ' '.join(o)
S=None
def one(j):
    global S
    n,(sp,t)=j
    if S is None:o=ort.SessionOptions();o.intra_op_num_threads=1;S=ort.InferenceSession(D+'/model.onnx',o)
    v,s=V[sp];p=ph(t);ids=[TOK[c] for c in p];a=S.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':VO[v][len(ids)],'speed':np.array([s],np.float32)})[0].reshape(-1).astype(np.float64)
    e=np.where(np.abs(a)>.012*np.abs(a).max())[0];a=a[max(0,e[0]-400):e[-1]+1200];a[-600:]*=np.linspace(1,0,600);a/=np.sqrt(np.mean(a[np.abs(a)>.05*np.abs(a).max()]**2));a=np.clip(a*.14,-.97,.97)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','48k',f'{O}/{n}.mp3'],input=a.astype(np.float32).tobytes(),check=True);return n,round(len(a)/R,2),p
if __name__=='__main__':
    L=json.load(open(H+'/lines.json'))
    with Pool(4) as P:Q=P.map(one,L.items())
    print(len(Q),'本',sum(q[1] for q in Q),'秒')
    r=subprocess.run(['node',H+'/tools/times.js',sys.argv[2],sys.argv[3],H],capture_output=True,text=True);print(r.stdout,r.stderr[-800:])
