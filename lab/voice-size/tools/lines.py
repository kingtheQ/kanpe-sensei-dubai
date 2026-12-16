import sys, os, json, collections
sys.path.insert(0,'/home/claude/kanpe-sensei-dubai/tour-src')
import data, voice_data, stayref_data
payload,_=voice_data.azv_payload(data.D); sp=payload['sp']
rows=[]
for d in data.D:
    c=voice_data.scene_country(d['id']) or 'none'
    for p in d.get('pairs',[]):
        if isinstance(p,tuple): npc=p[0]
        elif isinstance(p,dict): npc=p.get('n') or p.get('npc')
        else: continue
        if isinstance(npc,str) and npc: rows.append((c,d['id'],npc))
for code,cc in stayref_data.payload()['c'].items():
    for kd in ('arr','tom','later','again'): rows.append((code,'stayref',cc[kd]))
by=collections.defaultdict(lambda:[0,0])
for c,i,t in rows: by[c][0]+=1; by[c][1]+=len(t)
tot=sum(v[1] for v in by.values())
print('lines',len(rows),'chars',tot, 'avg chars/line', tot/len(rows))
for c,v in sorted(by.items(), key=lambda x:-x[1][1]): print(c,v)
json.dump(rows,open('/home/claude/work/rows.json','w'),ensure_ascii=False)
