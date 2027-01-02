"""1つの index.html にまとめる。使い方: build.py <出力>   背景・ルル・マイクの絵は本編の絵を小さくして入れる。声(voice/)は make_voice.py で先に作る"""
import sys,os,json,base64,io
from PIL import Image
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');A=H+'/../../../tour/assets/art/';rd=lambda f:open(H+'/'+f,encoding='utf-8').read();img={}
def webp(i,**k):f=io.BytesIO();i.save(f,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
L=json.loads(rd('lines.json'));BT=json.loads(rd('battles.json'))
for b in sorted({x['bg'] for x in L+BT}):i=Image.open(A+b+'.png').convert('RGB');img[b]=webp(i.resize((960,600),Image.LANCZOS),quality=78)
img['lulu']=webp(Image.open(A+'room-lulu-idle.png').convert('RGBA'),lossless=True)
for c in BT:img[c['img']]=webp(Image.open(A+c['img']+'.png').convert('RGBA'),lossless=True)
m=Image.open(A+'mic-large-v1.png').convert('RGBA');m.thumbnail((200,200));img['mic']=webp(m,lossless=True)
T=json.loads(rd('times.json'));V={k:base64.b64encode(open(f'{H}/voice/{k}.mp3','rb').read()).decode() for k in T}
P=[{k:x[k] for k in('id','town','bg','t','S','D')} for x in L]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');h=rd('index.src.html')
for k,v in (('/*CSS*/',rd('style.css')),('__IMG__',J(img)),('__VOICE__',J(V)),('__LINES__',J(P)),('__TIMES__',J(T)),('__HEAR__',J(json.loads(rd('hear.json')))),('__BATTLE__',J(BT)),('__RULES__',rd('rules.js')),('__PLAY__',rd('play.js'))):assert k in h,k;h=h.replace(k,v,1)
open(sys.argv[1],'w',encoding='utf-8').write(h);print(round(len(h)/1e6,2),'MB 絵',len(img),'声',len(V))
