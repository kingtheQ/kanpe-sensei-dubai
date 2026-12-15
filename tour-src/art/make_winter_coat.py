# -*- coding: utf-8 -*-
"""2026-12-15: 屋外(雪のロヴァニエミ)に立つ人の冬服の絵を作る。使い方: python3 tour-src/art/make_winter_coat.py
①村の案内の人: o-front-woman-blonde-suit.png の顔・髪はそのまま、体を赤いコート・マフラー・手袋・ブーツに、頭の上に毛糸の帽子を足す(5px のドットで描く)。
②ドーハの友達ハリド: fr19h96-doh.png の頭(ゴトラ)・持ち物はそのまま、白いトーブを紺のコートに、首にマフラーを足す。
出力は tour/assets/art/npc/。パスは決め打ち(このリポジトリの場所)。"""
import os
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC=os.path.join(ROOT, 'tour/assets/art/npc/o-front-woman-blonde-suit.png')
OUT=os.path.join(ROOT, 'tour/assets/art/npc/o-front-woman-blonde-coat.png')
im=Image.open(SRC).convert('RGBA'); W,H=im.size   # 105x273
B=5; Y0=112
cols=W//B; rows=(H-Y0+B-1)//B   # 21 x 33
C={'K':(13,13,21),'R':(168,50,58),'r':(128,34,46),'L':(198,74,80),'W':(236,228,210),'w':(205,192,168),
   'S':(224,176,64),'s':(184,130,42),'P':(47,51,71),'p':(33,36,52),'B':(58,42,34),'b':(40,28,24),'G':(107,70,48),'g':(80,52,36),'Y':(222,190,90)}
g=[['.']*cols for _ in range(rows)]
def put(r,c,ch):
    if 0<=r<rows and 0<=c<cols: g[r][c]=ch
def rect(r0,r1,c0,c1,ch,mirror=True):
    for r in range(r0,r1+1):
        for c in range(c0,c1+1):
            put(r,c,ch)
            if mirror: put(r,cols-1-c,ch)
def line_h(r,c0,c1,ch): rect(r,r,c0,c1,ch)
M=cols//2  # 10
# scarf + fur collar
rect(0,0,5,10,'K'); rect(1,1,4,4,'K'); rect(1,1,5,10,'S'); 
for c in (7,): put(1,c,'s'); put(1,cols-1-c,'s')
rect(2,2,3,3,'K'); rect(2,2,4,8,'W'); put(2,6,'w'); put(2,cols-1-6,'w'); rect(2,2,9,10,'S')
rect(3,3,2,2,'K'); rect(3,3,3,4,'R'); rect(3,3,5,8,'W'); put(3,7,'w'); put(3,cols-1-7,'w'); rect(3,3,9,10,'S'); put(3,10,'s')
# shoulders / body
rect(4,4,1,1,'K'); rect(4,4,2,5,'R'); rect(4,4,6,8,'W'); rect(4,4,9,10,'S'); put(4,9,'s'); put(4,11,'s')
rect(5,5,0,0,'K'); rect(5,5,1,8,'R'); rect(5,5,9,10,'S')
for r in range(6,24):
    rect(r,r,0,0,'K'); rect(r,r,1,3,'R'); rect(r,r,4,4,'r')          # sleeve + seam shadow
    rect(r,r,5,9,'R'); put(r,M,'R')
    if r<=10: put(r,M,'S'); put(r,M-1,'S'); put(r,M+1,'S')           # scarf tail hanging
for r in (6,7): put(r,2,'L'); put(r,cols-1-2,'L')
put(11,M,'s'); put(11,M-1,'s'); put(11,M+1,'s')                      # scarf fringe
for r in range(11,24):
    put(r,M,'r')                                                    # front opening line
for r in (12,15,18,21): put(r,M-1,'Y'); put(r,M+1,'Y')
# arms hang: gloves
rect(16,19,0,0,'K'); rect(16,19,1,3,'G'); put(19,1,'g'); put(19,2,'g'); put(19,3,'g'); rect(20,20,0,0,'K'); rect(20,20,1,3,'K')
rect(15,15,1,3,'W')   # fur cuff
# coat lower: widen a bit
for r in range(21,25):
    rect(r,r,0,0,'.'); put(r,1,'K'); put(r,cols-2,'K')
    rect(r,r,2,3,'R'); rect(r,r,4,4,'r'); rect(r,r,5,9,'R')
    put(r,M,'r')
