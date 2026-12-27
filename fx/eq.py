# 入れものを小さくしても、計算の答えが同じか(同じ入力を両方へ)
import urllib.request,re,numpy as np,onnxruntime as ort,time
B='https://huggingface.co/vlapky/pocket-tts-onnx/resolve/main/onnx/english_2026-04/';urllib.request.urlretrieve(B+'flow_lm_main_int8.onnx','/tmp/m.onnx');raw=open('/tmp/m.onnx','rb').read()
P=bytes([10,3,8,0xe8,7,10,2,8,16,10,2,8,64]);N=448;raw2=raw.replace(P,P[:3]+bytes([N&127|128,N>>7])+P[5:]);print('EXP 書きかえ',raw.count(P))
def st(n):
    d={}
    for i in range(0,18,3):d[f'state_{i}']=np.full((2,1,n,16,64),np.nan,np.float32);d[f'state_{i+1}']=np.zeros((0,),np.float32);d[f'state_{i+2}']=np.zeros((1,),np.int64)
    return d
o=ort.SessionOptions();o.intra_op_num_threads=1;S=[ort.InferenceSession(r,o) for r in(raw,raw2)];rng=np.random.default_rng(1);D=[st(1000),st(N)];worst=0;T=[0,0];voice=rng.normal(size=(1,126,1024)).astype(np.float32)*.1;text=rng.normal(size=(1,40,1024)).astype(np.float32)*.1;E=np.zeros((1,0,1024),np.float32);Z=np.zeros((1,0,32),np.float32)
def step(seq,emb,t=True):
    global worst;R=[]
    for k in(0,1):
        a=time.time();r=S[k].run(None,dict(sequence=seq,text_embeddings=emb,**D[k]));T[k]+=(time.time()-a)*t;R.append(r);D[k]={f'state_{i}':r[2+i] for i in range(18)}
    e=max(float(np.abs(R[0][j]-R[1][j]).max()) for j in(0,1));worst=max(worst,e);return R[0]
step(Z,voice,0);step(Z,text,0);x=np.full((1,1,32),np.nan,np.float32)
for i in range(120):
    r=step(x,E);x=rng.normal(size=(1,1,32)).astype(np.float32)
print('EXP 答えの差(最大)',worst,'conditioningの大きさ',float(np.abs(r[0]).max()),'1コマ ms',[round(t/120*1000,1) for t in T])
