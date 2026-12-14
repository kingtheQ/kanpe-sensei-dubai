/* タスク220(恒常テストの道具・ブラウザ不要): world/index.html から「説明の声の部品(NARRV-BEGIN〜END)」と「説明の字幕の流れ(var OPENING_LINES〜pagehide)」を
   そのまま取り出して node の vm で動かし、Azure が使えるとき・使えないときに、何が声になり、字幕がどう進むかを記録する。
   Azure(中継の /token・Speech SDK)・<audio>・ブラウザの読み上げ(speechSynthesis)は作り物(記録係)。時計は作り物(setTimeout を仮想の時刻で順に進める)。画面の見え方は見ない。
   使い方: node narr220_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const ROOT=process.argv[2];
const html=fs.readFileSync(path.join(ROOT,'world','index.html'),'utf8');
const i0=html.indexOf('/*NARRV-BEGIN*/'),i1=html.indexOf('/*NARRV-END*/');
const j0=html.indexOf('var OPENING_LINES=['),j1=html.indexOf("window.addEventListener('pagehide',stopOpeningNarration);");
if(i0<0||i1<0||j0<0||j1<0){console.log(JSON.stringify({err:'markers'}));process.exit(2)}
const NV_SRC=html.slice(i0,i1),FLOW_SRC=html.slice(j0,j1);

