/* 移動音(2026-12-17)の恒常テストの道具(ブラウザ不要): tour-src/movesnd.js をそのまま node の vm で動かし、
   Web Audio は作り物(鳴らさない)にして、作られた発振器・ノイズ・フィルター・音量の動きを記録する。
   耳で聞いた感じそのものは見ない(実機で確認)。
   使い方: node move1217_harness.js <リポジトリの根> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const ROOT=process.argv[2];
const SRC=fs.readFileSync(path.join(ROOT,'tour-src','movesnd.js'),'utf8');

function mk(on){
 const log=[],ivs=[];let hid=0;const lis={};
 function param(rec,name){let v=0;return {get value(){return v},set value(x){v=x;rec.ev.push([name,'value',x,ac.currentTime])},
  setValueAtTime(x,t){v=x;rec.ev.push([name,'set',x,t])},exponentialRampToValueAtTime(x,t){rec.ev.push([name,'exp',x,t])},linearRampToValueAtTime(x,t){rec.ev.push([name,'lin',x,t])},cancelScheduledValues(){}}}
 function node(kind){const rec={kind,ev:[],start:null,stopAt:null,type:null,ftype:null,outs:[],loop:false};const n={rec,connect(x){rec.outs.push(x&&x.rec?x.rec:'param');return x},disconnect(){rec.disc=true}};return n}
 const ac={currentTime:0,sampleRate:44100,state:'running',destination:{rec:{kind:'dest'}},
  createGain(){const n=node('gain');n.gain=param(n.rec,'gain');log.push(n.rec);return n},
  createBuffer(c,len){return {getChannelData:()=>new Float32Array(len)}},
  createBiquadFilter(){const n=node('filter');n.frequency=param(n.rec,'freq');n.Q=param(n.rec,'q');
   Object.defineProperty(n,'type',{get(){return n.rec.ftype},set(v){n.rec.ftype=v}});log.push(n.rec);return n},
  createOscillator(){const n=node('osc');n.frequency=param(n.rec,'freq');
   Object.defineProperty(n,'type',{get(){return n.rec.type},set(v){n.rec.type=v}});
   n.start=t=>{n.rec.start=t===undefined?ac.currentTime:t};n.stop=t=>{n.rec.stopAt=t===undefined?ac.currentTime:t};log.push(n.rec);return n},
  createBufferSource(){const n=node('noise');n.buffer=null;Object.defineProperty(n,'loop',{get(){return n.rec.loop},set(v){n.rec.loop=v}});
   n.start=t=>{n.rec.start=t===undefined?ac.currentTime:t};n.stop=t=>{n.rec.stopAt=t===undefined?ac.currentTime:t};log.push(n.rec);return n}};
 const ctx={Math,JSON,Object,Array,String,Number,Float32Array,
  setInterval:(f,ms)=>{ivs.push({f,ms,on:true});return ivs.length},clearInterval:id=>{if(ivs[id-1])ivs[id-1].on=false},
  setTimeout:()=>0,clearTimeout:()=>{},
  document:{get hidden(){return !!hid},addEventListener(n,f){(lis[n]=lis[n]||[]).push(f)}}};
 vm.createContext(ctx);vm.runInContext(SRC+'\n;this.__mk=makeMove241;',ctx,{timeout:5000});
 const env={ac:()=>ac,out:a=>a.destination,on:()=>on,vol:()=>1};
 const M=ctx.__mk(env);
 function advance(sec){const n=Math.round(sec/.05);for(let i=0;i<n;i++){ac.currentTime+=.05;ivs.forEach(x=>{if(x.on)x.f()})}}
 return {M,log,ac,advance,ivs,lis,setHidden:v=>{hid=v;(lis.visibilitychange||[]).forEach(f=>f())},KINDS:ctx.__mk.KINDS};
}
/* 記録の要約 */
function sum(log,since){
 const L=log.slice(since||0),osc=L.filter(r=>r.kind==='osc'),nz=L.filter(r=>r.kind==='noise'),fl=L.filter(r=>r.kind==='filter'),gn=L.filter(r=>r.kind==='gain');
 const fv=r=>r.ev.filter(e=>e[0]==='freq').map(e=>e[2]);
 const dest=g=>g.outs.some(o=>o&&o.kind==='dest');
 const inner=gn.filter(g=>!dest(g));
 const gmax=g=>Math.max(0,...g.ev.filter(e=>e[0]==='gain').map(e=>e[2]));
 return {osc:osc.length,noise:nz.length,filter:fl.length,gain:gn.length,
  oscTypes:[...new Set(osc.map(r=>r.type))].sort(),
  oscFmin:Math.min(...osc.flatMap(fv),1e9),oscFmax:Math.max(0,...osc.flatMap(fv)),
  filterFmax:Math.max(0,...fl.flatMap(fv)),filterTypes:[...new Set(fl.map(r=>r.ftype))].sort(),
  innerGainMax:Math.max(0,...inner.map(gmax)),masterGainMax:Math.max(0,...gn.filter(dest).map(gmax)),
  loopNoise:nz.filter(r=>r.loop).length,
  sig:JSON.stringify([osc.map(r=>[r.type,+(fv(r)[0]||0).toFixed(1)]).slice(0,12),fl.map(r=>[r.ftype,Math.round(fv(r)[0]||0)]).slice(0,12)])}}
