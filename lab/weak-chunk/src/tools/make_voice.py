"""お手本の声を作る。Kokoro v1.0(Apache-2.0)の合成音声 af_heart。だれかの声の録音・コピーではない。
綴りは変えず、音(発音記号)だけを変える。 c=はっきり(塊だけ) r=つぶす(塊だけ) cs=はっきり(文) rs=つぶす(文) x=つぶす文から塊の所を切りだした声
使い方: make_voice.py <出力フォルダ>  (tts.py の先頭で Kokoro の置き場を見る)"""
import sys,os,json,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from tts import tts,span,R
# 塊: (はっきり, つぶす, 文はっきり, 文つぶす, 強い語1, 強い語2)
C={'canwe':('kˈæn wˈi','kənwi','wˈɛɹ kˈæn wˈi sˈɪt?','wˈɛɹ kənwi sˈɪt?','wˈɛɹ','sˈɪt'),
'wantto':('wˈɑnt tˈu','wɑnə','ˈI wˈɑnt tˈu tɹˈI ɪt.','ˈI wɑnə tɹˈI ɪt.','ˈI','tɹˈI'),
'doyou':('dˈu jˈu','dəjə','wˈʌt dˈu jˈu lˈIk?','wˈʌt dəjə lˈIk?','wˈʌt','lˈIk'),
'itisa':('ˈɪt ˈɪz ˈA','ɪtsə','jˈɛs, ˈɪt ˈɪz ˈA ɡˈɪft.','jˈɛs, ɪtsə ɡˈɪft.','jˈɛs','ɡˈɪft'),
'wewill':('wˈi wˈɪl','wəl','ˌOkˈA, wˈi wˈɪl wˈAt hˈɪɹ.','ˌOkˈA, wəl wˈAt hˈɪɹ.','ˌOkˈA','wˈAt'),
'wasgoingto':('wˈʌz ɡˈOɪŋ tˈu','wəzɡənə','ˈI wˈʌz ɡˈOɪŋ tˈu ˈit.','ˈI wəzɡənə ˈit.','ˈI','ˈit')}
def save(a,f):
    a=np.concatenate([np.zeros(480),a,np.zeros(960)]); k=np.linspace(0,1,120); a[480:600]*=k; a[-1080:-960]*=k[::-1]
    a=a/np.sqrt(np.mean(a[np.abs(a)>.05*np.abs(a).max()]**2))*.13; a=np.clip(a,-.97,.97)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','56k',f],input=a.astype('<f4').tobytes(),check=True)
if __name__=='__main__':
    O=sys.argv[1]; V=sys.argv[2] if len(sys.argv)>2 else 'af_heart'; T={}
    for k,(c,r,cs,rs,s1,s2) in C.items():
        for n,p,v in (('c',c,.92),('r',r,1),('cs',cs,.92),('rs',rs,.95)):
            a,tm=tts(p,V,v); e=np.where(np.abs(a)>.015*np.abs(a).max())[0]; x0=max(0,e[0]-240); x1=e[-1]+720; save(a[x0:x1],f'{O}/{k}-{n}.mp3')
            t=lambda q:[round((z-x0/R+.02)*1000) for z in span(tm,p,q)]
            if n=='rs':
                T[k]={'n':'rs','a':t(s1),'w':t(r),'b':t(s2),'d':round((x1-x0)/R*1000)}
                w=span(tm,p,r); save(a[int(w[0]*R):int(w[1]*R)],f'{O}/{k}-x.mp3')
            if n=='cs': T[k+'-cs']={'w':t(c),'d':round((x1-x0)/R*1000)}
    json.dump(T,open(O+'/../times.json','w'),separators=(',',':')); print(json.dumps(T))
