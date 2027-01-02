"""発音カードかるた(lab/sound-karuta・試作。本編には入っていない)の恒常テスト。ブラウザ不要。K1〜K8=ひとりで10文、B1〜B5=だれかと勝負(3戦)。
K1 10文が本編の台詞そのまま / K2 札の音と、音が入った語が合っている(発音の正解表) / K3 取る・お手つき・早取りの点
K4 全部さわる・でたらめは得にならない / K5 聞き取り(同じとみなす語・対の音の語) / K6 画面の言葉・通信・保存 / K7 まとめた1枚が最新"""
import os,re,json,glob,subprocess,sys
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));S=R+'/lab/sound-karuta/src/';rd=lambda f:open(f,encoding='utf-8').read()
L=json.loads(rd(S+'lines.json'));T=json.loads(rd(S+'times.json'));H=json.loads(rd(S+'hear.json'));bad=[]
def ck(n,ok,m=''):
    print(('OK ' if ok else 'NG ')+n,m)
    if not ok:bad.append(n)
src='\n'.join(rd(f) for f in glob.glob(R+'/tour-src/*.py')+glob.glob(R+'/tour-src/*.js')+[R+'/dubai/index.html']).replace('*','').replace("\\'","'")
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
# ---- だれかと勝負
B=json.loads(rd(S+'battles.json'));by={x['id']:x for x in L};BL=[x for b in B for x in b['L'] if isinstance(x,dict)]
ck('B1 勝負の文も本編にある',len(BL)==12 and all(x['t'] in src for x in BL),[x['t'] for x in BL if x['t'] not in src])
# 正解表の続き。ɑ ɪ ɛ も入れる(勝負の場に出る音だけを見る)
W2={**W,**{'lovely':'ʌ l','to':'','meet':'m iː','you':'uː','hot':'ɑ','coffee':'f ɑ','up':'ʌ','front':'f r ʌ','thank':'θ æ','ask':'æ','at':'æ','shop':'ɑ','something':'ʌ m θ ɪ','light':'l','got':'ɑ','travel':'æ l r','card':'ɑ','wish':'ɪ','for':'f','health':'θ l ɛ','see':'iː','thanks':'θ æ','the':'','tip':'ɪ','lulu':'uː l','made':'m','friend':'f r ɛ','yes':'ɛ','one':'ʌ','blue':'uː l','suitcase':'uː','less':'l ɛ','sweet':'iː','milk':'m ɪ l'}}
ng=[]
for b in B:
    for x in b['L']:
        if isinstance(x,str):
            if not set(by[x]['S'])<=set(b['board']):ng.append((b['id'],x,'場に無い札'))
            continue
        ws=[re.sub(r"[^a-z']",'',w.lower()) for w in x['t'].split()]
        for s in b['board']:
            real={w for w in ws if s in W2[w].split()};got=set(x['S'].get(s,[]))
            if bool(real)!=bool(got) or not got<=real:ng.append((x['id'],s,real,got))
        if set(x['S'])-set(b['board']):ng.append((x['id'],'場に無い札'))
        for w,a,c in x['D']:
            if a not in W2[w.lower()].split() or c in W2[w.lower()].split():ng.append((x['id'],'D',w,a,c))
ck('B2 勝負の文の札と、音が入った語が合う',not ng,ng)
have=set();ok=[]
for b in B:
    ok.append(len(b['board'])==8==len(set(b['board'])) and set(b['board'])-set(b['new'])<=(have or set(SND)) and not set(b['new'])&have and len(b['new'])==(2 if have else 0) and all(any(n in x['S'] for x in b['L'] if isinstance(x,dict)) for n in b['new']));have|=set(b['board'])
