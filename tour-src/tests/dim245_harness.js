/* タスク245(恒常テストの道具・ブラウザ不要): 「話していない人を暗くする」表示が、キングとルルだけの会話の場面に限られているかを調べる。
   起動のしかたは talk240_harness.js と同じ(生成ページの script を node の vm でそのまま動かす)。
   調べること(各場面で、名前札を Lulu / King / その場面の相手 にした行と、キングのカンペの番(cue)を出し、絵の板・ドットの画面を何コマか描いて、暗さ TALK240.a の最大を測る):
    scenes: 全14ページの台本の場面すべて(DLG のすべての場面)。相手(キングとルル以外)が1行でも話す場面か(台本の番の名前札から、このテストが自分で数える)と、暗さの最大
    hotel : ナイロビのホテルの文字だけの会話(部屋・静かなプール・静かなバー=キングとルルだけ / バー=バーテンダー / ラウンジの歌=歌手)
    ending: エンディング(アルバム。キングとルルだけ)
   使い方: node dim245_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const PNGSZ={};
function pngSize(f){if(f in PNGSZ)return PNGSZ[f];let r=null;try{const fd=fs.openSync(f,'r'),b=Buffer.alloc(24);fs.readSync(fd,b,0,24,0);fs.closeSync(fd);
 if(b.readUInt32BE(12)===0x49484452)r=[b.readUInt32BE(16),b.readUInt32BE(20)]}catch(e){}return PNGSZ[f]=r}
function boot(file){
 const html=fs.readFileSync(file,'utf8'),dir=path.dirname(file);
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T240={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 LS['kanpe-set-v1']=JSON.stringify({v:1,vmode:'pick'});
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;if(typeof fn==='function')Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 function run(ms){const end=now+ms;let n=0;while(Q.length&&n<5000){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}}if(now<end)now=end}
 const made=[],cls={};
 function mkEl(tag,id){const C=new Set();const o={id:id||'',tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},textContent:'',hidden:false,width:1536,height:960,lastElementChild:null,firstElementChild:null,previousElementSibling:null,nextElementSibling:null,offsetParent:null,offsetHeight:0,offsetWidth:0,isConnected:false,parentNode:null,
  classList:{add(...a){a.forEach(x=>C.add(x))},remove(...a){a.forEach(x=>C.delete(x))},toggle(x,f){if(f===undefined)f=!C.has(x);if(f)C.add(x);else C.delete(x);return f},contains(x){return C.has(x)}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:390,height:244,right:390,bottom:244}}};
  Object.defineProperty(o,'className',{get(){return [...C].join(' ')},set(v){C.clear();String(v).split(/\s+/).filter(Boolean).forEach(x=>C.add(x))}});
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 /* #sceneA(絵の板)は描いた絵の名前だけ記録する */
 const rec={on:false,dr:[]};
 const cA=new Proxy({canvas:{id:'sceneA',width:1536,height:960},measureText(){return {width:10}},createLinearGradient(){return {addColorStop(){}}},createRadialGradient(){return {addColorStop(){}}},createPattern(){return null},
  getImageData(x,y,w,h){return {data:new Uint8ClampedArray(Math.max(0,w*h*4)),width:w,height:h}},getTransform(){return {a:1,b:0,c:0,d:1,e:0,f:0}},
  drawImage(im){if(rec.on&&im&&im.src)rec.dr.push(String(im.src).split('/').pop())}},{get(t,k){if(k in t)return t[k];return function(){}},set(t,k,v){t[k]=v;return true}});
 const ids={};const IDS=['panel','msg','who','msgText','tapHint','sceneA'];
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.hidden=false;
 doc.createElement=t=>mkEl(t);doc.getElementById=id=>{if(IDS.indexOf(id)<0)return stub('#'+id);if(!ids[id]){ids[id]=mkEl(id==='sceneA'?'canvas':'div',id);if(id==='sceneA')ids[id].getContext=()=>cA}return ids[id]};
 function Img(){const o={complete:false,naturalWidth:0,naturalHeight:0,width:0,height:0,onload:null,onerror:null,_src:''};
  Object.defineProperty(o,'src',{get(){return o._src},set(v){o._src=String(v);const u=o._src.replace(/[?#].*$/,'');const f=path.resolve(dir,decodeURIComponent(u));const sz=/\.png$/i.test(f)?pngSize(f):null;
   if(sz){o.naturalWidth=o.width=sz[0];o.naturalHeight=o.height=sz[1];o.complete=true;st(()=>o.onload&&o.onload(),0)}
   else{o.complete=true;o.naturalWidth=0;st(()=>{if(o.onerror)o.onerror()},0)}}});
  o.addEventListener=function(k,f){if(k==='load')o.onload=f;if(k==='error')o.onerror=f};o.decode=()=>Promise.resolve();return o}
 const spoken=[];
 const synth={speak(u){spoken.push(String(u&&u.text||''));st(()=>{try{if(u.onend)u.onend({})}catch(e){}},8)},cancel(){},pause(){},resume(){},getVoices(){return []},speaking:false,pending:false,addEventListener(){}};
 function FR(){this.start=function(){};this.stop=function(){};this.abort=this.stop}
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,sessionStorage:localStorage,document:doc,navigator:{userAgent:'node',language:'ja',onLine:true},
  location:{search:'?ev=all&fr=quiet&mr=0',hash:'',href:'http://x/tour/index.html?ev=all&fr=quiet&mr=0',pathname:'/tour/index.html'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,Uint8ClampedArray,Float32Array,Uint8Array,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:Img,Audio:function(){return stub('audio')},
  speechSynthesis:synth,SpeechSynthesisUtterance:function(t){this.text=t},SpeechRecognition:FR,webkitSpeechRecognition:FR,
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:750,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>now},screen:{width:390,height:750}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T240)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T240?ctx.__T240.ev:(()=>undefined);
 /* 声の出口を記録係に(声は出たことにして、少し後に「言い終わった」を返す)。sayVoiced / sayNative がなければ say を包む */
 ctx.__rec240=function(text,done){spoken.push(String(text));if(done)st(done,300)};
 try{ev("if(typeof sayVoiced==='function'){sayVoiced=function(t,r,p,d){__rec240(t,d)};sayNative=function(t,r,p,d){__rec240(t,d)}}else{say=function(t,r,p,d){__rec240(t,d)}}")}catch(e){errs.push('hook: '+e.message)}
 /* タスク253: 暗くする板を実際に描いた回数(濃さ>.003)を数える。話者が変わっても背景の明るさが変わらないこと(0回)を test_nodim253.py が見る */
 try{ev("window.__dimN=0;var __dp253=dimPaint240;dimPaint240=function(g,W,H,b,a){if(a>.003)window.__dimN++;return __dp253.apply(this,arguments)}")}catch(e){errs.push('hook253: '+e.message)}
 return {ctx,ev,run,made,spoken,rec,errs,ids,
  buttons(){return made.filter(e=>e.tagName==='BUTTON'&&!e.gone)},
  press(fn){for(let i=made.length-1;i>=0;i--){const e=made[i];if(e.tagName==='BUTTON'&&!e.gone&&fn(e)&&(e.l.click||[]).length){e.click();return e}}return null}};
}
const ROOT=process.argv[2];
const PAGES=['nbo','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok'];
const file=pg=>path.join(ROOT,'tour',pg==='nbo'?'':pg,'index.html');
const out={boot:{},scenes:{},hotel:{},ending:null};
/* 場面の相手(キングとルル以外)の名前札。台本の番の名前札(エンジンと同じ T.ctx?T.ctx.who:d.who)と、番ごとの話し手の入れかえ(cx)から自分で数える */
const WHO="(function(){var S=G.scene,d=S.d||{},r=[];function self(w){w=String(w||'').trim().toLowerCase();return !w||w==='lulu'||w==='king'||w==='ルル'||w==='キング'}"+
 "(S.turns||[]).forEach(function(T){if(!T)return;var sp=T.ctx?T.ctx.sp:null,w=T.ctx?T.ctx.who:d.who;if(T.cx){if(T.cx.who)w=T.cx.who;if(T.cx.sp)sp=T.cx.sp}"+
 "if(T.npc&&String(T.npc).trim()&&!self(w)&&sp!=='lulu'&&r.indexOf(w)<0)r.push(w)});return r})()";
