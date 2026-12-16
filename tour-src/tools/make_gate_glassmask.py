# -*- coding: utf-8 -*-
# タスク250: 出発ゲートの「窓の外だけに雪」用の型紙(窓ガラスの外側=1、枠・室内=0)を、背景 rovaniemi-gate-bit.png から作る。
# 背景も雪の素材も加工しない(型紙は別ファイル)。窓の枠=暗い画素(青<46 かつ 最大<60)、室内=看板2枚・カウンター・ベンチ・観葉植物・天井(y<228)・床(y>=738)・窓の右端の柱。
import sys
from PIL import Image
import numpy as np
bg=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
frame=(bg[...,2]<46)&(bg.max(2)<60)
g=np.zeros(bg.shape[:2],bool); g[228:738,:]=True
for x0,y0,x1,y1 in [(1095,315,1325,420),(1335,310,1510,405),(1125,540,1536,740),(0,545,100,750),(70,612,480,740),(1140,200,1170,740)]:
    g[y0:y1,x0:x1]=False
m=g&~frame
out=np.zeros(bg.shape[:2]+(4,),np.uint8); out[...,:3]=255; out[...,3]=m*255
Image.fromarray(out,'RGBA').save(sys.argv[2])
