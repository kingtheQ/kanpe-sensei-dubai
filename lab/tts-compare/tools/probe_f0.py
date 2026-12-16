import numpy as np
def f0(x, sr):
    x = x[:sr*3]; fr=int(0.04*sr); hop=int(0.01*sr); out=[]
    for i in range(0, len(x)-fr, hop):
        s = x[i:i+fr]; s = s - s.mean()
        if np.sqrt((s**2).mean()) < 0.02: continue
        ac = np.correlate(s, s, 'full')[fr-1:]; lo=int(sr/400); hi=int(sr/70)
        k = lo + np.argmax(ac[lo:hi]); 
        if ac[k] > 0.5*ac[0]: out.append(sr/k)
    return float(np.median(out)) if out else 0
