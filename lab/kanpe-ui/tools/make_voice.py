# -*- coding: utf-8 -*-
"""デモの声と、語ごとの時刻を作る。声は合成(Kokoro-82M v1.0・Apache-2.0、声 am_fenrir)。本人の声・録音・中継は使わない。
使い方: python3 lab/kanpe-ui/tools/make_voice.py <モデルの置き場(k.onnx と voices.bin)>   (要る物: onnx onnxruntime numpy kokoro-onnx ffmpeg)
  モデル: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 の kokoro-v1.0.onnx(→k.onnx) と voices-v1.0.bin(→voices.bin)
時刻: 語の始まりと終わり=モデルが音ごとに決めた長さ(75ms の補正つき)。強い語の拍=強い母音の始まりを、音の図(スペクトログラム)で読んだ値(BEAT。読み取りの幅は約±20ms)。
案E の声: make_voice.py <モデルの置き場> --long / --mid で、その声の .ogg と timing-*.json だけを作る(ほかの声は作り直さない。要る物に praat-parselmouth を足す)。
  --long のばす声=同じ声の、強い母音の区間だけを長くする(高さと、ほかの音の長さは変えない)。のばす量は LONG。
  --mid 少しのばす声=強い母音を1.4倍。はっきり大げさに話すよう頼まれた話者12人の、母音ののび(Lam ほか 2012: 張った母音 116→169ms、ゆるい母音 83→114ms)に合わせた。
  --chunk 弱い塊だけの声(CHUNK。2026-12-31 キング「弱い塊だけを切り取って聞ける形」)。1つの塊に2本: cN=ふつうの声の文から、その所だけを切り取った音(本当の速さ) /
    cNs=同じ声に同じ文を半分の速さで言わせて、同じ所を切り取った音(つぶれた読みのまま、ゆっくり)。どちらも大きさだけ、ほかの声とそろえた。timing-chunk.json は塊の頭を0とした、語ごとの時刻。
  ふつうの声は A〜D と同じ声。was going to は、3つの声とも、つぶした読み(wəz ɡənə)のまま。"""
import sys
KK=sys.argv[1] if len(sys.argv)>1 else '.'
import onnx,onnxruntime as ort,numpy as np,json,os,subprocess
from kokoro_onnx.tokenizer import Tokenizer
if not os.path.exists(KK+'/kd.onnx'):
    m=onnx.load(KK+'/k.onnx'); m.graph.output.append(onnx.helper.make_empty_tensor_value_info('/encoder/Clip_output_0')); onnx.save(m,KK+'/kd.onnx')
S=ort.InferenceSession(KK+'/kd.onnx'); V=np.load(KK+'/voices.bin'); TK=Tokenizer().vocab
# 語ごとの音(弱い語は弱い形)。was going to は綴りのまま、音だけ wəz ɡənə
T={'s1':("Dad was going to ask you to help.","dˈæd| wəz| ɡə|nə| ˈæsk| jə| tə| hˈɛlp.","Dad:0:3 ask:0:3 help.:0:4"),
 's2':("Can I have a window seat?","kən| I| hˈæv| ə| wˈɪndO| sˈit?",""),
 's3':("Please issue the ticket.","plˈiz| ˈɪʃu| ðə| tˈɪkət.",""),
 's4':("We will call a car with an app on my phone.","wi| wəl| kˈɔl| ə| kˈɑɹ| wɪð| ən| ˈæp| ɔn| mI| fˈOn.",""),
 'oath':("We will travel around the world together, and have fun every day.","wi| wəl| tɹˈævᵊl| əɹˈWnd| ðə| wˈɜɹld| təɡˈɛðəɹ,| ænd| hæv| fˈʌn| ˈɛvɹi| dˈA.","")}
VOW=set('aeiouɑɔæɛɪʊʌəɜɚAOIWYᵊ'); R=24000
def syn(ph,v,sp):
    parts=ph.split('|'); s=''.join(parts); ids=[TK[c] for c in s]
    a,d=S.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':V[v][len(ids)-1].reshape(1,256).astype(np.float32),'speed':np.array([sp],np.float32)})
    a=a.reshape(-1); d=d.reshape(-1).astype(float); assert len(d)==len(ids)+2,(d.shape,len(ids))
    u=len(a)/R/d.sum(); t=np.maximum(0,np.cumsum(np.r_[0,d])*u-.075)   # Kokoro 本家の時刻あわせと同じ、3こま(75ms)前へ。スペクトログラムで確かめた
    # t[i+1]=i番目の音の始まり
    out=[];k=0
    for p in parts:
        st=None;en=None;bt=None;fv=None
        for j,c in enumerate(p):
            i=k+j+1
            if c==' ' : continue
            if c not in '.,?!ˈˌ':
                if st is None: st=t[i]
                en=t[i+1]
                if c in VOW and fv is None: fv=t[i]
                pass
            elif c in 'ˈˌ':
                if c=='ˈ' and bt is None: bt=t[i]   # 強い母音の始まり(印の所)
                if st is None: st=t[i]
        k+=len(p); out.append([st,en,bt if bt is not None else (fv if fv is not None else st)])
    return a,out
