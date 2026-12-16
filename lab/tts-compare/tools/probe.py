import sys, json, numpy as np, sherpa_onnx as so
sys.path.insert(0, '/home/claude/work'); sys.argv=['x']; import gen
def f0(x, sr):
    x = x[:sr*3]; fr=int(0.04*sr); hop=int(0.01*sr); out=[]
    for i in range(0, len(x)-fr, hop):
        s = x[i:i+fr]; s = s - s.mean()
        if np.sqrt((s**2).mean()) < 0.02: continue
        ac = np.correlate(s, s, 'full')[fr-1:]; lo=int(sr/400); hi=int(sr/70)
        k = lo + np.argmax(ac[lo:hi]); 
        if ac[k] > 0.5*ac[0]: out.append(sr/k)
    return float(np.median(out)) if out else 0
T = "Good evening. Welcome to the airport. Please show me your passport."
res = {}
for eng, n in [('kokoro1', 27), ('supertonic', 10), ('kitten', 8), ('kokoro019', 11)]:
    t = gen.mk(eng)
    for sid in range(n):
        g = so.GenerationConfig(); g.sid = sid
        if eng == 'supertonic': g.num_steps = 8; g.extra['lang'] = 'en'
        a = t.generate(T, g); x = np.array(a.samples)
        res[f'{eng}:{sid}'] = round(f0(x, a.sample_rate))
        print(eng, sid, res[f'{eng}:{sid}'], flush=True)
json.dump(res, open('f0.json', 'w'))
