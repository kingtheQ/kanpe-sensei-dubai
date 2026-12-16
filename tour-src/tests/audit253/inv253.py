import json,os,sys,collections
import os as _o;ROOT=_o.path.abspath(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'..','..','..'));T=ROOT+'/tour-src/tests'
sys.path.insert(0,T+'/audit172');from PIL import Image;import sizes172
src=open(T+'/audit172/measure172.py').read();ns={'os':os,'ROOT':ROOT,'Image':Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')],ns)
raw=json.load(open(sys.argv[1]));out={}
for k,v in raw['M'].items():
    c=v['cfg'];i=c.get('id')
    if not i: continue
    figs=ns['figures']([r for r in v['dr'] if None not in r])
    out.setdefault(i,{'bg':c.get('bg'),'scenes':[],'cfg':c,'figs':figs})['scenes'].append(k)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,default=str)
bg=collections.Counter(v['bg'] for v in out.values())
print(len(out),'ids',len(bg),'bgs', sum(len(v['scenes']) for v in out.values()),'scenes')
print(out['athcafe']['figs'][:3])
