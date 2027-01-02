"""python3 metric.py img...  見本と同じ指標: 粒(px)・色数(4bit量子化で面積0.05%以上)・1粒の中の平均一致・暗い縁(黒に近い線)の割合・面の平らさ"""
import sys,numpy as np
from PIL import Image
def grain(a):
    g=a.astype(float).mean(2);best=None;r={}
    dx=np.abs(np.diff(g,axis=1)).sum(0);dy=np.abs(np.diff(g,axis=0)).sum(1)
    for k in range(2,11):
        s=0
        for d in(dx,dy):
            v=[d[np.arange(len(d))%k==o].mean() for o in range(k)];s+=max(v)/(d.mean()+1e-9)/k   # 格子の線に乗る変化の割合
        r[k]=s/2
    ok=[k for k in r if r[k]>.9];
    return (max(ok) if ok else max(r,key=lambda k:r[k]*k**.15)),max(r.values())
def met(p):
    im=Image.open(p).convert('RGB');a=np.array(im);k,c=grain(a)
    q=(a>>4).reshape(-1,3);_,n=np.unique(q,axis=0,return_counts=True);col=int((n>len(q)*.0005).sum())
    f=(np.abs(np.diff(a.astype(int),axis=1)).max(2)<6).mean();lum=a.astype(float)@[.299,.587,.114];dark=(lum<28).mean()
    top8=np.sort(n)[::-1][:8].sum()/len(q)
    return dict(grain=k,on=round(c,2),colors=col,flat=round(f*100,1),dark=round(dark*100,1),top8=round(top8*100))
def verdict(p):
    """置いた絵の点検。見本2枚(AHKIOバー・ナイロビ市場)の数字の幅から外れた所を返す(空なら合格)"""
    im=Image.open(p);r=[]
    if im.size!=(1536,960): r.append('大きさ%dx%d(1536x960で)'%im.size)
    if im.mode in('RGBA','LA','P') and np.array(im.convert('RGBA'))[...,3].min()<255: r.append('透けた所がある')
    m=met(p)
    if m['grain'] not in(2,4) or m['on']<.9: r.append('粒がそろっていない(粒%s・そろい%s。見本は4pxの粒・1.0)'%(m['grain'],m['on']))
    if m['flat']<96: r.append('平らさ%s%%(見本96.2〜98.2%%)'%m['flat'])
    if m['dark']>1: r.append('黒い点%s%%(見本0.3〜0.8%%)'%m['dark'])
    if m['colors']>116: r.append('色数%d(見本61〜116)'%m['colors'])
    return ' / '.join(r)
if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1],met(p))