ck('B3 場は8枚=自分の札＋相手の新しい2枚。8→10→12枚になる',all(ok) and len(have)==12,(ok,len(have)))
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
o.h=[R.hear(['two apples please'],['two','apples','please'],H).ok.length,R.hear(['2 apple'],['two','apples'],H).ok.length,R.hear(['flush'],['flash'],H).ng[0][1],R.hear(['flush','flash'],['flash'],H).ok[0],R.hear(['tree'],['three'],H).ng[0][1],R.hear(['banana'],['map'],H)];
/* 相手つき: 人も手は1つ。最初の札まで m ミリ秒、次からはその7割ずつ。q=気づく割合(仮の数) */
const B=require(process.argv[1]+'battles.json')[1];const duel=(q,m,t)=>{let a=0,b=0;for(let i=0;i<5||a===b;i++){const x=B.L[i%6],ln=v=>v*(.7+.6*rnd()),ev=[],got={};let c=0,n=0;for(const s of Object.keys(x.S).sort((p,r)=>R.onset(x,T,p)-R.onset(x,T,r)))if(rnd()<q){c=Math.max(c,R.onset(x,T,s))+ln(n++?m*.7:m);ev.push([c,0,s])}const P=R.plan(x,T,t,b-a,rnd);for(const s in P)ev.push([P[s],1,s]);for(const [u,w,s] of ev.sort((p,r)=>p[0]-r[0]))if(u<2*T[x.id][1]+R.GAP+R.AFTERV&&!got[s]){got[s]=1;w?b++:a++}}return a-b};
const rate=(q,m,t)=>{let w=0;for(let i=0;i<1000;i++)w+=duel(q,m,t)>0;return Math.round(w/10)},run=(q,m)=>{let t=R.FOE0,w=0;for(let i=0;i<440;i++){const d=duel(q,m,t);if(i>=40)w+=d>0;t=R.next(t,d)}return Math.round(w/4)};
o.d=[rate(.55,4200,R.FOE0),rate(.65,3200,R.FOE0),rate(0,1,12000)];o.r=[run(.55,4200),run(.65,3200),run(.8,2200),run(.92,1300)];o.n=[R.next(5000,8),R.next(5000,1),R.next(5000,-1),R.next(500,9),R.next(12000,-9)];
const q=B.L[0],ps=Array.from({length:300},()=>Object.values(R.plan(q,T,5000,0,rnd)).sort((a,b)=>a-b));o.p=[Math.min(...ps.flat())>T[q.id][1],ps.every(v=>v.every((u,i)=>!i||u-v[i-1]>1500))];console.log(JSON.stringify(o))"""
o=json.loads(subprocess.run(['node','-e',js,S],capture_output=True,text=True,check=True).stdout)
ck('K3 点: 1.5秒まで30・3秒まで20・あとは10・お手つき−20・音の前はお手つき',o['t']==[30,20,10,-20,False,True],o['t'])
s=o['s'];ck('K4 全部さわる人・でたらめな人は、聞いて取る人に勝てない(点はマイナス)',s['good']>s['slow']>0>max(s['mash0'],s['mash1'],s['all8']),s)
ck('K5 聞き取り',o['h'][:5]==[3,2,'flush','flash','tree'] and o['h'][5]['ok']==[] and o['h'][5]['ng']==[],o['h'])
ck('K5 同じとみなす語と、対の音の語が重ならない',all(not({k,*a}&set(b)) for k,(a,b) in H.items()))
ck('B4 相手の速さ: 大差で勝つと2割・勝つと1割はやく、負けると35%ゆっくり(0.5〜12秒)',o['n']==[4000,4500,6750,500,12000],o['n'])
ck('B4 相手は、1回読み終わってから動き、1枚ずつ取る',o['p']==[True,True],o['p'])
ck('B5 はじめての人でも、最初の勝負は8割いじょう勝てる。何もしないと勝てない。続けても、だれでも半分より多く勝てる',min(o['d'][:2])>=80 and o['d'][2]==0 and all(55<=x<=95 for x in o['r']),(o['d'],o['r']))
pg=rd(S+'index.src.html')+rd(S+'play.js')+rd(S+'battles.json')
ck('K6 勉強っぽい言葉が無い',not re.search('復習|テスト|測定|レッスン|正解|不正解|練習',pg),re.findall('復習|テスト|測定|レッスン|正解|不正解|練習',pg))
ck('K6 通信・保存・録音のコードが無い',not re.search(r'fetch\(|XMLHttp|sendBeacon|WebSocket|localStorage|indexedDB|MediaRecorder|getUserMedia',pg))
b=rd(R+'/lab/sound-karuta/index.html');ck('K7 まとめた1枚が、いまの部品から作られている',all(rd(S+f).strip() in b for f in('rules.js','play.js','style.css')) and all(json.dumps(x['t']) in b for x in L+BL) and json.dumps(T,separators=(',',':')) in b)
ng=[f for f in glob.glob(R+'/tour-src/*.py')+glob.glob(R+'/tour-src/*.js')+[R+'/index.html',R+'/tour/index.html'] if os.path.exists(f) and 'sound-karuta' in rd(f)];ck('K8 本編から つながっていない',not ng,ng)
print('NG %d'%len(bad));sys.exit(1 if bad else 0)
