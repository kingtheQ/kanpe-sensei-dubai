import json,re,sys
M=json.load(open(sys.argv[1]))['M']
res=[]
def box(r):
    n,nw,nh,sx,sy,sw,sh,dx,dy,dw,dh,ma,md,me,mf=r
    x0,x1=me+ma*dx,me+ma*(dx+dw);y0,y1=mf+md*dy,mf+md*(dy+dh)
    return (n,min(x0,x1),min(y0,y1),abs(x1-x0),abs(y1-y0))
for key,v in M.items():
    d=v.get('dr') or [];s=set();figs=[]
    for r in d:
        if r[9] is None or r[10] is None or (r[7]==0 and r[8]==0 and r[9]>=1500 and r[11]==1): continue
        b=box(r);t=tuple([b[0]]+[round(x) for x in b[1:]])
        if t in s: continue
        s.add(t)
        if t[4]<60 or re.search(r'(sparkle|plane|bubble|strip|suitcase|flame)',t[0]): continue
        figs.append(t)
    P=[f for f in figs if re.search('king|lulu',f[0])]
    O=[f for f in figs if not re.search('king|lulu',f[0])]
    for o in O:
        n,dx,dy,dw,dh=o
        if dx+dw*.15<0 or dx+dw*.85>1536: res.append((key,'CUT',n.split('/')[-1],dx,dx+dw))
        for p in P:
            pn,px,py,pw,ph=p
            if abs((py+ph)-(dy+dh))>60: continue
            a=(dx+dw*.18,dx+dw*.82);b=(px+pw*.15,px+pw*.85)
            gap=max(a[0]-b[1],b[0]-a[1])
            if gap<15: res.append((key,'NEAR',n.split('/')[-1],pn.split('/')[-1],int(gap)))
for r in res: print(*r,sep='\t')
print(len(res),file=sys.stderr)
