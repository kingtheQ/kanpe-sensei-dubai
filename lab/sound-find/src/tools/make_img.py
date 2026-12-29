"""仮の絵。物は Noto Color Emoji(Apache License 2.0)を 32x32 のドット絵に直した物と、図形だけで描いた物。使い方: make_img.py <ゲームのリポジトリ>"""
import sys,os
R=sys.argv[1];sys.dont_write_bytecode=True;sys.path.insert(0,R+'/tour-src/wordart');import pix
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
e=lambda c,**k:[('e',c,80,80,146,k)] if k else [('e',c,80,80,146)]
mug=[('rrect','#e2483d',104,52,150,112,20),('erase_ell',114,64,138,100),('rrect','#f4f1e8',22,30,118,140,14),('rect','#e2483d',22,74,118,96),('ell','#cfc9b8',22,18,118,46),('ell','#8a8373',32,23,108,41)]
I=dict(cap=e('🧢'),cup=mug,bag=e('👜'),bug=e('🐞'),hat=e('🎩'),hut=e('🛖'),frog=e('🐸'),rabbit=e('🐇'),wand=e('🪄'),pot=e('🫖'),rain=e('🌧️'),sun=e('🌞'),apple=e('🍎'),banana=e('🍌'),orange=e('🍊'),drop=e('💧'))
for k,r in I.items():pix.render(r).save(f'{O}/{k}.png',optimize=True)
from PIL import Image
S=Image.new('RGB',(8*130,2*130),'#8fd0ff')
for i,k in enumerate(I):im=Image.open(f'{O}/{k}.png').resize((128,128),0);S.paste(im,(i%8*130,i//8*130),im)
S.save('/tmp/it.png')
