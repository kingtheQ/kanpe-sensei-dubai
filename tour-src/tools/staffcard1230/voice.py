"""試作の決まった文を、Kokoro v1.0(Apache-2.0)で mp3 にする。実在の人の声のまねではない。使い方: voice.py <リポジトリ> <Kokoro> <出力>"""
import sys,os,re,json,subprocess,hashlib,importlib.util
from concurrent.futures import ThreadPoolExecutor
G,K,O=sys.argv[1:4]; sys.dont_write_bytecode=True; sys.path.insert(0,G+'/tour-src'); import staffcard1230_data as D
S="/mnt/project-files/kanpe-callproto1227/ソース-試作4/tools/make_voice.py"; sys.argv=[S,K,O]; sp=importlib.util.spec_from_file_location('mv',S); mv=importlib.util.module_from_spec(sp); sp.loader.exec_module(mv)
mv.V.update(jenny=(2,'a',1.02,1),connor=(25,'b',.98,1),pastry=(16,'a',.96,1),chom=(9,'a',.95,1),lulu=(3,'a',.98,1.1),demo=(12,'a',.95,1))
mv.OV.update({'rainbows':'ɹˈAnbˌOz','remembered':'ɹəmˈɛmbəɹd','robots':'ɹˈObˌɑts','hoo':'hˈu','circuits':'sˈɜɹkəts','café':'kəfˈA','safari':'səfˈɑɹi','connor':'kˈɑnəɹ','jenny':'ʤˈɛni','lisbon':'lˈɪzbən',"doctor":'dˈɑktəɹ'})
J=[]; cl=lambda t:t.replace('*','')
for s in D.scenes().values():
    who=s.get('staff') or 'lulu'
    for l in s['lines']:
        if 'n' in l: J.append((who,l['n']))
        if 'y' in l: J.append(('demo',cl(l['y'])))
    if s['fin']: J.append((who,s['fin']))
h=open(G+'/tour/index.html',encoding='utf-8').read(); g=json.JSONDecoder().raw_decode(h[h.index('var GROW=')+9:])[0]
J+=[('lulu',x[0] if isinstance(x,list) else x) for x in g['praise']]
for t in sys.stdin.read().split('\n') if not sys.stdin.isatty() else []:
    if t.strip(): J.append(('lulu',t.strip()))
i=h.index("  again:['Once more"); J+=[('lulu',a or b) for a,b in re.findall(r"""'([^']+)'|"([^"]+)\"""",h[i:h.index(']',h.index('ack:',i))])]
J=list(dict.fromkeys(J)); M={}; Q=[]; miss=[]
for w,t in J:
    f=w+'-'+hashlib.md5(t.encode()).hexdigest()[:8]
    try: mv.ph(t.replace('…','').replace('...','').replace('-',' '),mv.V[w][1])
    except AssertionError as e: miss.append((w,t,str(e))); continue
    M.setdefault(w,{})[t]=f+'.mp3'; Q.append((f,t.replace('...','').replace('-',' '),w,0))
with ThreadPoolExecutor(4) as ex: R=list(ex.map(mv.one,[q for q in Q if not os.path.exists(O+'/'+q[0]+'.mp3')]))
json.dump(M,open(O+'/map.json','w'),ensure_ascii=False); print(len(Q),'本',round(sum(r[1] for r in R)),'秒'); print('作れない',miss)