/* 1場面: 行を出して数コマ描き、暗さの最大を返す */
const PROBE="(function(tag,ph){G.phase=ph||'listen';setMsgInstant('Hello, this is a test line for the scene.',tag);spSay=false;luTalk=(tag==='Lulu')})";
const DRAW="(function(){var id=null;try{id=artIdFor(G.scene)}catch(e){}var r=0;if(id&&ART[id]){try{ARTframe(G.scene,null,.016)}catch(e){}}try{drawFront()}catch(e){}return TALK240.a})()";
function measure(B,c,tags){let mx=0;const per={};try{c('window.__dimN=0')}catch(e){}
 for(const [tag,ph] of tags){try{c(PROBE+'('+JSON.stringify(tag)+','+JSON.stringify(ph||'')+')')}catch(e){per[tag+'/'+(ph||'')]='ERR '+e.message;continue}
  let m=0;for(let i=0;i<12;i++){B.run(60);let a=0;try{a=+c(DRAW)||0}catch(e){}if(a>m)m=a}
  per[tag+'/'+(ph||'')]=Math.round(m*1000)/1000;if(m>mx)mx=m}
 let pn=0;try{pn=+c('window.__dimN')||0}catch(e){}
 return {max:Math.round(mx*1000)/1000,per,paints:pn}}
