import json, re, sys, numpy as np, soundfile as sf, sherpa_onnx as so
d='/tmp/models/x/whisper/sherpa-onnx-whisper-base.en/'
r=so.OfflineRecognizer.from_whisper(encoder=d+'base.en-encoder.int8.onnx',decoder=d+'base.en-decoder.int8.onnx',tokens=d+'base.en-tokens.txt',language='en',task='transcribe',num_threads=2)
L={x['key']:x['text'] for x in json.load(open('/home/claude/work/lines.json'))}
def norm(s): return re.sub(r"[^a-z0-9' ]"," ",s.lower()).split()
def ed(a,b):
    D=list(range(len(b)+1))
    for i in range(1,len(a)+1):
        p=D[:]; D[0]=i
        for j in range(1,len(b)+1): D[j]=min(p[j]+1,D[j-1]+1,p[j-1]+(a[i-1]!=b[j-1]))
    return D[-1]
out={}
for e in ['kokoro1','kokoro019','piper_vctk','piper_libritts','supertonic','kitten','pocket']:
    res=json.load(open(f'/tmp/out/{e}/result.json')); err=n=0; det=[]
    for x in res:
        w,sr=sf.read(f"/tmp/out/{e}/{x['file']}",dtype='float32'); w=w if w.ndim==1 else w[:,0]
        s=r.create_stream(); s.accept_waveform(sr,w); r.decode_stream(s); hyp=s.result.text
        ref=norm(L[x['key']]); h=norm(hyp); k=ed(ref,h); err+=k; n+=len(ref)
        if k: det.append((x['azure_voice'],x['label'],k,hyp.strip()))
    out[e]={'wer':round(100*err/n,1),'words':n,'errs':err,'detail':det}
    print(e,'WER %.1f%% (%d/%d)'%(100*err/n,err,n)); [print('   ',d) for d in det]
json.dump(out,open('/home/claude/work/wer.json','w'),ensure_ascii=False,indent=1)
