# -*- coding: utf-8 -*-
"""デモの声と、語ごとの時刻を作る。声は合成(Kokoro-82M v1.0・Apache-2.0、声 am_fenrir)。本人の声・録音・中継は使わない。
使い方: python3 lab/kanpe-ui/tools/make_voice.py <モデルの置き場(k.onnx と voices.bin)>   (要る物: onnx onnxruntime numpy kokoro-onnx ffmpeg)
  モデル: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 の kokoro-v1.0.onnx(→k.onnx) と voices-v1.0.bin(→voices.bin)
時刻: 語の始まりと終わり=モデルが音ごとに決めた長さ(75ms の補正つき)。強い語の拍=強い母音の始まりを、音の図(スペクトログラム)で読んだ値(BEAT。読み取りの幅は約±20ms)。"""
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
BEAT={'s1':{'Dad':.25,'going':.615,'ask':.825,'help.':1.28},'s2':{'I':.305,'have':.48,'window':.74,'seat?':1.09},'s3':{'Please':.31,'issue':.48,'ticket.':.935},
 's4':{'call':.48,'car':.77,'app':1.185,'phone.':1.78}}
# 音の図で読んだ、強い母音の終わり(秒。すぐ続く l・r は母音とひとつながりの音なので含める)。読み取りの幅は約±20ms
VEND={'s1':{'Dad':.405,'going':.665,'ask':.945,'help.':1.45},'s2':{'I':.395,'have':.565,'window':.785,'seat?':1.23},'s3':{'Please':.44,'issue':.60,'ticket.':1.0},
 's4':{'call':.60,'car':.915,'app':1.32,'phone.':1.96}}
END={'s1':{'going':.665}}   # 音の図で直した語の終わり(次の語の始まりも同じ)。gə と nə の切れ目
CUT=.14   # 頭の無音を落とす長さ(秒)
if __name__=='__main__':
    OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'src'); J={}
    for k,(txt,ph,_) in T.items():
        ws=txt.split(' '); a,o=syn(ph,'am_fenrir',.95); assert len(o)==len(ws)
        for i,w in enumerate(ws):
            if w in END.get(k,{}): o[i][1]=o[i+1][0]=END[k][w]
        on=np.where(np.abs(a)>.02*np.abs(a).max())[0]; t0=on[0]/R; end=on[-1]/R
        a=a[int(CUT*R):int((end+.12)*R)]; a=a/np.abs(a).max()*.85; raw=(a*32767).astype('<i2').tobytes()
        for tag,flt in (('',[]),('-slow',['-af','atempo=0.65'])):   # ゆっくり=同じ声を時間だけのばす(高さは同じ・語の時刻は 1/0.65 倍)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','24000','-ac','1','-i','-']+flt+['-c:a','libopus','-b:a','40k',os.path.join(OUT,k+tag+'.ogg')],input=raw,check=True)
        W=[]
        for i,(w,(s,e,b)) in enumerate(zip(ws,o)):
            s=max(s,t0) if i==0 else s
            b=BEAT.get(k,{}).get(w); s=min(s,b) if b else s
            e=min(o[i+1][0],e+.03) if i+1<len(o) else end      # 次の語まで
            W.append([w,round(s-CUT,3),round(e-CUT,3),round(BEAT.get(k,{}).get(w,0)-CUT,3) if w in BEAT.get(k,{}) else None, round(VEND[k][w]-CUT,3) if w in VEND.get(k,{}) else None])
        J[k]={'w':W,'end':round(end-CUT,3)}
    json.dump(J,open(os.path.join(OUT,'timing.json'),'w'),ensure_ascii=False,indent=0)
    for k in J: print(k,J[k]['end'],[(w,int(s*1000),int((e-s)*1000),b and int(b*1000)) for w,s,e,b,v in J[k]['w']])