function run(opt){
 opt=opt||{};
 const Q=[];let now=0,seq=0;const log=[];
 function st(fn,ms){const id=++seq;Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const k=Q.findIndex(x=>x.id===id);if(k>=0)Q.splice(k,1)}
 const errs=[];
 function tick(maxMs){const end=now+maxMs;let n=0;while(n<20000){
   // 約束(Promise)の続きを先に流す
   Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(!Q.length||Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push(String(e&&e.message||e))}}
  if(now<end)now=end}
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]}};
 function el(id){return {id,hidden:true,style:{},textContent:'',kids:[],l:{},offsetHeight:opt.boxH||120,
  appendChild(c){this.kids.push(c);return c},addEventListener(t,f){(this.l[t]=this.l[t]||[]).push(f)},
  getBoundingClientRect(){return {top:0,bottom:0}},querySelector(){return null}}}
 const box=el('narrSub');
 const logo={getBoundingClientRect(){return {top:40,bottom:opt.logoBottom||110}}};
 const sTitle=el('sTitle');sTitle.hidden=!!opt.titleHidden;sTitle.querySelector=s=>s==='.logo'?logo:null;
 const cmd=el('cmd');cmd.hidden=false;cmd.getBoundingClientRect=()=>({top:opt.cmdTop||450,bottom:520});
 const els={narrSub:box,sTitle,cmd};
 const document={getElementById:id=>els[id]||null,createElement:t=>({tagName:t,className:'',textContent:''}),head:{appendChild(s){log.push(['sdk_script',s.src,!!s.integrity]);
   st(function(){if(opt.sdk==='fail'){s.onerror&&s.onerror()}else{sandbox.SpeechSDK=SDK;s.onload&&s.onload()}},50)}},
  addEventListener(){}};
 // 作り物の Speech SDK(合成した文と声を記録し、ダミーの音を返す)
 const SDK={ResultReason:{SynthesizingAudioCompleted:9},SpeechSynthesisOutputFormat:{Audio48Khz192KBitRateMonoMp3:'hi'},
  SpeechConfig:{fromAuthorizationToken(tk,rg){log.push(['cfg',tk,rg]);return {}}},
  SpeechSynthesizer:function(){this.speakSsmlAsync=function(ssml,ok,ng){log.push(['ssml',ssml]);st(function(){if(opt.synth==='fail')ng('boom');else ok({reason:9,audioData:{byteLength:1000}})},opt.synthMs||300)};this.close=function(){}}};
 const fetch=function(url){log.push(['fetch',url]);return new Promise(function(res,rej){st(function(){
   if(opt.token==='fail')rej('net');else if(opt.token==='403')res({ok:false,status:403,json:()=>Promise.resolve({})});
   else res({ok:true,json:()=>Promise.resolve({token:'TK',region:'eastus',expiresInSec:600})})},opt.tokenMs||100)})};
 // 作り物の <audio>: play で記録し、audioMs 後に ended
 function Audio(){const a={src:'',volume:1,paused:true,onended:null,onerror:null,
  play(){a.paused=false;const src=a.src;if(src.startsWith('data:'))return Promise.resolve();log.push(['play',src,a.volume,now]);
   if(opt.playFail)return Promise.reject({name:'NotAllowedError'});
   const me=++a.n;st(function(){if(a.n===me&&!a.paused&&a.onended)a.onended()},opt.audioMs||1500);return Promise.resolve()},
  pause(){a.paused=true;a.n++;log.push(['pause',now])},n:0};return a}
 const speechSynthesis={speak(u){log.push(['speechSynthesis',String(u&&u.text)])},cancel(){}};
 function SpeechSynthesisUtterance(t){log.push(['utterance',t]);this.text=t}
 let blobN=0;
 const CHANT={narr(b){log.push(['chant',b])},leave(){},time(){return 0},has(){return false}};
 const sandbox={console,Math,Date:{now:()=>now},JSON,String,Number,Object,Array,Promise,RegExp,Error,
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>0,localStorage,document,fetch,Audio,speechSynthesis,SpeechSynthesisUtterance,
  AbortController:function(){this.signal={};this.abort=function(){}},Blob:function(p,o){this.type=o&&o.type},URL:{createObjectURL:()=>'blob:nv'+(++blobN),revokeObjectURL(){}},
  navigator:{onLine:true},location:{search:opt.search||''},CHANT,
  addEventListener(){} };
 sandbox.window=sandbox;sandbox.$=id=>els[id];
 vm.createContext(sandbox);
 // Promise の続きを作り物の時計の中で流すため、各タイマーのあとにマイクロタスクを空にする(vm の Promise は node 本体のものと同じキュー)
 vm.runInContext(NV_SRC+'\n'+FLOW_SRC+'\n;this.__api={NARRV:NARRV,NARR:NARR,NARR_MS:NARR_MS,play:playOpeningNarration,stop:stopOpeningNarration,LINES:OPENING_LINES,place:narrPlace};',sandbox);
 return {sandbox,api:sandbox.__api,log,box,tick,errs,getNow:()=>now};
}
// マイクロタスク(Promise)を流しながら仮想時間を進める
async function adv(R,ms,step){step=step||10;for(let t=0;t<ms;t+=step){R.tick(step);await new Promise(r=>setImmediate(r))}}
const out={};
(async function(){
 // S1 Azure が使える: 6行とも声(ja-JP-NanamiNeural)で読み、読み終わってから次の行へ。最後まで行って done が1回
 {const R=run({});const seen=[];let done=0;
  const ob=setInterval(()=>{},1000);clearInterval(ob);
  R.api.play(function(){done++});
  let last='';for(let k=0;k<4000;k++){await adv(R,10,10);const t=R.box.hidden?'':String(R.box.textContent);if(t&&t!==last){seen.push([t,R.getNow()]);last=t}if(done)break}
  const ss=R.log.filter(x=>x[0]==='ssml').map(x=>x[1]);
  const plays=R.log.filter(x=>x[0]==='play');
  out.s1={lines:seen.map(x=>x[0]),times:seen.map(x=>x[1]),done,ssml:ss,plays:plays.length,playTimes:plays.map(x=>x[3]),vol:plays.map(x=>x[2]),
   native:R.log.filter(x=>x[0]==='speechSynthesis'||x[0]==='utterance').length,fetch:R.log.filter(x=>x[0]==='fetch').map(x=>x[1]),
   sdk:R.log.filter(x=>x[0]==='sdk_script'),chant:R.log.filter(x=>x[0]==='chant').map(x=>x[1]),hiddenAtEnd:R.box.hidden,top:R.box.style.top,errs:R.errs,trace:R.api.NARRV.trace.slice(0,20)}}
 // S2 中継が使えない(通信の失敗)/ S3 中継が 403 / S4 SDK が読めない / S5 合成の失敗 / S6 再生できない: 声なしの字幕だけで最後まで。機械の読み上げはしない
 for(const [nm,o] of [['s2',{token:'fail'}],['s3',{token:'403'}],['s4',{sdk:'fail'}],['s5',{synth:'fail'}],['s6',{playFail:true}],['s7',{ls:{kd_snd:'off'}}],['s8',{ls:{kd_prefs_v1:JSON.stringify({voice:0})}}],['s9',{search:'?azv=off'}]]){
  const R=run(o);const seen=[];let done=0;R.api.play(function(){done++});let last='';
  for(let k=0;k<6000;k++){await adv(R,10,10);const t=R.box.hidden?'':String(R.box.textContent);if(t&&t!==last){seen.push(t);last=t}if(done)break}
  out[nm]={lines:seen,done,plays:R.log.filter(x=>x[0]==='play').length,native:R.log.filter(x=>x[0]==='speechSynthesis'||x[0]==='utterance').length,
   fetch:R.log.filter(x=>x[0]==='fetch').length,ms:R.getNow(),errs:R.errs}}
 // S10 タップで次の行: 読んでいる声を止めて、次の行を読む
 {const R=run({audioMs:5000});R.api.play(function(){});await adv(R,800,10);
  const p0=R.log.filter(x=>x[0]==='play').length;R.box.l.click&&R.box.l.click;R.api.NARR.next();await adv(R,800,10);
  out.s10={p0,paused:R.log.filter(x=>x[0]==='pause').length,line:String(R.box.textContent),plays:R.log.filter(x=>x[0]==='play').length}}
 // S11 途中で止める(ゲーム開始・画面を離れる): 声も止まり、そのあと何も鳴らない
 {const R=run({});R.api.play(function(){});await adv(R,900,10);const p0=R.log.filter(x=>x[0]==='play').length;R.api.stop();const pz=R.log.filter(x=>x[0]==='pause').length;await adv(R,20000,20);
  out.s11={p0,pz,after:R.log.filter(x=>x[0]==='play').length,hidden:R.box.hidden}}
 // S12 枠の位置: タイトル画面ではロゴの下端+14px。すすむの窓にかかるなら上げる(ロゴの下端+4より上には行かない)。タイトル以外は CSS のまま
 {const a=run({logoBottom:110});a.api.play(function(){});await adv(a,30,10);
  const b=run({logoBottom:150,boxH:200,cmdTop:330});b.api.play(function(){});await adv(b,30,10);
  const c=run({logoBottom:150,boxH:400,cmdTop:330});c.api.play(function(){});await adv(c,30,10);
  const d=run({titleHidden:true});d.api.play(function(){});await adv(d,30,10);
  out.s12={a:a.box.style.top,b:b.box.style.top,c:c.box.style.top,d:d.box.style.top}}
 console.log(JSON.stringify(out));
})().catch(e=>{console.log(JSON.stringify({err:String(e&&e.stack||e)}));process.exit(1)});
