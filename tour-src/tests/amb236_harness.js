/* タスク236(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、場面ごとの環境音を調べる。
   - 音を鳴らす所(AudioContext)と読みこみ(fetch)は作り物。ファイルはリポジトリの中にあるかを見るだけ(音は出さない)
   - 時計は作り物(setTimeout を仮想の時刻で進める)
   使い方: node amb236_harness.js <リポジトリの根> <ページ(''=tour/index.html, doha, …)> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
async function main(){
 const ROOT=process.argv[2],page=process.argv[3]||'';
 const file=path.join(ROOT,'tour',page,'index.html');const dir=path.dirname(file);
 const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T236={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 function run(maxMs){const end=now+maxMs;let n=0;while(Q.length&&n<5000){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}}if(now<end)now=end}
 const made=[];
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},className:'',textContent:'',
  classList:{add(){},remove(){},toggle(){},contains(){return false}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(k,v){o['@'+k]=String(v)},getAttribute(k){return o['@'+k]||null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:100,height:40,right:100,bottom:40}}};
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 const docL={};
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.hidden=false;
 doc.createElement=mkEl;doc.addEventListener=(t,f)=>{(docL[t]=docL[t]||[]).push(f)};
 const ids={};doc.getElementById=id=>(id==='panel'||id==='setPanel')?(ids[id]=ids[id]||mkEl('div')):stub('#'+id);
 doc.body=mkEl('body');
 /* 作り物の Web Audio: 鳴らしたもの・止めたものを記録する */
 const AU={acs:[],starts:[],fetched:[]};
 function Gain(){return {gain:{value:1,cancelScheduledValues(){},setTargetAtTime(v){this.value=v}},connect(){},disconnect(){}}}
 function AC(){this.state='suspended';this.currentTime=0;this.destination={};AU.acs.push(this)}
 AC.prototype.createGain=function(){return Gain()};
 AC.prototype.createBufferSource=function(){const s={buffer:null,loop:false,loopStart:0,loopEnd:0,connect(){},stopped:0,
  start(t,off){AU.starts.push({buf:s.buffer&&s.buffer.k,loop:s.loop,a:s.loopStart,b:s.loopEnd,off:off,dur:s.buffer&&s.buffer.duration});s.on=1},stop(){s.stopped=1;s.on=0}};return s};
 AC.prototype.decodeAudioData=function(ab,ok,ng){if(ab&&ab.k)st(()=>ok({k:ab.k,duration:ab.dur}),5);else st(()=>ng&&ng(new Error('bad')),5)};
 AC.prototype.resume=function(){this.state='running';return Promise.resolve()};
 AC.prototype.suspend=function(){this.state='suspended';return Promise.resolve()};
 function fetchStub(u){u=String(u);AU.fetched.push(u);const f=path.join(dir,u);const okf=fs.existsSync(f);
  let dur=0;try{const m=JSON.parse(fs.readFileSync(path.join(ROOT,'tour-src','amb236_metrics.json'),'utf8'));const k=path.basename(f,'.mp3');if(m[k])dur=m[k].seconds}catch(e){}
  return Promise.resolve({ok:okf,arrayBuffer:()=>Promise.resolve(okf?{k:path.basename(f,'.mp3'),dur}:null)})}
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},
  location:{search:'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  speechSynthesis:{speak(){},cancel(){},pause(){},resume(){},getVoices(){return []},addEventListener(){}},SpeechSynthesisUtterance:function(t){this.text=t},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:fetchStub,performance:{now:()=>now},screen:{width:390,height:844},
  AudioContext:AC};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T236)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T236?ctx.__T236.ev:(()=>undefined);
 const flush=async()=>{for(let i=0;i<6;i++){await new Promise(r=>setImmediate(r));run(50)}};
 const out={page:page||'nairobi',errs};
 const A=ctx.__AMB;
 out.has=!!(A&&A.table);
 if(!out.has){console.log(JSON.stringify(out));return}
 out.snd=A.table.snd;
 /* 1) 全部の場所・全部の場面で、場面の音が決まるか */
 const pj=ev(`(function(){var r=[];for(var m in MODES){(MODES[m].p||[]).forEach(function(pl){
   var vs=(pl.v&&pl.v.length)?pl.v:[null];vs.forEach(function(v){var d=v&&DLG[v]?DLG[v]:{who:''};
    G.view='scene';G.scene={id:pl.id,vid:v,pl:pl,d:d,turns:[],words:[],hub:!v,ctx:{bg:pl.hubBg||''}};
    r.push({mode:m,id:pl.id,vid:v,bg:d.bg||pl.hubBg||'',key:__AMB.keyFor(pl.snd||pl.id)})})})}
   /* タスク241: ナイロビのホテルの部屋(hroom)は地図の場所から外し、ロビーの選択肢から入る。場所の定義(PBY)には残り、部屋の音もこの場所の id で決まるので、同じように数える */
   if(typeof PBY!=='undefined'&&PBY.hroom&&!r.some(function(x){return x.id==='hroom'})){var pr=PBY.hroom;G.view='scene';G.scene={id:pr.id,vid:null,pl:pr,d:{who:''},turns:[],words:[],hub:true,ctx:{bg:''}};r.push({mode:'hsong',id:pr.id,vid:null,bg:'',key:__AMB.keyFor(pr.snd||pr.id)})}
   G.view='map';var mp=[];for(var m2 in MODES)mp.push({mode:m2,key:__AMB.keyFor(MODES[m2].snd)});
   return JSON.stringify({scenes:r,map:mp})})()`);if(pj===undefined){out.errs.push("places: ev undefined");console.log(JSON.stringify(out));return}out.places=JSON.parse(pj);
 /* 2) 動き: 場面に入る → 鳴る / 地図 → 止まる / マイク → 0 / 設定で消す / 🔇 / 音量つまみ */
 const first=out.places.scenes.find(x=>x.key);
 const F={};
 if(first){
  ev(`(function(){var pl=PBY['${first.id}'];G.view='scene';G.scene={id:pl.id,vid:${JSON.stringify(first.vid)},pl:pl,d:${first.vid?`DLG['${first.vid}']`:"{who:''}"},turns:[],words:[]};})()`);
  ctx.__ambGo('x');run(10);await flush();
  F.beforeTap={now:A.now(),want:A.want(),state:AU.acs[0]&&AU.acs[0].state};
  (docL.pointerdown||[]).forEach(f=>f({}));await flush();
  F.afterTap={now:A.now(),state:AU.acs[0]&&AU.acs[0].state,starts:AU.starts.slice(),vol:A.vol()};
  F.expect=first.key;
  ctx.__ambDuck(true);F.duck=ev('ambOut.gain.value');ctx.__ambDuck(false);F.unduck=ev('ambOut.gain.value');
  ev("PREF.bgm=35");ctx.__ambSync();run(10);await flush();F.vol35=A.vol();F.gain35=ev('ambOut.gain.value');ev("PREF.bgm=70");ctx.__ambSync();run(10);await flush();
  ev("PREF.amb=0");ctx.__ambSync();run(10);await flush();F.offPref={now:A.now(),want:A.want()};
  ev("PREF.amb=1");ctx.__ambSync();run(10);await flush();F.onAgain=A.now();
  LS.kd_snd='off';ctx.__ambSync();run(10);await flush();F.offMute=A.now();delete LS.kd_snd;ctx.__ambSync();run(10);await flush();F.onAgain2=A.now();
  doc.hidden=true;(docL.visibilitychange||[]).forEach(f=>f({}));await flush();F.hidden={now:A.now(),state:AU.acs[0].state};
  doc.hidden=false;(docL.visibilitychange||[]).forEach(f=>f({}));await flush();F.visible={now:A.now(),state:AU.acs[0].state};
  ev("G.view='map'");ctx.__ambGo('map');run(10);await flush();F.map=A.now();
  ev("G.view='walk'");ctx.__ambGo('info');run(10);await flush();F.walk=A.now();
  ctx.__ambGo(null);run(10);await flush();F.nullGo=A.now();
  F.kindBeach=ev("G.view='map';__AMB.keyFor('beach')");
  F.fetched=AU.fetched.slice(0,6);
 }
 out.flow=F;
 /* 3) 設定の画面に「まわりの おと」があり、押すと PREF.amb が変わる */
 try{ev('openSettings()')}catch(e){errs.push('openSettings: '+e.message)}
 const tg=made.filter(e=>e.tagName==='BUTTON'&&e['@aria-label']==='まわりの おと');
 out.setting={found:tg.length,pref0:ev('PREF.amb')};
 if(tg.length){tg[tg.length-1].click();out.setting.pref1=ev('PREF.amb');out.setting.saved=JSON.parse(LS.kd_prefs_v1||'{}').amb;tg[tg.length-1].click();out.setting.pref2=ev('PREF.amb')}
 out.texts=made.filter(e=>/まわりの おと|くうこう・えき/.test(String(e.textContent))).map(e=>String(e.textContent));
 console.log(JSON.stringify(out));
}
main().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
