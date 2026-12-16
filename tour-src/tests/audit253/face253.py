import json,re,sys
M=json.load(open(sys.argv[1]))['M']
bad=[];n=0
for key,v in M.items():
    cfg=v['cfg'];spk=cfg.get('spk')
    d=v.get('dr') or [];s=set();figs=[]
    for r in d:
        if r[9] is None or r[10] is None or (r[7]==0 and r[8]==0 and r[9]>=1500): continue
        t=tuple(r[:1]+r[7:13])
        if t in s: continue
        s.add(t);figs.append(t)
    K=[f for f in figs if f[0].endswith('king-walk-b')]
    if not K: continue
    k=K[-1];kc=k[1]+k[3]/2;kb=k[2]+k[4];kl=-1 if k[5]==1 else 1   # -1 = faces left
    O=[f for f in figs if not re.search('king|lulu|sparkle|plane|strip',f[0]) and f[4]>=60]
    P=[o for o in O if spk and spk in o[0]] or [o for o in O if any(p in o[0] for p in cfg.get('pt') or [])]
    if not P: continue
    n+=1
    p=P[0];pc=p[1]+p[3]/2
    side=-1 if pc<kc else 1
    if side!=kl: bad.append((key,p[0],int(pc),int(kc),kl))
print('checked',n,'bad',len(bad))
for b in bad[:40]: print(*b)
