import onnx,urllib.request,collections,numpy as np,json
from onnx import numpy_helper as nh
B='https://huggingface.co/vlapky/pocket-tts-onnx/resolve/main/onnx/english_2026-04/'
for n in('flow_lm_main_int8','mimi_decoder_int8'):
    urllib.request.urlretrieve(B+n+'.onnx','/tmp/m.onnx');raw=open('/tmp/m.onnx','rb').read();m=onnx.load('/tmp/m.onnx');g=m.graph
    print('EXP',n,len(raw),'nodes',len(g.node),collections.Counter(x.op_type for x in g.node).most_common(28))
    print('EXP e807',raw.count(b'\xe8\x07'),'i64',raw.count((1000).to_bytes(8,'little')))
    sub=[(g,'')];
    def walk(g):
        for x in g.node:
            for a in x.attribute:
                if a.type==5: yield from walk(a.g)
        yield g
    for G in walk(g):
        for t in G.initializer:
            if t.data_type in(6,7) and np.prod(t.dims or [1])<20:
                v=nh.to_array(t)
                if np.any(np.abs(v)==1000) or np.any(np.abs(v)==999) or np.any(np.abs(v)==1001):print('EXP const',t.name,v.tolist(),[(x.op_type,x.name) for x in G.node if t.name in x.input][:8])
            elif 1000 in t.dims or 1001 in t.dims:print('EXP big',t.name,list(t.dims),[(x.op_type,x.name) for x in G.node if t.name in x.input][:4])
        for x in G.node:
            for a in x.attribute:
                if a.type==4:
                    v=nh.to_array(a.t)
                    if v.size<20 and v.dtype.kind=='i' and np.any(np.isin(np.abs(v),[999,1000,1001])):print('EXP cnode',x.name,v.tolist(),x.output)
                    elif 1000 in v.shape:print('EXP cbig',x.name,v.shape,x.output)
    f=lambda v:(v.name,[d.dim_value or d.dim_param for d in v.type.tensor_type.shape.dim]);print('EXP io',[f(v) for v in g.input][:6],[f(v) for v in g.output][:5]);print('EXP vi',len(g.value_info),[f(v) for v in g.value_info if 1000 in [d.dim_value for d in v.type.tensor_type.shape.dim]][:10])
    st=g.input[2].name if n[0]=='f' else 'state_19';cur={st};
    for x in g.node:
        if any(i in cur for i in x.input) and len(cur)<14:print('EXP use',x.op_type,x.name,list(x.input),list(x.output));cur|=set(x.output)
