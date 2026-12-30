"""1つの index.html にまとめる。使い方: build.py <ゲームのリポジトリ> <出力>"""
import sys,os,json,base64,io
from PIL import Image
R,O=sys.argv[1:3];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');A=R+'/tour/assets/art/';rd=lambda f:open(H+'/'+f,encoding='utf-8').read();img={}
def webp(i,**k):f=io.BytesIO();i.save(f,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
img['belt']=webp(Image.open(A+'lisbon-baggage-bit.png').convert('RGB'),quality=88)
for k,f in dict(king='npc/tk-king-back',lulu='npc/tk-lulu-back').items():img[k]=webp(Image.open(A+f+'.png').convert('RGBA'),lossless=True)
b=Image.open(A+'sydney-belt-bag.png').convert('RGBA');img['bagA']=webp(b,lossless=True)
h,s,v=b.convert('RGB').convert('HSV').split();h=h.point(lambda x:(x+118)%256);c=Image.merge('HSV',(h,s,v)).convert('RGB');c.putalpha(b.getchannel('A'));img['bagB']=webp(c,lossless=True)
m=Image.open(A+'mic-large-v1.png').convert('RGBA');m.thumbnail((200,200));img['mic']=webp(m,lossless=True)
L=json.loads(rd('lines.json'));V={f[:-4]:base64.b64encode(open(f'{H}/voice/{f}','rb').read()).decode() for f in sorted(f'{k}-{n}.mp3' for k in L for n in ('c','r','cs','rs','x'))};assert len(V)==len(L)*5
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');h=rd('index.src.html')
for k,v in (('/*CSS*/',rd('style.css')),('__IMG__',J(img)),('__VOICE__',J(V)),('__LINES__',J(L)),('__TIMES__',J(json.loads(rd('times.json')))),('__EAR__',rd('ear.js')),('__PLAY__',rd('play.js'))):assert k in h,k;h=h.replace(k,v,1)
open(O,'w',encoding='utf-8').write(h);print(round(len(h)/1e6,2),'MB 絵',len(img),'声',len(V))
