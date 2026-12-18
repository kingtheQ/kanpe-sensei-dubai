/* タスク1218(恒常テストの道具・ブラウザ不要): 生成ページの音の部品(Snd)を node の vm で動かし、
   OKの都市の地図の曲(mm1218K)がどう読みこまれ、どう鳴らされるかを記録する。Web Audio と fetch は作り物(鳴らさない)。
   使い方: node mapmusic1218_harness.js <リポジトリの根> '<{"ページ":{"snd":"都市"}}>' → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const ROOT=process.argv[2],PAGES=JSON.parse(process.argv[3]);
function param(){const p={value:0,ev:[],setValueAtTime(v,t){p.ev.push(['set',v,t]);p.value=v},linearRampToValueAtTime(v,t){p.ev.push(['lin',v,t])},
 exponentialRampToValueAtTime(v,t){p.ev.push(['exp',v,t])},setTargetAtTime(v,t,c){p.ev.push(['tgt',v,t])},cancelScheduledValues(t){p.ev.push(['cancel',t])}};return p}
let uid=0;
function node(kind){const n={id:++uid,kind,outs:[],connect(x){n.outs.push(x);return x},disconnect(){}};return n}
function makeAC(L){return function AC(){
 const ac=this;L.ac=this;this.currentTime=0;this.sampleRate=44100;this.state='running';this.destination=node('dest');
 this.resume=()=>{};this.suspend=()=>{};
 this.createGain=()=>{const n=node('gain');n.gain=param();L.gains.push(n);return n};
 this.createDelay=()=>{const n=node('delay');n.delayTime=param();return n};
 this.createBiquadFilter=()=>{const n=node('filter');n.Q=param();n.frequency=param();n.gain=param();return n};
 this.createDynamicsCompressor=()=>{const n=node('comp');['threshold','knee','ratio','attack','release'].forEach(k=>n[k]=param());return n};
 this.createBuffer=(c,len)=>({duration:len/44100,getChannelData:()=>new Float32Array(len)});
 this.createOscillator=()=>{const n=node('osc');n.frequency=param();n.detune=param();n.start=()=>{L.osc++};n.stop=()=>{};return n};
 this.createBufferSource=()=>{const n=node('src');n.playbackRate=param();n.start=(t,off)=>{n.started=[t,off];if(n.buffer&&n.buffer.mm)L.srcs.push(n)};n.stop=t=>{n.stopped=t};return n};
 this.decodeAudioData=(ab,ok,ng)=>{L.decodes.push(ab.name);const b={mm:ab.name,duration:ab.dur};return new Promise(r=>setImmediate(()=>{ok&&ok(b);r(b)}))};
}}
function snd(html){const i=html.indexOf('var Snd=(function(){'),j=html.indexOf('\nfunction R(col',i);if(i<0||j<0)throw new Error('Snd が見つからない');return html.slice(i,j)}
const tick=()=>new Promise(r=>setImmediate(r));
(async()=>{
const out={pages:{}};
for(const page of Object.keys(PAGES)){
 const P={errs:[],keys:{}};out.pages[page]=P;
 const html=fs.readFileSync(path.join(ROOT,page),'utf8');
 for(const night of [false,true]) for(const key of Object.keys(PAGES[page])){
  const L={gains:[],srcs:[],decodes:[],fetches:[],osc:0},ls={},listeners={},ivs=[];
  const win={};win.AudioContext=makeAC(L);
  const doc={hidden:false,addEventListener(n,f){(listeners[n]=listeners[n]||[]).push(f)},removeEventListener(){},getElementById:()=>null};
  const fetch=u=>{L.fetches.push(u);return Promise.resolve({ok:true,arrayBuffer:()=>Promise.resolve({name:u,dur:40})})};
  const ctx={window:win,document:doc,navigator:{},fetch,localStorage:{getItem:k=>ls[k]===undefined?null:ls[k],setItem:(k,v)=>{ls[k]=String(v)}},
   TRIP:{hourNow:()=>night?22:12},Math,JSON,Object,Array,String,Number,Date,Float32Array,Promise,console,setImmediate,
   Intl:{DateTimeFormat:function(){return {format:()=>night?'22':'12'}}},
   Audio:function(){this.play=()=>Promise.resolve();this.setAttribute=()=>{}},
   setInterval:f=>{ivs.push(f);return ivs.length},clearInterval:id=>{ivs[id-1]=null},setTimeout:()=>0,clearTimeout:()=>{}};
  ctx.window.document=doc;
  const K={night};
  try{
   vm.createContext(ctx);
   const base=(html.match(/ARTBASE='([^']*)'/)||[])[1];
   vm.runInContext("var ARTBASE="+JSON.stringify(base)+";"+snd(html)+'\n;this.__Snd=Snd;',ctx,{timeout:5000});
   (listeners.pointerdown||[]).forEach(f=>f({}));await tick();
   K.fetchBeforeGo=L.fetches.length;
   const S=ctx.__Snd;S.go(key);
   for(let i=0;i<6;i++)await tick();
   K.fetches=L.fetches.slice();K.decodes=L.decodes.length;K.osc=L.osc;
   const s=L.srcs[0];
   if(s){const g=s.outs[0],m=g&&g.outs[0];
    K.src={n:L.srcs.length,loop:s.loop,loopStart:s.loopStart,loopEnd:s.loopEnd,started:s.started,
     gainEv:g.gain.ev,toMasterDest:!!(m&&m.kind==='gain'&&m.outs.some(x=>x.kind==='dest')),toDelay:!!(m&&m.outs.some(x=>x.kind==='delay')),gOuts:g.outs.length}}
   /* もう一度同じ地図(ページの行き来): 読みこみは1回だけ */
   S.go(null);K.stoppedAfterHalt=s?s.stopped!==undefined:null;
   K.fadeOnHalt=s?s.outs[0].gain.ev.slice(-1)[0]:null;
   S.go(key);for(let i=0;i<6;i++)await tick();
   K.fetches2=L.fetches.length;K.srcs2=L.srcs.length;
   /* 読みこみ中に別の地図へ移ったら、あとから鳴りださない(まだ読んでいない曲で試す: 曲の置き場を一度空にする) */
   S.go(null);
   {const L2={gains:[],srcs:[],decodes:[],fetches:[],osc:0},l2={};const w2={AudioContext:makeAC(L2)};
    const d2={hidden:false,addEventListener(n,f){(l2[n]=l2[n]||[]).push(f)},removeEventListener(){},getElementById:()=>null};w2.document=d2;
    const c2=Object.assign({},ctx,{window:w2,document:d2,fetch:u=>{L2.fetches.push(u);return Promise.resolve({ok:true,arrayBuffer:()=>Promise.resolve({name:u,dur:40})})}});
    vm.createContext(c2);vm.runInContext("var ARTBASE="+JSON.stringify(base)+";"+snd(html)+'\n;this.__Snd=Snd;',c2,{timeout:5000});
    (l2.pointerdown||[]).forEach(f=>f({}));await tick();
    c2.__Snd.go(key);c2.__Snd.go(null);for(let i=0;i<6;i++)await tick();
    K.lateSrc=L2.srcs.length;K.lateFetch=L2.fetches.length}
  }catch(e){P.errs.push(key+(night?'@night':'')+': '+String(e&&e.stack||e).slice(0,500))}
  P.keys[key+(night?'@night':'')]=K;
 }
}
console.log(JSON.stringify(out));
})();