/* 音の大きさの上限の見積り(作り物の耳): 発振器・ノイズごとに、出口までの音量の最大値の積。マスター(出口の手前の音量。つまみの倍率)は 1 として数える。
   すべてが同じ山で重なったときの足し算なので、ほんとうの山よりかなり大きめに出る(安全側) */
function peaks(log){
 const gm=g=>Math.max(0,...g.ev.filter(e=>e[0]==='gain').map(e=>e[2]));
 const toDest=(r,seen)=>{if(!r||r==='param')return 0;if(r.kind==='dest')return 1;if(seen.has(r))return 0;seen.add(r);let best=0;
  const own=r.kind==='gain'&&r.outs.some(o=>o&&o.kind==='dest')?1:(r.kind==='gain'?gm(r):1);
  for(const o of r.outs){const v=toDest(o,seen);if(v>best)best=v}return best*own};
 const srcs=log.filter(r=>r.kind==='osc'&&r.type||r.kind==='noise');
 const vals=srcs.map(r=>toDest(r,new Set()));
 const cont=srcs.filter(r=>r.loop||(r.kind==='osc'&&(r.stopAt===null||r.stopAt-r.start>1))).map(r=>toDest(r,new Set()));   /* ずっと鳴っている層だけの足し算 */
 return {peakMax:Math.max(0,...vals),contSum:cont.reduce((a,b)=>a+b,0),sources:srcs.length}}
function hits(log,since,fmin,fmax){   /* 短いノイズの粒(バンドパス)の始まりの時刻 */
 const fl=new Map();log.slice(since||0).filter(r=>r.kind==='filter').forEach(f=>fl.set(f,f.ev.filter(e=>e[0]==='freq')[0]));
 const out=[];
 log.slice(since||0).filter(r=>r.kind==='noise'&&!r.loop).forEach(n=>{const f=n.outs.find(o=>o&&o.kind==='filter');if(!f)return;const fr=(f.ev.find(e=>e[0]==='freq')||[])[2];if(f.ftype==='bandpass'&&fr>=fmin&&fr<=fmax)out.push(+n.start.toFixed(3))});
 return out.sort((a,b)=>a-b)}
