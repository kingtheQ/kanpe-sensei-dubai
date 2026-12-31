import json,re,os,sys,datetime
sys.dont_write_bytecode=True
# 試作ページを作る: make.py <リポジトリの根> <作業の置き場>  (先に snap.js で rec_<町>.json、pack.py で絵)
R=os.path.abspath(sys.argv[1])+'/'; W0=os.path.abspath(sys.argv[2])+'/'; O=W0+'out/'; H=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,R+'tour-src/tools')
import char_rollout; D=char_rollout.load_pages()
TN=dict(nbo='ナイロビ',doh='ドーハ',rvn='ロヴァニエミ',ath='アテネ',rom='ローマ',zur='チューリッヒ',fra='フランクフルト',lon='ロンドン',lis='リスボン',nyc='ニューヨーク',hnl='ホノルル',syd='シドニー',sin='シンガポール',bkk='バンコク')
WHO=json.load(open(H+'who.json'))
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
cl=lambda s:(s or '').replace('*','')
PG=dict(NBO=('nbo',''),DOH=('doh','doha'),RVN=('rvn','rovaniemi'),ATH=('ath','athens'),FCO=('rom','rome'),ZRH=('zur','zurich'),FRA=('fra','frankfurt'),LON=('lon','london'),LIS=('lis','lisbon'),JFK=('nyc','newyork'),HNL=('hnl','honolulu'),SYD=('syd','sydney'),SIN=('sin','singapore'),BKK=('bkk','bangkok'))
HEAD=open(H+'head.html',encoding='utf-8').read().replace("var __OWP=parent.OWP;","var __OWP=parent.OWP;try{var __SRP=parent.SpeechRecognition||parent.webkitSpeechRecognition;window.SpeechRecognition=window.webkitSpeechRecognition=__SRP}catch(e){}",1)
CH=json.load(open(H+'changes.json'))
IRR={'see':'see|saw','have':'have|had','enjoy':'enjoyed','get':'get','going':'going','looking':'looking','waiting':'waiting','staying':'staying','watching':'watch','stay':'stay','sleep':'sleep','like':'like','feel':'feel','prefer':'prefer','want':'want','need':'need','ride':'ride','match':'match','go':'go','think':'think'}
PRI=['staying','stay','going','looking','waiting','watching','sleep','enjoy','feel','prefer','ride','match','see','get','go','think','need','have','want','like']
ORD='immig arr1 bag trolley info1 tram_ticket tram1 locker taxi bus mrt village market safari street shop sachs kleinmarkt bahnhof cafe hotel reindeer java2 dep lounge duty gate'.split()
def RANK(v,k):
    r=v[len(k)+1:]
    for i,p in enumerate(ORD):
        if ('dep' in r and p!='dep'): continue
        if r.startswith(p) or p in r: return i
    return 99
TOWNS=[];REC={}
for c,(k,p) in PG.items():
    s=open(R+'tour/'+(p+'/' if p else '')+'index.html',encoding='utf-8').read()
    s=re.sub(r'https://kanpe-speech-relay\.[a-z0-9]+\.workers\.dev','',s)
    s=re.sub(r'kanpe-speech-relay\.[a-z0-9]+\.workers\.dev','off.invalid',s)
    s=s.replace('https://api.open-meteo.com/','https://off.invalid/').replace('https://cdn.jsdelivr.net/npm/microsoft-cognitiveservices-speech-sdk','https://off.invalid/sdk')
    s=re.sub(r"(['\"`(])(?:\.\./tour/|\.\./|)assets/",r'\1tour/assets/',s)
    s=re.sub(r'(?<![\w$.\'"/-])(?:window\.)?location(?=\.(?:search|pathname|hash|href|reload|protocol|replace|origin|host|assign)\b)','PLOC',s)
    s=re.sub(r'<link rel="manifest"[^>]*>|<link rel="(?:apple-touch-)?icon"[^>]*>','',s); s=re.sub(r'<!--SW1225-->.*?<!--/SW1225-->','',s,flags=re.S)
    a='requestAnimationFrame(frame);\n})();'; assert s.count(a)==1,(c,s.count(a))
    s=s.replace(a,"setTimeout(function(){var m=/[?&]nc=([a-z_0-9]+)/.exec(PLOC.search);if(!m)return;var v=m[1],pl=null;for(var k in PBY)if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}if(!pl)pl=PBY[Object.keys(PBY)[0]];if(DLG[v])startVid(pl,v)},700);\nrequestAnimationFrame(frame);\n})();")
    for b in ('workers.dev','kanpe-speech-relay'): assert b not in s,(c,b)
    i=s.index('<head>')+6; s=s[:i]+HEAD+s[i:]
    open(O+'p-%s.html'%c,'w',encoding='utf-8').write(s)
    r=json.load(open(W0+'rec_%s.json'%c)); REC[c]=dict(tz=r['tz'],rec=next(x for x in r['rec'] if x['k']=='city'))
    sc=[]
    for v in dict.fromkeys(x['scene'] for x in CH if x['scene'][:3]==k):
        L=[]
        for x in [x for x in CH if x['scene']==v]:
            q=''
            for l in D[v]['lines']:
                if l.get('n'): q=cl(l['n'])
                if x['new'] in [cl(o.get('y')) for o in [l]+(l.get('opts') or [])]: break
            Q=[z for z in re.split(r'(?<=[.?!])\s+',q) if z.endswith('?')]; q2=Q[-1] if Q else re.split(r'(?<=[.?!])\s+',q)[-1]
            kq=kn=None
            if x['kind']=='借':
                for q2,w in [(z,w) for w in PRI for z in Q[::-1]]:
                    m=re.search(r'\b(?:'+IRR[w]+r')\b',x['new'].lower())
                    if re.search(r'\b'+w+r'\b',q2.lower()) and m: kq,kn=w,m.group(0);break
                assert kq,(v,q2,x['new'])
            L.append(dict(q=q2,o=x['old'],n=x['new'],j=x['jp'],k=kq,kn=kn))
        sc.append(dict(v=v,w=WHO.get(v) or v,l=L))
    sc.sort(key=lambda x:RANK(x['v'],k))
    if sc: TOWNS.append(dict(c=c,n=TN[k],path='/tour/'+(p+'/' if p else ''),s=sc))
TOP=[['JFK','nyc_immig1','ニューヨークの入国審査'],['HNL','hnl_cafe1','ホノルルのカフェ'],['NBO','nbo_safari','ナイロビのサファリ']]
h=open(H+'shell.html',encoding='utf-8').read().replace('/*TOWNS*/[]',J(TOWNS)).replace('/*TOP*/[]',J(TOP)).replace('/*REC*/{}',J(REC))
open(O+'index.html','w',encoding='utf-8').write(h)
print(len(TOWNS),sum(len(t['s']) for t in TOWNS),sum(len(s['l']) for t in TOWNS for s in t['s']),{f:round(os.path.getsize(O+f)/1e6,2) for f in sorted(os.listdir(O)) if f.endswith('.html')})
for t in TOWNS: print(t['n'],[s['w'] for s in t['s']])