for r in range(24,26):
    put(r,1,'K'); put(r,cols-2,'K'); rect(r,r,2,9,'r'); put(r,M,'K')
rect(26,26,2,9,'K')
# legs
for r in range(27,32):
    rect(r,r,4,4,'K'); rect(r,r,5,8,'P'); rect(r,r,9,9,'K')
    put(r,M,'.')
for r in range(27,32): 
    for c in (5,6): put(r,c,'P'); put(r,cols-1-c,'P')
    put(r,8,'p'); put(r,cols-1-8,'p')
# boots with fur cuffs
rect(30,30,3,9,'K')
rect(30,30,4,8,'W')
rect(31,32,3,3,'K'); rect(31,32,4,9,'B'); rect(31,32,10,10,'.'); 
rect(32,32,4,9,'b')
rect(33,33,3,9,'K') if rows>33 else None
arr=np.zeros((rows*B,cols*B,4),np.uint8)
for r in range(rows):
    for c in range(cols):
        ch=g[r][c]
        if ch!='.': arr[r*B:(r+1)*B,c*B:(c+1)*B]=(*C[ch],255)
body=Image.fromarray(arr,'RGBA')
out=im.copy()
# clear old body from Y0 down
px=out.load()
for y in range(Y0,H):
    for x in range(W): px[x,y]=(0,0,0,0)
out.alpha_composite(body.crop((0,0,W,H-Y0)),(0,Y0))
import colorsys
for y in range(0,46):
    for x in range(W):
        r,g_,b,a=px[x,y]
        if a<200: continue
        if (r*.3+g_*.59+b*.11)<70: continue
        if y>=35: col=C['W'] if ((x//5)+(y//5))%2==0 else C['w']
        else: col=C['R'] if (x//5)%2==0 else C['r']
        px[x,y]=(*col,255)
for y in range(28,48):
    for x in range(12,94):
        r,g_,b,a=px[x,y]
        if a>200 and (r*.3+g_*.59+b*.11)<70 and y<46:
            px[x,y]=(*(C['W'] if ((x//5)+(y//5))%2==0 else C['w']),255) if y>=35 else (*C['r'],255)
out.save(OUT)
print(out.size)
from PIL import Image
import numpy as np
SRC=os.path.join(ROOT, 'tour/assets/art/npc/fr19h96-doh.png')
OUT=os.path.join(ROOT, 'tour/assets/art/npc/fr19h96-doh-winter.png')
im=Image.open(SRC).convert('RGBA'); W,H=im.size; px=im.load()
COAT=(46,54,80); COATd=(34,40,62); COATl=(62,72,104); SC=(224,176,64); SCd=(184,130,42); FUR=(236,228,210)
# body region: below the face (chin ~ y96). white-ish pixels in the torso and sleeve become a dark wool coat
for y in range(100,H):
    for x in range(W):
        r,g,b,a=px[x,y]
        if a<200: continue
        if min(r,g,b)>170 and abs(r-b)<45:
            # ghutra side drapes (outer left/right at the head height) stay white above y=135 in the outer columns
            if y<135 and (x<62 or x>140) and not (y>=108 and x<40): continue
            shade=COATd if (r+g+b)<640 else COAT
            px[x,y]=(*shade,255)
# scarf under the chin
for y in range(99,110):
    for x in range(60,142):
        r,g,b,a=px[x,y]
        if a>200 and (r,g,b) in (COAT,COATd): px[x,y]=(*(SCd if ((x//5)+(y//5))%2 else SC),255)
for y in range(110,176):
    for x in range(101,108):
        r,g,b,a=px[x,y]
        if a>200 and (r,g,b)==COAT: px[x,y]=(*COATd,255)
for y in (122,136,150):
    for x in range(95,98):
        for yy in range(y,y+4):
            r,g,b,a=px[x,yy]
            if a>200 and (r,g,b)==COAT: px[x,yy]=(*SC,255)
# fur cuff on the cup hand (left sleeve end) 
for y in range(112,126):
    for x in range(0,12):
        r,g,b,a=px[x,y]
        if a>200 and (r,g,b)==COAT: px[x,y]=(*FUR,255)
im.save(OUT)
print(im.size)
