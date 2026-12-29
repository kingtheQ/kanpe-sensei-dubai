"""1つの index.html にまとめる。使い方: build.py <ゲームのリポジトリ> <net.json> <出力>"""
import sys,os,json,base64,io
from PIL import Image
R,N,O=sys.argv[1:4];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');A=R+'/tour/assets/art/';rd=lambda f:open(H+'/'+f,encoding='utf-8').read();img={}
def webp(i,**k):f=io.BytesIO();i.save(f,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
img['beach']=webp(Image.open(A+'honolulu-beach-shower-bit.png').convert('RGB'),quality=88)
for k,f in dict(king='npc/tk-king-back',lulu='npc/tk-lulu-back',uncle='npc/n1224h158-hnl-uncle-front',girl='npc/hnl-sunset-traveler-front',magic='npc/n150h114-h_front',mom='npc/n254h123-a_family').items():img[k]=webp(Image.open(A+f+'.png').convert('RGBA'),lossless=True)
for f in sorted(os.listdir(H+'/img')):img[f[:-4]]=webp(Image.open(H+'/img/'+f).convert('RGBA'),lossless=True)
m=Image.open(A+'mic-large-v1.png').convert('RGBA');m.thumbnail((200,200));img['mic']=webp(m,lossless=True)
L=json.loads(rd('lines.json'));V={k:base64.b64encode(open(f'{H}/voice/{k}.mp3','rb').read()).decode() for k in L}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');h=rd('index.src.html')
for k,v in (('/*CSS*/',rd('style.css')),('__IMG__',J(img)),('__VOICE__',J(V)),('__LINES__',J(L)),('__TIMES__',J(json.loads(rd('times.json')))),('__NET__',J(json.load(open(N)))),('__EAR__',rd('ear.js')),('__PLAY__',rd('play.js'))):assert k in h,k;h=h.replace(k,v,1)
open(O,'w',encoding='utf-8').write(h);print(round(len(h)/1e6,2),'MB 絵',len(img),'声',len(V))
