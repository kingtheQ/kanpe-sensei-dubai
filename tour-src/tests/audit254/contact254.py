import sys,os,json,glob
from PIL import Image,ImageDraw,ImageFont
src=sys.argv[1];out=sys.argv[2];cols,rows=int(sys.argv[3]),int(sys.argv[4]);w,h=int(sys.argv[5]),int(sys.argv[6])
R={}
for f in glob.glob(src+'/*/orient.json'):R.update(json.load(open(f)))
keys=[k for k,v in R.items() if v.get('orient')]
order=['nbo','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok']
keys.sort(key=lambda k:(order.index(k.split(':')[0]),k))
os.makedirs(out,exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/truetype/fonts-japanese-gothic.ttf',13)
per=cols*rows;n=0
for s in range(0,len(keys),per):
    chunk=keys[s:s+per];W=Image.new('RGB',(w*cols,(h+18)*rows),'white');d=ImageDraw.Draw(W)
    for i,k in enumerate(chunk):
        pg,vid=k.split(':');f=glob.glob('%s/*/%s__%s.png'%(src,pg,vid))[0]
        im=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS)
        x,y=(i%cols)*w,(i//cols)*(h+18);W.paste(im,(x,y+18))
        o=R[k]['orient'];d.rectangle([x,y,x+w,y+17],fill={'back':'#dfe','side':'#fdd','front':'#ddf'}[o]);d.text((x+3,y+2),'%s [%s]'%(k,{'back':'後ろ','side':'横','front':'正面'}[o]),fill='black',font=F)
    p='%s/sheet%02d.png'%(out,n);W.save(p);n+=1
print(n,len(keys))