const out={kinds:{},};
const KS=['taxi','bus','train','tram','boat','walk'];
for(const k of KS){
 const h=mk(true),M=h.M;const r={};
 r.ret=M.set(k);r.now=M.now();
 if(k==='walk'){for(let i=0;i<6;i++){M.step();h.advance(.15)}}else h.advance(4);
 const s=sum(h.log);Object.assign(r,s);Object.assign(r,peaks(h.log));
 r.activeIv=h.ivs.filter(x=>x.on).length;
 if(k==='train')r.gata=hits(h.log,0,1200,1300),r.goto=hits(h.log,0,860,900);
 if(k==='tram')r.gata=hits(h.log,0,1400,1500),r.goto=hits(h.log,0,990,1010);
 if(k==='walk'){const fvs=h.log.filter(x=>x.kind==='osc').map(x=>x.ev.filter(e=>e[0]==='freq')[0][2]);r.stepF=fvs;r.stepCount=h.log.filter(x=>x.kind==='osc').length}
 const before=h.log.length;
 M.stop();h.advance(.5);
 r.afterNow=M.now();r.activeIvAfter=h.ivs.filter(x=>x.on).length;
 r.stopped=h.log.filter(x=>(x.kind==='osc'||x.kind==='noise')&&x.loop===(x.kind==='noise'?true:x.loop)&&x.stopAt!==null).length;
 r.unstoppedLoops=h.log.filter(x=>x.kind==='noise'&&x.loop&&x.stopAt===null).length+h.log.filter(x=>x.kind==='osc'&&x.stopAt===null).length;
 r.stepAfterStop=M.step();
 out.kinds[k]=r}
/* 音オフ */
{const h=mk(false);out.off={set:h.M.set('taxi'),step:h.M.step(),plane:h.M.plane(5.5),logLen:h.log.length,now:h.M.now()}}
/* 同じ手段を続けて呼んでも、鳴らし直さない／ちがう手段は前を止める／知らない手段はタクシー／歩きは歩き以外で step しても鳴らない */
{const h=mk(true),M=h.M;M.set('taxi');const n1=h.log.length;const again=M.set('taxi');out.same={again,added:h.log.length-n1};
 const firstNodes=h.log.slice();M.set('train');h.advance(.5);out.switch={now:M.now(),oldStopped:firstNodes.filter(x=>x.kind==='osc'||x.kind==='noise').every(x=>x.stopAt!==null)};
 out.unknown=mk(true).M.set('hovercraft');
 const h2=mk(true);h2.M.set('taxi');out.stepInTaxi=h2.M.step();
 const h3=mk(true);h3.M.set('train');h3.setHidden(true);h3.advance(.4);out.hidden={now:h3.M.now()}}
/* 飛行機 */
{const out2={};
 for(const T of [5.5,3,10,1]){const h=mk(true),M=h.M;const P=M.plane(T);out2[T]={P};}
 const h=mk(true),M=h.M,P=M.plane(5.5);h.advance(.5);
 const s=sum(h.log);const osc=h.log.filter(r=>r.kind==='osc');
 const engine=osc.find(r=>r.type==='sawtooth');const evs=engine.ev.filter(e=>e[0]==='freq');
 const thumps=osc.filter(r=>r.type==='sine').map(r=>{const e=r.ev.filter(x=>x[0]==='freq');return {t:+r.start.toFixed(3),f0:e[0][2],f1:e[1]?e[1][2]:null}}).sort((a,b)=>a.t-b.t);
 const t0=osc[0].start;
 out.plane={plan:P,sum:s,peaks:peaks(h.log),engine:evs.map(e=>[e[1],e[2],+(e[3]-t0).toFixed(3)]),thumps:thumps.map(x=>({...x,t:+(x.t-t0).toFixed(3)})),
  loopNoise:h.log.filter(r=>r.kind==='noise'&&r.loop).length,now:M.now(),plans:{}};
 for(const T of [3,5.5,10,1,'x'])out.plane.plans[T]=M.planPlan(T);
 const hS=mk(true);hS.M.plane(5.5);hS.M.stop();hS.advance(.4);out.plane.stoppedNow=hS.M.now()}
out.KINDS=Object.keys(mk(true).KINDS);out.kindsApi=mk(true).M.kinds;
console.log(JSON.stringify(out));
