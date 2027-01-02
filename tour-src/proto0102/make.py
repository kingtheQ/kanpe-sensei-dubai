import json,re,os,sys,datetime
sys.dont_write_bytecode=True
# 試作ページを作る: make.py <リポジトリの根> <作業の置き場>  (先に snap.js で rec_<町>.json、pack.py で絵)
R=os.path.abspath(sys.argv[1])+'/'; W0=os.path.abspath(sys.argv[2])+'/'; O=W0+'out/'; H=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,R+'tour-src/tools')
import char_rollout; D=char_rollout.load_pages()
TN=dict(nbo='ナイロビ',doh='ドーハ',rvn='ロヴァニエミ',ath='アテネ',rom='ローマ',zur='チューリッヒ',fra='フランクフルト',lon='ロンドン',lis='リスボン',nyc='ニューヨーク',hnl='ホノルル',syd='シドニー',sin='シンガポール',bkk='バンコク')
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
cl=lambda s:(s or '').replace('*','')
PG=dict(NBO=('nbo',''),JFK=('nyc','newyork'),HNL=('hnl','honolulu'),LON=('lon','london'),SIN=('sin','singapore'))
HEAD=open(H+'head.html',encoding='utf-8').read().replace("var __OWP=parent.OWP;","var __OWP=parent.OWP;try{var __SRP=parent.SpeechRecognition||parent.webkitSpeechRecognition;window.SpeechRecognition=window.webkitSpeechRecognition=__SRP}catch(e){}",1)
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
    s=s.replace(a,"setTimeout(function(){var m=/[?&]nc=([a-z_0-9]+)/.exec(PLOC.search);if(!m)return;var v=m[1],pl=null;for(var k in PBY)if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}if(!pl)pl=PBY[Object.keys(PBY)[0]];if(!DLG[v])return;startVid(pl,v);},700);\nrequestAnimationFrame(frame);\n})();")
    # 自由な会話: 本物のAIは呼ばない。決まった返事を返す作り物(head.html)につなぐ
    import re as _r
    s,q_=_r.subn(r"function chatUrl\(\)\{return [^\n]*?'/chat':''\}","function chatUrl(){return 'https://mock.invalid/chat'}",s); assert q_==1,(c,'chat',q_)
    q_=s.count('function noteDue(){return !self.down()&&aiNoteDue1224()}'); assert q_==1,(c,'note',q_); s=s.replace('function noteDue(){return !self.down()&&aiNoteDue1224()}','function noteDue(){return false}')
    for b in ('workers.dev','kanpe-speech-relay'): assert b not in s,(c,b)
    i=s.index('<head>')+6; s=s[:i]+HEAD+s[i:]
    open(O+'p-%s.html'%c,'w',encoding='utf-8').write(s)
    r=json.load(open(W0+'rec_%s.json'%c)); pick=lambda k: next(x for x in r['rec'] if x['k']==k); REC[c]=dict(tz=r['tz'],city=pick('city'))
    TOWNS.append(dict(c=c,n=TN[k],path='/tour/'+(p+'/' if p else '')))
# ルルの誘い: ホテルに着いたあとの地図から
for c,v in (('NBO','nbo_room'),('LON','lon_hotel1')): REC[c]['hot']=v
SC=[('NBO','nbo_eikaiwa1','英会話カフェ(カンペと、自由な会話)'),('NBO','nbo_safari','ナイロビのサファリ'),('JFK','nyc_immig1','ニューヨークの入国審査'),('HNL','hnl_cafe1','ホノルルのカフェ'),('LON','lon_shop1','ロンドンのお店'),('SIN','sin_ktv1','シンガポールのカラオケ')]
import subprocess
sys.path.insert(0,R+'tour-src'); import verbs0102_data as VD
def best(k):   # 光る質問がいちばん多い場面
    b=(0,'')
    for v,d in D.items():
        if v[:3]!=k or re.search(r'_(ev|x|rv|chat|ft|cafe242|sch|les)',v) or d.get('win') or d.get('ev'): continue
        n=sum('?' in (l.get('n') or '') for l in d['lines'])
        if n>b[0]: b=(n,v)
    return b[1]
SC=[(c,v or best(PG[c][0]),n+('' if v else 'の'+D[best(PG[c][0])]['who'].replace('Front desk','ホテルの受付'))) for c,v,n in SC]
h=open(H+'shell.html',encoding='utf-8').read().replace('/*TOWNS*/[]',J(TOWNS)).replace('/*SC*/[]',J(SC)).replace('/*REC*/{}',J(REC))
open(O+'index.html','w',encoding='utf-8').write(h)
print(SC,{f:round(os.path.getsize(O+f)/1e6,2) for f in sorted(os.listdir(O)) if f.endswith('.html')})
