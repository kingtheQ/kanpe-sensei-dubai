"""発音カードかるた(lab/sound-karuta・試作。本編には入っていない)の恒常テスト。ブラウザ不要。
K1 10文が本編の台詞そのまま / K2 札の音と、音が入った語が合っている(発音の正解表) / K3 取る・お手つき・早取りの点
K4 全部さわる・でたらめは得にならない / K5 聞き取り(同じとみなす語・対の音の語) / K6 画面の言葉・通信・保存 / K7 まとめた1枚が最新"""
import os,re,json,glob,subprocess,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));S=R+'/lab/sound-karuta/src/';rd=lambda f:open(f,encoding='utf-8').read()
L=json.loads(rd(S+'lines.json'));T=json.loads(rd(S+'times.json'));H=json.loads(rd(S+'hear.json'));bad=[]
def ck(n,ok,m=''):
    print(('OK ' if ok else 'NG ')+n,m)
    if not ok:bad.append(n)
src='\n'.join(rd(f) for f in glob.glob(R+'/tour-src/*.py')+glob.glob(R+'/tour-src/*.js')).replace('*','').replace("\\'","'")
ck('K1 10文が本編にある',len(L)==10 and all(x['t'] in src for x in L),[x['t'] for x in L if x['t'] not in src])
# 正解表: この10文に出る全部の語の音(アメリカ英語・CMU辞書を見て手で書いた)。弱く読む語も入れる。r は母音の前だけ
W={'just':'ʌ','two':'uː','apples':'æ l','please':'l iː','okay':'','no':'','flash':'f l æ','touching':'ʌ','yes':'','i':'','have':'æ','some':'ʌ m','gum':'ʌ m','in':'ɪ','my':'m','bag':'æ','big':'ɪ','chips':'ɪ','not':'','thin':'θ ɪ','fries':'f r','done':'ʌ','now':'','open':'','a':'','map':'m æ','and':'æ','try':'r','need':'iː','cold':'l','drink':'r ɪ','good':'ʊ','luck':'l ʌ','safe':'f','flight':'f l','we':'iː','are':'','group':'r uː','three':'θ r iː','like':'l','this':'ð ɪ','small':'m l','spoon':'uː','will':'l ɪ','layer':'l'}
SND=['æ','iː','uː','m','f','θ','l','r'];ng=[]
for x in L:
    ws=[re.sub(r"[^a-z']",'',w.lower()) for w in x['t'].split()]
    for s in SND:
        real={w for w in ws if s in W[w].split()};got=set(x['S'].get(s,[]))
        if bool(real)!=bool(got) or not got<=real:ng.append((x['id'],s,real,got))
    for w,a,b in x['D']:
        if a not in W[w.lower()].split() or b in W[w.lower()].split() or a in SND:ng.append((x['id'],'D',w,a,b))
    if len(T[x['id']][0])!=len(ws) or T[x['id']][0]!=sorted(T[x['id']][0]) or T[x['id']][0][-1]>=T[x['id']][1]:ng.append((x['id'],'times'))
cnt={s:sum(s in x['S'] for x in L) for s in SND}
ck('K2 札の音と語が合う・8音とも3回以上出る',not ng and min(cnt.values())>=3,(ng,cnt))
js="""const R=require(process.argv[1]+'rules.js'),L=require(process.argv[1]+'lines.json'),T=require(process.argv[1]+'times.json'),H=require(process.argv[1]+'hear.json');const o={};
const x=L.find(q=>q.id==='s6'),on=R.onset(x,T,'iː');o.t=[R.touch(x,T,'iː',on+1500).pt,R.touch(x,T,'iː',on+1501).pt,R.touch(x,T,'iː',on+3001).pt,R.touch(x,T,'θ',on).pt,R.touch(x,T,'iː',on-121).ok,R.touch(x,T,'iː',on-119).ok];
/* 遊び方ごとの点: 1文ごとに、札を順番にさわる。まちがえると FREEZE だけ止まる */
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647,sh=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=rnd()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const lim=x=>2*T[x.id][1]+R.GAP+R.AFTER;
const mash=(x,from)=>{let t=from,p=0;const got={};for(let k=0;k<40&&t<lim(x);k++)for(const s of sh(R.SND)){if(got[s]||t>=lim(x))continue;const v=R.touch(x,T,s,t);p+=v.pt;if(v.ok)got[s]=1;t+=v.ok?180:R.FREEZE+60;if(Object.keys(x.S).every(s=>got[s]))return p}return p};
const one=x=>{let t=T[x.id][1],p=0;for(const s of sh(R.SND)){const v=R.touch(x,T,s,t);p+=v.pt;t+=v.ok?180:R.FREEZE+60}return p};
const good=(x,d)=>Object.keys(x.S).reduce((a,s)=>a+R.touch(x,T,s,R.onset(x,T,s)+d).pt,0);
const av=f=>{let a=0;for(let i=0;i<2000;i++)a+=L.reduce((p,x)=>p+f(x),0);return Math.round(a/2000)};
o.s={good:L.reduce((a,x)=>a+good(x,900),0),slow:L.reduce((a,x)=>a+good(x,2500),0),mash0:av(x=>mash(x,0)),mash1:av(x=>mash(x,T[x.id][1])),all8:av(one)};
o.h=[R.hear(['two apples please'],['two','apples','please'],H).ok.length,R.hear(['2 apple'],['two','apples'],H).ok.length,R.hear(['flush'],['flash'],H).ng[0][1],R.hear(['flush','flash'],['flash'],H).ok[0],R.hear(['tree'],['three'],H).ng[0][1],R.hear(['banana'],['map'],H)];console.log(JSON.stringify(o))"""
o=json.loads(subprocess.run(['node','-e',js,S],capture_output=True,text=True,check=True).stdout)
ck('K3 点: 1.5秒まで30・3秒まで20・あとは10・お手つき−20・音の前はお手つき',o['t']==[30,20,10,-20,False,True],o['t'])
s=o['s'];ck('K4 全部さわる人・でたらめな人は、聞いて取る人に勝てない(点はマイナス)',s['good']>s['slow']>0>max(s['mash0'],s['mash1'],s['all8']),s)
ck('K5 聞き取り',o['h'][:5]==[3,2,'flush','flash','tree'] and o['h'][5]['ok']==[] and o['h'][5]['ng']==[],o['h'])
ck('K5 同じとみなす語と、対の音の語が重ならない',all(not({k,*a}&set(b)) for k,(a,b) in H.items()))
pg=rd(S+'index.src.html')+rd(S+'play.js')
ck('K6 勉強っぽい言葉が無い',not re.search('復習|テスト|測定|レッスン|正解|不正解|練習',pg),re.findall('復習|テスト|測定|レッスン|正解|不正解|練習',pg))
ck('K6 通信・保存・録音のコードが無い',not re.search(r'fetch\(|XMLHttp|sendBeacon|WebSocket|localStorage|indexedDB|MediaRecorder|getUserMedia',pg))
b=rd(R+'/lab/sound-karuta/index.html');ck('K7 まとめた1枚が、いまの部品から作られている',all(rd(S+f).strip() in b for f in('rules.js','play.js','style.css')) and all(json.dumps(x['t']) in b for x in L) and json.dumps(T,separators=(',',':')) in b)
ng=[f for f in glob.glob(R+'/tour-src/*.py')+glob.glob(R+'/tour-src/*.js')+[R+'/index.html',R+'/tour/index.html'] if os.path.exists(f) and 'sound-karuta' in rd(f)];ck('K8 本編から つながっていない',not ng,ng)
print('NG %d'%len(bad));sys.exit(1 if bad else 0)
