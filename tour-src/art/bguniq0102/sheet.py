"""python3 sheet.py OUT COLS W file..."""
import sys
from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);f=sys.argv[4:];h=w*5//8
im=Image.new('RGB',(c*(w+6),-(-len(f)//c)*(h+16)),'white');d=ImageDraw.Draw(im)
for i,p in enumerate(f):
    x,y=i%c*(w+6),i//c*(h+16);im.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y+14));d.text((x,y),p.split('/')[-1],fill='red')
im.save(o,quality=90)
