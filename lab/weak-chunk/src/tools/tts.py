# 音素を直接わたして声を作り、音素ごとの時刻も返す
import numpy as np, onnxruntime as ort, json, kokoro_onnx, os
from kokoro_onnx.config import DEFAULT_VOCAB as V
from kokoro_onnx.tokenizer import Tokenizer
_z=np.load('/home/user/kk/voices-v1.0.bin'); VO={k:_z[k] for k in _z.files}; R=24000
_S=None
def S():
    global _S
    if _S is None:
        o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('TH','4')); _S=ort.InferenceSession('/home/user/kk/kd.onnx',o)
    return _S
def tts(ph,voice='am_michael',speed=1.0):
    bad=[c for c in ph if c not in V]; assert not bad,(ph,bad)
    ids=[V[c] for c in ph]; a,d=S().run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':VO[voice][len(ids)],'speed':np.array([speed],np.float32)})
    a=a.reshape(-1).astype(float); d=d.reshape(-1); T=np.concatenate([[0],np.cumsum(d)])*(len(a)/d.sum())/R
    return a,[(c,T[i+1],T[i+2]) for i,c in enumerate(ph)]
def span(tm,ph,sub):
    i=ph.index(sub); return tm[i][1],tm[i+len(sub)-1][2]
