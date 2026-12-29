"""写し(s_<町>)のページを、試作ページの部品にする。 make.py code..."""
import json,os,re,sys,subprocess
sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__))+'/'; N=os.path.dirname(os.path.dirname(H)); sys.path.insert(0,N); W0=os.environ.get('NCW','/home/user/nc'); import relay_data as RD, nckit
O=W0+'/proto/out/'
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
HEAD=open(H+'head.html',encoding='utf-8').read()
HEAD=HEAD.replace("var __OWP=parent.OWP;","var __OWP=parent.OWP;try{var __SRP=parent.SpeechRecognition||parent.webkitSpeechRecognition;window.SpeechRecognition=window.webkitSpeechRecognition=__SRP}catch(e){}",1)
W=open(os.path.join(N,'../../relay/worker.js'),encoding='utf-8').read()
arr=re.search(r"const TEACHER_PROMPT = \[(.*?)\]\.join",W,re.S).group(1)
P=json.loads(subprocess.run(['node','-e','console.log(JSON.stringify(['+arr+'].join("\\n")))'],capture_output=True,text=True,check=True).stdout)
P=P[:P.index('Output format.')]+P[P.index('About FIX:'):P.index('Example:\nFIX')]
T1='You are the teacher at a small English-conversation café in Nairobi, Kenya. You are a cheerful, warm, easygoing man.'
T2=T1+' A traveler has sat down at your table for a friendly chat, and this café is a place to practice real conversation. You are never in a hurry.'
assert T2 in P
ADD=json.load(open(H+'prompt_add.json',encoding='utf-8'))
def tp(q,s): return q.replace('travel, Nairobi, food and drinks','travel, %s, food and drinks'%s)
PR={}
C={}
for c in sys.argv[1:]:
    X=nckit.City(c); m=X.m; en=m.CITY['en']; w=RD.CITY[en]; R=W0+'/s_%s/'%c
    s=open(R+'tour/%s/index.html'%m.CITY['page'],encoding='utf-8').read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(c,s.count(a),a[:90]); s=s.replace(a,b)
    s=re.sub(r'https://kanpe-speech-relay\.[a-z0-9]+\.workers\.dev','',s)
    s=s.replace('https://api.open-meteo.com/','https://off.invalid/').replace('https://cdn.jsdelivr.net/npm/microsoft-cognitiveservices-speech-sdk','https://off.invalid/sdk')
    s=re.sub(r"(['\"`(])(?:\.\./tour/|\.\./|)assets/",r'\1tour/assets/',s)
    s=re.sub(r'(?<![\w$.\'"/-])(?:window\.)?location(?=\.(?:search|pathname|hash|href|reload|protocol|replace|origin|host|assign)\b)','PLOC',s)
    s=re.sub(r'<link rel="manifest"[^>]*>|<link rel="(?:apple-touch-)?icon"[^>]*>','',s); s=re.sub(r'<!--SW1225-->.*?<!--/SW1225-->','',s,flags=re.S)
    i=s.index("function chatUrl(){return");j=s.index('\n',i);s=s[:i]+"function chatUrl(){return 'page'}"+s[j:]
    rep("  fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(st.role","  __OWP.chat(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(st.role")
    rep('CHATWAIT=15000','CHATWAIT=60000'); rep('swaps:0,downMs:60000','swaps:0,downMs:5000')
    rep('requestAnimationFrame(frame);\n})();',"setTimeout(function(){var m=/[?&]nc=([a-z_0-9]+)/.exec(PLOC.search);if(!m)return;var v=m[1],pl=null;for(var k in PBY)if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}if(!pl)pl=PBY[Object.keys(PBY)[0]];if(DLG[v])startVid(pl,v)},700);\nrequestAnimationFrame(frame);\n})();")
    for b in ('workers.dev','kanpe-speech-relay'): assert b not in s,(c,b)
    k=s.index('<head>')+6; s=s[:k]+HEAD+s[k:]
    open(O+'p-%s.html'%c,'w',encoding='utf-8').write(s)
    t={}
    for g in 'fm':
        L=m.TEACHERS[g]; t[L['name']]=tp(P,en).replace(T1,'You are %s, a teacher at a small English school in %s.'%(L['name'],w)).replace('Stay as the café teacher.','Stay as the teacher.')+'\n'+ADD['all'].replace('{L1}',L['line'][0]).replace('{L2}',L['line'][4])
    st=RD.STRANGER[en]
    PR[en]=dict(t=t,s=tp(P,en).replace(T2,'You are '+st[0]+'. You are not a teacher. A traveler you have never met started a little small talk with you. '+st[1]+' This is a short, light chat between strangers, so keep it easy and friendly.')
        .replace("Never ask for the traveler's real name, address, phone number, e-mail, school or workplace.","Never ask for the traveler's real name, address, phone number, e-mail, school or workplace. Never talk about money or prices, alcohol, religion, politics, bodies, health or age.").replace('Stay as the café teacher.','Stay as yourself, a local person.').replace('answer as the teacher with','answer as yourself with'))
    r=json.load(open(W0+'/proto/rec_%s.json'%c)); n=nckit.counts(X)
    C[c]=dict(ja=m.CITY['ja'],en=en,page=m.CITY['page'],iata=m.CITY['iata'],tz=r['tz'],n=len(X.sc),t=n['turns'],w=len(m.WORDS),scn=[[{'fr_meet':'fr_%s_meet'%c,'fr_trouble':'fr_hon_trouble','fr_event':'fr_hon_event'}.get(x['id']) or X.vid(x['id']),x['place'],x['title'] or X.people.get(x['who'],{}).get('ja','')] for x in X.sc],pl=dict((k,v['name']) for k,v in m.PLACES.items()),rec=r['rec'])
json.dump(PR,open(O+'talk.json','w'),ensure_ascii=False); json.dump(C,open(O+'towns.json','w'),ensure_ascii=False,separators=(',',':'))
IDX=json.load(open(O+'index.json'))
h=open(H+'shell.html',encoding='utf-8').read().replace('/*GROUPS*/[]',J(sorted(set(IDX.values())))).replace('/*TOWNS*/[]',J([[c,v['ja'],v['en'],v['iata'],v['page'],v['n'],v['t'],v['w']] for c,v in C.items()]))
open(O+'index.html','w',encoding='utf-8').write(h)
print({f:round(os.path.getsize(O+f)/1e6,2) for f in sorted(os.listdir(O)) if os.path.isfile(O+f)})