PAGES.forEach(pg=>{
 const B=boot(file(pg)),c=B.ev;B.run(600);out.boot[pg]=B.errs.filter(e=>!/toFixed/.test(e)).slice(0,3);
 const R=out.scenes[pg]={};
 let vids=[];try{vids=c('Object.keys(DLG)')}catch(e){out.boot[pg].push('DLG: '+e.message)}
 for(const vid of vids){
  let ok=true;
  try{c("(function(v){var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}if(!pl)pl={id:'x245',name:'x',snd:null,tip:['',''],v:[v]};G.evCont=null;startVid(pl,v,'ev')})("+JSON.stringify(vid)+")");B.run(50)}catch(e){ok=false;R[vid]={err:e.message};}
  if(!ok)continue;
  let who=[];try{who=c(WHO)}catch(e){}
  const npc=who[0]||'Staff';
  /* 3つの名前札と、キングのカンペの番。最後にもう一度ルル(相手の行を見たあとでも暗くならないか) */
  const M=measure(B,c,[['Lulu'],['King'],['King','cue'],[npc],['Lulu']]);
  R[vid]={others:who,max:M.max,per:M.per,paints:M.paints};
  try{c('G.sid++')}catch(e){}
 }
});
/* ナイロビのホテル */
{const PL=id=>({id,name:id,snd:'hotel',tip:['',''],v:[]});
 [['room',c=>c('roomRest')(PL('hroom')),['Lulu','King']],
  ['pool',c=>c('hearScene')(PL('hpool'),c('POOLSC')),['Lulu','King']],
  ['barq',c=>c('hearScene')(PL('hbarq'),c('BARQSC')),['Lulu','King']],
  ['bar',c=>c('hearScene')(PL('hbar'),c('BARSC')),['Lulu','King','Bartender']],
  ['song',c=>c('songListen')(PL('hsong')),['Lulu','King','Lounge singer']]].forEach(([nm,start,tags])=>{
  const B=boot(file('nbo')),c=B.ev;B.run(600);
  try{start(c);B.run(200)}catch(e){out.hotel[nm]={err:e.message};return}
  /* バー・歌は、相手が話す前(ルル・キングの行が先)でも暗くならないこと */
  const M=measure(B,c,tags.map(t=>[t]));out.hotel[nm]={max:M.max,per:M.per,paints:M.paints,errs:B.errs.filter(e=>!/toFixed/.test(e)).slice(0,3)};
 });
}
/* エンディング(アルバム) */
{const B=boot(path.join(ROOT,'tour','ending','index.html')),c=B.ev;B.run(600);
 const M=measure(B,c,[['Lulu'],['King']]);out.ending={max:M.max,per:M.per,paints:M.paints,errs:B.errs.filter(e=>!/toFixed/.test(e)).slice(0,3)}}
/* タスク253: 計測が効いていること(スイッチ TK240.dimOn を一時的に入れたナイロビの部屋では、ルルの番に暗くなり、板を描く回数が数えられる) */
{const PL=id=>({id,name:id,snd:'hotel',tip:['',''],v:[]});const B=boot(file('nbo')),c=B.ev;B.run(600);
 try{c('roomRest')(PL('hroom'));B.run(200);c('TK240.dimOn=1');const M=measure(B,c,[['Lulu'],['King']]);out.self253={max:M.max,paints:M.paints}}catch(e){out.self253={err:e.message}}}
console.log(JSON.stringify(out));