def snap(a,b):
    """音の立ち上がり(200-1200Hz)が±45msの中で一番急な所へ寄せる。はっきりした立ち上がりが無ければ予測のまま"""
    F=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/R); F[(f<200)|(f>1200)]=0; x=np.fft.irfft(F,len(a)); h=120
    e=np.array([20*np.log10(np.sqrt(np.mean(x[i*h:i*h+240]**2))+1e-5) for i in range(len(x)//h-2)])
    d=e[4:]-e[:-4]; i=int(b*200); a0=max(0,i-9-2); g=d[a0:i+9-2]; j=int(np.argmax(g)); return ((a0+j+2+1)*.005,float(g[j])) if g[j]>8 else (b,0)
def db(a,s,e):
    x=a[int(s*R):int(e*R)]; m=max(1,len(x)//240); f=[np.sqrt(np.mean(x[i*240:(i+1)*240]**2)+1e-9) for i in range(m)]; return 20*np.log10(max(f))
# 音の図で読んだ、強い母音の始まり(秒。合成した音の頭から)。並びは大きい語の順
BEAT={'s1':{'Dad':.25,'ask':.825,'help.':1.28},'s2':{'I':.305,'have':.48,'window':.74,'seat?':1.09},'s3':{'Please':.31,'issue':.48,'ticket.':.935},
 's4':{'call':.48,'car':.77,'app':1.185,'phone.':1.78}}
# 音の図で読んだ、強い母音の終わり(秒。すぐ続く l・r は母音とひとつながりの音なので含める)。読み取りの幅は約±20ms
VEND={'s1':{'Dad':.405,'ask':.945,'help.':1.45},'s2':{'I':.395,'have':.565,'window':.785,'seat?':1.23},'s3':{'Please':.44,'issue':.60,'ticket.':1.0},
 's4':{'call':.60,'car':.915,'app':1.32,'phone.':1.96}}
END={'s1':{'going':.665}}   # 音の図で直した語の終わり(次の語の始まりも同じ)。gə と nə の切れ目
CUT=.14   # 頭の無音を落とす長さ(秒)
# のばす声。強い母音を、もとの長さ+0.15秒(ただし2.6倍まで)にする。ticket の短い i だけは、のばしすぎると別の語に聞こえるので 0.12秒まで
LONG=lambda v,w='':.12 if w=='ticket.' else min(v+.15,v*2.6)
# 弱い塊。小さい語が2つ以上続く所。続く所が無い文(2と3)は、1つだけの小さい語を、くっついて聞こえる隣の語と一緒に切る。値は語の番号(はじめ, おわり)
CHUNK={'s1':[(1,3),(5,6)],'s2':[(0,1),(2,3)],'s3':[(1,2)],'s4':[(0,1),(5,6),(8,9)]}
def cut(a,s,e,f=.012):
    x=a[int(s*R):int(e*R)].copy(); n=int(f*R); r=np.linspace(0,1,n); x[:n]*=r; x[-n:]*=r[::-1]; return x/np.abs(x).max()*.85
def ogg(f,x): subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','24000','-ac','1','-i','-','-c:a','libopus','-b:a','40k',f],input=(np.r_[x,np.zeros(int(.03*R))]*32767).astype('<i2').tobytes(),check=True)
def chunks(OUT):
    J=json.load(open(os.path.join(OUT,'timing.json'))); C={}
    for k,cs in CHUNK.items():
        ws=T[k][0].split(' '); W=J[k]['w']; a,_=syn(T[k][1],'am_fenrir',.95); z,o=syn(T[k][1],'am_fenrir',.5); C[k]=[]
        for n,(i,j) in enumerate(cs):
            s,e=W[i][1],W[j][2]; ogg(os.path.join(OUT,'%s-c%d.ogg'%(k,n)),cut(a,s+CUT,e+CUT)); f=lambda t:t and round(t-s,3)
            S=o[i][0]; E=min(o[j][1],o[j+1][0]-.04) if j+1<len(o) else o[j][1]; ogg(os.path.join(OUT,'%s-c%ds.ogg'%(k,n)),cut(z,S,E))
            C[k].append({'i':i,'w':[[w[0],f(w[1]) if q else 0.,f(w[2]),f(w[3]),f(w[4])] for q,w in enumerate(W[i:j+1])],'end':f(e),
              'slow':[[ws[q],round(max(0,o[q][0]-S),3),round((o[q+1][0] if q<j else E)-S,3)] for q in range(i,j+1)],'send':round(E-S,3)})
    json.dump(C,open(os.path.join(OUT,'timing-chunk.json'),'w'),ensure_ascii=False,indent=0); return C
VAR={'--long':LONG,'--mid':lambda v,w='':v*1.4}
LVEND=dict(VEND,s2=dict(VEND['s2'],window=.84))   # window は、つづけて響く n まで
def stretch(a,seg):
    """seg=[(語,始まり,終わり)…] の区間だけを長くした音と、もとの時刻→新しい時刻の対応"""
    import parselmouth; from parselmouth.praat import call
    s=parselmouth.Sound(a.astype(float),R); m=call(s,'To Manipulation',.01,60,300); d=call('Create DurationTier','d',0,s.duration); X=[0.];Y=[0.]
    for w,b,e in seg:
        n=LONG(e-b,w); k=n/(e-b)
        for t,v in ((b-.0005,1),(b,k),(e,k),(e+.0005,1)): call(d,'Add point',t,v)
        Y+=[Y[-1]+b-X[-1],Y[-1]+b-X[-1]+n]; X+=[b,e]
    X.append(s.duration); Y.append(Y[-1]+X[-1]-X[-2]); call([d,m],'Replace duration tier'); o=call(m,'Get resynthesis (overlap-add)')
    assert abs(o.duration-Y[-1])<.02,(o.duration,Y[-1]); return o.values[0],lambda t:float(np.interp(t,X,Y))
if __name__=='__main__' and '--chunk' in sys.argv: print(json.dumps(chunks(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'src'))))
elif __name__=='__main__':
    LG=next((x for x in VAR if x in sys.argv),None); T,VEND=({k:v for k,v in T.items() if k!='oath'},LVEND) if LG else (T,VEND); TAG=LG[1:] if LG else ''; LONG=VAR.get(LG)
    OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'src'); J={}
    for k,(txt,ph,_) in T.items():
        ws=txt.split(' '); a,o=syn(ph,'am_fenrir',.95); assert len(o)==len(ws)
        for i,w in enumerate(ws):
            if w in END.get(k,{}): o[i][1]=o[i+1][0]=END[k][w]
            if LG and w in VEND[k]: o[i][1]=max(o[i][1],VEND[k][w])
        on=np.where(np.abs(a)>.02*np.abs(a).max())[0]; t0=on[0]/R; end=on[-1]/R
        q=lambda t:t
        if LONG: a,q=stretch(a,[(w,BEAT[k][w],VEND[k][w]) for w in ws if w in BEAT[k]])
        a=a[int(CUT*R):int((q(end)+.12)*R)]; a=a/np.abs(a).max()*.85; raw=(a*32767).astype('<i2').tobytes()
        for tag,flt in (('',[]),('-slow',['-af','atempo=0.65'])):   # ゆっくり=同じ声を時間だけのばす(高さは同じ・語の時刻は 1/0.65 倍)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','24000','-ac','1','-i','-']+flt+['-c:a','libopus','-b:a','40k',os.path.join(OUT,k+TAG+tag+'.ogg')],input=raw,check=True)
        W=[]
        for i,(w,(s,e,b)) in enumerate(zip(ws,o)):
            s=max(s,t0) if i==0 else s
            b=BEAT.get(k,{}).get(w); s=min(s,b) if b else s
            e=min(o[i+1][0],e+.03) if i+1<len(o) else end      # 次の語まで
            W0=lambda t:round(q(t)-CUT,3); W.append([w,W0(s),W0(e),W0(BEAT[k][w]) if w in BEAT.get(k,{}) else None,W0(VEND[k][w]) if w in VEND.get(k,{}) else None])
        J[k]={'w':W,'end':round(q(end)-CUT,3)}
    json.dump(J,open(os.path.join(OUT,'timing%s.json'%TAG),'w'),ensure_ascii=False,indent=0)
    for k in J: print(k,J[k]['end'],[(w,int(s*1000),int((e-s)*1000),b and int(b*1000)) for w,s,e,b,v in J[k]['w']])
