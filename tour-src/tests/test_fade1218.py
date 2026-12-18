# -*- coding: utf-8 -*-
"""タスク1218: マイクの前後の音の消え方を、ピタッと切る形から なめらかなフェードに。
(1) マップ音楽・場面の音(Snd)は 0.25秒で下げてから止め、終わったら 1.5秒で戻す
(2) 場面の環境音(タスク236)も同じ 0.25秒/1.5秒
(3) 環境音の初期の大きさ .8 → .5。すでに「おんがく」つまみを動かした人(保存値が70以外)は .8 のまま
ブラウザは使わない。各ページから該当の関数を切り出して node で動かし、音量の予定(何秒で何へ)を記録して確かめる。"""
import os, re, json, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGES = ['tour/index.html'] + ['tour/%s/index.html' % c for c in
         ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']]
NG = []; N = [0]
def ok(c, msg, info=None):
    N[0] += 1
    if c: print('OK  ', msg)
    else: NG.append(msg); print('NG  ', msg, '' if info is None else info)

JS = r"""
const src=JSON.parse(require('fs').readFileSync(0,'utf8'));const out={};
// ---- Snd.duck ----
(function(){
 let q=[],now=0;const st=(f,ms)=>{const id=q.length+1;q.push({id,f,at:now+ms,dead:0});return id},ct=id=>{const x=q.find(e=>e.id===id);if(x)x.dead=1};
 const run=ms=>{const end=now+ms;for(;;){const n=q.filter(e=>!e.dead&&e.at<=end).sort((a,b)=>a.at-b.at)[0];if(!n)break;n.dead=1;now=n.at;n.f()}now=end};
 const log=[];const AC={currentTime:10,state:'running',suspend(){this.state='suspended';log.push(['suspend',now])},resume(){this.state='running';log.push(['resume',now])}};
 const gain={value:.85,cancelScheduledValues(t){log.push(['cancel',t])},setValueAtTime(v,t){log.push(['set',v,t])},linearRampToValueAtTime(v,t){log.push(['ramp',v,t]);this.value=v}};
 const master={gain};const window={};let amb=[];window.__ambDuck=f=>amb.push(f);
 const f=new Function('AC','master','mv','duckT','setTimeout','clearTimeout','window',src.duck+'\nreturn duck;');
 const duck=f(AC,master,.85,0,st,ct,window);
 duck(1);out.down=log.filter(x=>x[0]==='ramp');out.suspNow=log.some(x=>x[0]==='suspend');run(200);out.susp200=log.some(x=>x[0]==='suspend');run(200);out.susp400=log.some(x=>x[0]==='suspend');out.suspAt=(log.find(x=>x[0]==='suspend')||[])[1];
 log.length=0;duck(0);out.up=log.filter(x=>x[0]==='ramp');out.resumed=log.some(x=>x[0]==='resume');
 log.length=0;duck(1);run(100);duck(0);run(1000);out.quickSusp=log.some(x=>x[0]==='suspend');
 log.length=0;duck(1);run(20500);out.safety=log.filter(x=>x[0]==='resume').length;out.amb=amb.slice(0,3);
})();
// ---- 環境音 ----
function ambRun(store){
 const LS={getItem:k=>k in store?store[k]:null,setItem:(k,v)=>{store[k]=String(v)}};
 const log=[];const g={value:0,cancelScheduledValues(t){},setValueAtTime(v,t){this.value=v},linearRampToValueAtTime(v,t){log.push(['ramp',+v.toFixed(4),+t.toFixed(4)]);this.value=v},setTargetAtTime(v,t,c){log.push(['target',+v.toFixed(4),c]);this.value=v}};
 const ac={currentTime:5};
 const f=new Function('localStorage','PREF','__g','__ac',src.amb+'\nambOut={gain:__g};ambAC=__ac;return {lvl:AMB_LEVEL,vol:ambVol,level:ambLevel,set:function(d){ambDuck=d},log:__g.log,ac:__ac};');
 g.log=log;
 return f(LS,{bgm:70},g,ac);
}
const a=ambRun({});out.fresh=a.lvl;out.freshVol=a.vol();
a.level();a.set(true);a.level();a.set(false);a.level();out.ambLog=a.log.slice();
a.ac.currentTime=5.5;a.level();out.mid=a.log.slice(-1)[0];a.ac.currentTime=9;a.level();out.after=a.log.slice(-1)[0];
const s2={};ambRun(s2);out.store=s2;out.again=ambRun(s2).lvl;
out.mine=ambRun({kd_prefs_v1:JSON.stringify({bgm:50})}).lvl;
out.def70=ambRun({kd_prefs_v1:JSON.stringify({bgm:70,voice:80})}).lvl;
const s3={kd_prefs_v1:JSON.stringify({bgm:40})};ambRun(s3);s3.kd_prefs_v1=JSON.stringify({bgm:70});out.keepOld=ambRun(s3).lvl;
console.log(JSON.stringify(out));
"""

def cut(s, a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]

for p in PAGES:
    s = open(os.path.join(ROOT, p), encoding='utf-8').read()
    name = p.split('/')[-2] if p.count('/') > 1 else 'haneda'
    try:
        duck = cut(s, ' var DUCK_OUT=', ' function setOn(v)')
        amb = cut(s, 'function ambPref(', 'function ambLoad(')
        amb = cut(s, '/* タスク1218: 環境音の初期の大きさ', 'var ambAC=null') + 'var ambAC=null,ambOut=null,ambDuck=false;\n' + amb
    except ValueError as e:
        ok(False, '%s: フェードの部品が入っている' % name, str(e)); continue
    r = subprocess.run(['node', '-e', JS], input=json.dumps({'duck': duck, 'amb': amb}), capture_output=True, text=True, timeout=60)
    if r.returncode:
        ok(False, '%s: 動かせる' % name, r.stderr[-400:]); continue
    o = json.loads(r.stdout)
    d = o['down']
    ok(len(d) == 1 and d[0][1] <= .0002 and abs(d[0][2] - 10.25) < 1e-9, 'S %s: マイクの前、音楽は 0.25秒でなめらかに下げる' % name, d)
    ok(not o['suspNow'] and not o['susp200'] and o['susp400'] and 300 <= o['suspAt'] <= 400, 'S %s: 下げ終わってから止める(すぐ切らない。%sミリ秒後)' % (name, o['suspAt']), o)
    u = o['up']
    ok(o['resumed'] and len(u) == 1 and abs(u[0][1] - .85) < 1e-9 and abs(u[0][2] - (10 + 1.5)) < 1e-9, 'S %s: 終わったら 1.5秒でゆっくり戻す' % name, u)
    ok(not o['quickSusp'], 'S %s: すぐマイクが終わったときは止めずにそのまま戻す' % name)
    ok(o['safety'] >= 1, 'S %s: 20秒たっても戻らなければ自動で戻す(前のまま)' % name)
    ok(o['amb'] == [1, 0, 1], 'S %s: 環境音にも同じ合図が届く' % name, o['amb'])
    al = o['ambLog']
    ok(['ramp', 0, 5.25] in al and ['ramp', 0.5, 6.5] in al, 'A %s: 環境音も 0.25秒で消し、1.5秒で戻す' % name, al)
    ok(o['mid'][0] == 'ramp' and abs(o['mid'][2] - 6.5) < 1e-9 and o['after'][0] == 'target', 'A %s: 戻っている途中に呼ばれても 1.5秒の戻りを早めない' % name, (o['mid'], o['after']))
    ok(o['fresh'] == .5 and abs(o['freshVol'] - .5) < 1e-9 and o['store'].get('kd_amb_level1218') == 'new' and o['again'] == .5,
       'V %s: 初めての人・つまみを動かしていない人は .5(前は .8)' % name, o)
    ok(o['def70'] == .5, 'V %s: 保存はあるがつまみは 70 のままなら .5' % name, o['def70'])
    ok(o['mine'] == .8 and o['keepOld'] == .8, 'V %s: すでにつまみを動かした人は .8 のまま(あとで 70 に戻しても変えない)' % name, (o['mine'], o['keepOld']))

# マイクを始める場所は今までどおり(フェードの開始は録音を始める命令と同時)
for p in PAGES:
    s = open(os.path.join(ROOT, p), encoding='utf-8').read()
    name = p.split('/')[-2] if p.count('/') > 1 else 'haneda'
    ok('AC.suspend()}catch(e){}duckT=' not in s, 'K %s: すぐ止める古い形が残っていない' % name)

print('%d件中 NG %d件' % (N[0], len(NG)))
sys.exit(1 if NG else 0)
