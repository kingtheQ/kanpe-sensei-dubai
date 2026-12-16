import json,os,sys,re
import os as _o;_H=_o.path.dirname(_o.path.abspath(__file__));sys.path.insert(0,_H);sys.path.insert(0,_o.path.join(_H,'..','audit172'))
import render253 as R, sizes172
from PIL import Image,ImageDraw,ImageFont
raw=json.load(open(sys.argv[1]));inv=json.load(open(sys.argv[2]));OUT=sys.argv[3];os.makedirs(OUT+'/survey',exist_ok=True);os.makedirs(OUT+'/sheet',exist_ok=True)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);Fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
except: F=Fs=ImageFont.load_default()
def head(f):
    if f['n'] in sizes172.KING: return sizes172.KING[f['n']]*f.get('kmin',f['k'])
    h=sizes172.nhead(f['n']);return h*f.get('kmin',f['k']) if h else None
bgs={}
for i,v in inv.items(): bgs.setdefault(v['bg'],[]).append(i)
meta={}
for bi,(bg,ids) in enumerate(sorted(bgs.items(),key=lambda x:str(x[0]))):
    ids=sorted(ids,key=lambda i:-len(inv[i]['scenes']))
    rep=next((i for i in ids if any(f['n'] in sizes172.KING for f in inv[i]['figs'])),ids[0])
    im=R.compose(raw['M'][inv[rep]['scenes'][0]]['dr']);d=ImageDraw.Draw(im)
    for y in range(0,960,50):
        d.line([(0,y),(1536,y)],fill=(255,0,255) if y%100==0 else (0,255,255),width=1)
        d.text((2,y+1),str(y),fill=(255,255,0),font=Fs,stroke_width=2,stroke_fill=(0,0,0));d.text((1490,y+1),str(y),fill=(255,255,0),font=Fs,stroke_width=2,stroke_fill=(0,0,0))
    for x in range(100,1536,100): d.text((x,940),str(x),fill=(255,255,0),font=Fs,stroke_width=2,stroke_fill=(0,0,0)); d.line([(x,930),(x,960)],fill=(255,255,0))
    name='%03d_%s'%(bi,re.sub(r'[^A-Za-z0-9_.-]','_',str(bg)).replace('.png',''))
    im.save(OUT+'/survey/'+name+'.png')
    tiles=[];n=len(ids);cols=3 if n>4 else 2 if n>1 else 1;tw=1536//cols;th=960//cols
    sheet=Image.new('RGB',(tw*cols,(th+30)*((n+cols-1)//cols)),(20,20,20));ds=ImageDraw.Draw(sheet)
    for j,i in enumerate(ids):
        t=R.compose(raw['M'][inv[i]['scenes'][0]]['dr']).resize((tw,th),Image.LANCZOS)
        x,y=(j%cols)*tw,(j//cols)*(th+30);sheet.paste(t,(x,y+30));ds.text((x+4,y+3),'%s  (%d scenes) spk=%s'%(i,len(inv[i]['scenes']),inv[i]['cfg'].get('spk')),fill=(255,255,255),font=Fs)
    sheet.save(OUT+'/sheet/'+name+'.png')
    meta[name]={'bg':bg,'rep':rep,'ids':{i:{'scenes':inv[i]['scenes'],'spk':inv[i]['cfg'].get('spk'),'figs':[dict(n=f['n'],x=f['x'],top=f['top'],bot=f['bot'],head=(round(head(f),1) if head(f) else None),cut=f['cut']) for f in inv[i]['figs']]} for i in ids}}
json.dump(meta,open(OUT+'/meta.json','w'),ensure_ascii=False,indent=1)
print(len(meta))
