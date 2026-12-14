/* タスク231(恒常テストの道具・ブラウザ不要): 生成ページの音の部品(Snd)を node の vm でそのまま動かし、マップの音楽を記録する。
   Web Audio は作り物(鳴らさない)。発振器の種類・高さ・始まる時刻と、プレーヤーが残す記録(window.__MM231rec)を集める。
   見るもの: どの都市も同じメロディ(高さと長さの並び)・同じ低音・同じ打楽器の位置・同じ速さ / 楽器(音色)は都市ごとに違う。
   耳で聞いた感じそのものは見ない(実機で確認)。
   使い方: node mapmusic231_harness.js <リポジトリの根> '<{"ページ":{"snd":"都市"}}>' → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const ROOT=process.argv[2],PAGES=JSON.parse(process.argv[3]);
function param(rec,name){return {value:0,setValueAtTime(v,t){if(rec&&name==='freq')rec.f.push([v,t]);this.value=v},exponentialRampToValueAtTime(v,t){if(rec&&name==='freq')rec.f.push([v,t])},linearRampToValueAtTime(){},cancelScheduledValues(){}}}
function node(kind,rec){const n={kind,rec,outs:[],connect(x){n.outs.push(x);return x},disconnect(){}};return n}
function makeAC(log){
 return function AC(){
  log.acRef=this;this.currentTime=0;this.sampleRate=44100;this.state='running';this.destination=node('dest');
  this.resume=()=>{};this.suspend=()=>{};
  this.createGain=()=>{const n=node('gain');n.gain=param();return n};
  this.createDelay=()=>{const n=node('delay');n.delayTime=param();return n};
  this.createBiquadFilter=()=>{const n=node('filter');n.type='lowpass';n.Q=param();n.frequency=param();return n};
  this.createBuffer=(c,len)=>({getChannelData:()=>new Float32Array(len)});
  const ac=this;
  this.createOscillator=()=>{const r={type:'sine',f:[],start:null,lfo:false};const n=node('osc',r);n.frequency=param(r,'freq');
   Object.defineProperty(n,'type',{get(){return r.type},set(v){r.type=v}});n.start=t=>{r.start=t===undefined?ac.currentTime:t;log.push(r)};n.stop=()=>{};
   const c=n.connect;n.connect=x=>{if(x&&x.kind==='gain'&&x.isParam)r.lfo=true;if(x&&x.kind==='filter')r.filter=x.type;return c(x)};return n};
  this.createBufferSource=()=>{const r={type:'noise',f:[],start:null};const n=node('src',r);n.start=t=>{r.start=t===undefined?ac.currentTime:t;log.push(r)};n.stop=()=>{};
   const c=n.connect;n.connect=x=>{if(x&&x.kind==='filter')r.filter=x.type+':'+Math.round(x.frequency.value);return c(x)};return n};
 }
}
function snd(html){const i=html.indexOf('var Snd=(function(){'),j=html.indexOf('\nfunction R(col',i);if(i<0||j<0)throw new Error('Snd が見つからない');return html.slice(i,j)}
const out={pages:{}};
for(const page of Object.keys(PAGES)){
 const P={errs:[],keys:{}};out.pages[page]=P;
 let html;try{html=fs.readFileSync(path.join(ROOT,page),'utf8')}catch(e){P.errs.push('read: '+e.message);continue}
 P.dataCount=(html.match(/function mm231D\(\)\{return mm231D\.d\|\|\(mm231D\.d=/g)||[]).length;
 const m=html.match(/mm231D\.d=(\{.*?\})\)\}/);P.data=m?m[1]:null;
 for(const night of [false,true]){
  for(const key of Object.keys(PAGES[page])){
   const log=[],ls={},listeners={},ivs=[];let hourNow=night?22:12;
   const win={__MM231rec:[]};win.AudioContext=makeAC(log);
   const doc={hidden:false,addEventListener(n,f){(listeners[n]=listeners[n]||[]).push(f)},removeEventListener(){},getElementById:()=>null};
   const ctx={window:win,document:doc,navigator:{},localStorage:{getItem:k=>ls[k]===undefined?null:ls[k],setItem:(k,v)=>{ls[k]=String(v)}},
    TRIP:{hourNow:()=>hourNow},Intl,Math,JSON,Object,Array,String,Number,Date,Float32Array,console,
    Audio:function(){this.play=()=>Promise.resolve();this.setAttribute=()=>{}},
    setInterval:(f)=>{ivs.push(f);return ivs.length},clearInterval:(id)=>{ivs[id-1]=null},setTimeout:()=>0,clearTimeout:()=>{}};
   ctx.window.document=doc;
   try{
    vm.createContext(ctx);vm.runInContext(snd(html)+'\n;this.__Snd=Snd;',ctx,{timeout:5000});
    (listeners.pointerdown||[]).forEach(f=>f({}));
    const S=ctx.__Snd;S.go(key);
    /* 時計を 0.1 秒ずつ進めて、Snd の sched(setInterval)を回す。64歩(8小節)を2回ぶんより長く */
    for(let i=0;i<700;i++){
     ivs.forEach(f=>{if(f){try{f()}catch(e){P.errs.push(key+': '+String(e&&e.message||e))}}});
     if(log.acRef)log.acRef.currentTime+=.1;
    }
    const rec=win.__MM231rec;
    const n0=rec.find(x=>x[1]==='mel'&&x[3]===0),n2b=rec.find(x=>x[1]==='mel'&&x[3]===2);
    const K={night,rec:rec.map(x=>x.slice(0,6)),stepSec:n0&&n2b?Math.round((n2b[6]-n0[6])/2*1e4)/1e4:null};
    /* 音色: メロディだけが鳴る歩(q=3)で、その時刻に始まった発振器・雑音の形 */
    const n2=rec.find(x=>x[1]==='mel'&&x[3]===3);   /* 4歩目: メロディだけが鳴る(低音・打楽器は偶数の歩) */
    if(n2){const f0=440*Math.pow(2,(n2[2]-69)/12),t=n2[6];
     K.sig=log.filter(r=>Math.abs(r.start-t)<1e-6).map(r=>r.type==='noise'?'noise('+(r.filter||'')+')':(r.type+'×'+(r.f.length?(Math.round(r.f[r.f.length-1][0]/f0*100)/100):'?')+(r.filter?'/'+r.filter:'')+(r.f.length>1?'~':''))).sort();}
    P.keys[key+(night?'@night':'')]=K;
   }catch(e){P.errs.push(key+(night?'@night':'')+': '+String(e&&e.stack||e).slice(0,400))}
  }
 }
}
console.log(JSON.stringify(out));
