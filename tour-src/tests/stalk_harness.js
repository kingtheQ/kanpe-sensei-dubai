/* 雑談タスク(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、知らない人との雑談(STALK)の流れを読む。
   DOM は作り物(画面の見え方は見ない)。lobby241_harness.js と同じ作り物を使う。
   使い方: node stalk_harness.js <tour/xxx/index.html> <都市コード> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),CLICKERR=[];   /* 地図を描くところは作り物の DOM で止まる(239 と同じ)。押した処理の中の例外はここに集める */
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling'||k==='isConnected')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
/* 見つからない一覧: 数は0のまま、番号で取り出したときだけ作り物を返す(ナイロビ以外のページの refreshMap が、地図の点を番号で取り出すため。2026-12-24) */
const NOLIST=new Proxy([],{get(t,k){return typeof k==='string'&&/^\d+$/.test(k)?stub('item'):t[k]}});
/* 作り物の要素: 子・文字・クラス・属性・押したときの処理だけ本物らしく持つ。ほかは stub */
function fake(tag,id){
 const o={tagName:String(tag||'div').toUpperCase(),id:id||'',children:[],parentNode:null,_t:'',_h:{},_a:{},style:{},dataset:{},className:'',hidden:false,
  appendChild(c){if(c&&c.__fake){if(c.parentNode)c.parentNode.removeChild(c);c.parentNode=P;o.children.push(c)}return c},
  insertBefore(c,ref){if(c&&c.__fake){if(c.parentNode)c.parentNode.removeChild(c);c.parentNode=P;const i=o.children.indexOf(ref);if(i<0)o.children.push(c);else o.children.splice(i,0,c)}return c},
  removeChild(c){const i=o.children.indexOf(c);if(i>=0){o.children.splice(i,1);c.parentNode=null}return c},
  remove(){if(o.parentNode)o.parentNode.removeChild(P)},
  addEventListener(k,f){(o._h[k]=o._h[k]||[]).push(f)},removeEventListener(){},
  click(){(o._h.click||[]).slice().forEach(f=>{try{f({preventDefault(){},stopPropagation(){},target:P})}catch(e){CLICKERR.push(String(e&&e.message||e))}})},
  setAttribute(k,v){o._a[k]=String(v)},getAttribute(k){return k in o._a?o._a[k]:null},removeAttribute(k){delete o._a[k]},hasAttribute(k){return k in o._a},
  focus(){},blur(){},scrollIntoView(){},getBoundingClientRect(){return {left:0,top:0,right:100,bottom:20,width:100,height:20}},
  querySelector(){return null},querySelectorAll(){return NOLIST},getContext(){return stub('ctx2d')},
  classList:{add(...a){const s=new Set(o.className.split(/\s+/).filter(Boolean));a.forEach(x=>s.add(x));o.className=[...s].join(' ')},remove(...a){o.className=o.className.split(/\s+/).filter(x=>x&&!a.includes(x)).join(' ')},
   toggle(x,f){const has=o.className.split(/\s+/).includes(x);const on=f===undefined?!has:!!f;if(on&&!has)o.className=(o.className+' '+x).trim();if(!on&&has)o.classList.remove(x);return on},contains(x){return o.className.split(/\s+/).includes(x)}}};
 const P=new Proxy(o,{get(t,k){if(k==='__fake')return true;if(k==='textContent'||k==='innerText')return t._t+t.children.map(c=>c.textContent).join('');
   if(k==='isConnected')return true;if(k==='firstChild')return t.children[0];if(k==='lastChild')return t.children[t.children.length-1];if(k in t)return t[k];return t[k]=stub(String(k))},
  set(t,k,v){if(k==='textContent'||k==='innerText'||k==='innerHTML'){t._t=String(v);t.children.forEach(c=>c.parentNode=null);t.children=[];return true}t[k]=v;return true}});
 return P}
function boot(file,slot){
 const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T241={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS={};
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const IDS={},doc=stub('document');
 doc.getElementById=id=>IDS[id]||(IDS[id]=fake('div',id));doc.createElement=t=>fake(t);doc.createTextNode=t=>{const e=fake('#text');e.textContent=t;return e};
 doc.querySelector=()=>null;doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.body=fake('body');doc.head=fake('head');doc.addEventListener=()=>{};doc.removeEventListener=()=>{};
 if(slot==='hubs'){doc.getElementById=id=>IDS[id]||(IDS[id]=stub('#'+id));doc.createElement=t=>stub('<'+t+'>');doc.querySelector=()=>stub('q');doc.body=stub('body');doc.head=stub('head')}   /* 一覧だけのときは 239 と同じ作り物(全部 stub)で十分 */
 /* タイマーは列に積み、test が順に動かす(待ち時間の短い順・同じなら積んだ順) */
 let tid=0,clock=0;const Q=new Map();
 const setT=(f,ms)=>{const id=++tid;Q.set(id,{f,at:clock+(+ms||0),id});return id},clrT=id=>{Q.delete(id)};
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:'?check=1',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:setT,clearTimeout:clrT,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844},__TODFORCE:slot};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);const errs=[];
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 /* いちばん早いタイマーを1つ動かす */
 function step(){if(!Q.size)return false;let b=null;for(const v of Q.values())if(!b||v.at<b.at||(v.at===b.at&&v.id<b.id))b=v;Q.delete(b.id);clock=Math.max(clock,b.at);try{ctx.__tf=b.f;vm.runInContext('__tf()',ctx,{timeout:+(process.env.TTO||8000)})}catch(e){errs.push('timer: '+String(e&&e.message||e).slice(0,200)+' @ '+String(b.f).slice(0,300))}return true}
 return {ctx,errs,LS,IDS,step,hooked,q:()=>Q.size}}

const file=process.argv[2],code=process.argv[3];
const r=boot(file,'m'),c=r.ctx,ev=s=>{try{return c.__T241.ev(s)}catch(e){return 'ERR '+e.message}};
const out={hooked:r.hooked,errs0:r.errs.slice(0,5)};if(!c.__T241){console.log(JSON.stringify(out));process.exit(1)}
function walk(e,f){if(!e||!e.children)return;e.children.forEach(x=>{f(x);walk(x,f)})}
function body(){return r.ctx.document.body}
function dlg(id){let d=null;walk(body(),x=>{if(!d&&x.id===id)d=x});return d}
function btnsIn(e){const o=[];walk(e,x=>{if(x.tagName==='BUTTON')o.push(x)});return o}
function panelBtns(){return btnsIn(r.IDS.panel)}
function state(){return {view:ev('G.view'),phase:ev('G.phase'),d:ev('G.scene&&G.scene.vid||null'),msg:r.IDS.msgText?r.IDS.msgText.textContent:''}}
/* 2026-12-24: 画面に出たきっかけの選択肢の文(▶は除く)を、場面ごとに残す */
const OPT={};
function noteOpts(){const s=state();if(s.view!=='scene'||!s.d||OPT[s.d])return;const dq=panelBtns().filter(b=>String(b.className).split(' ').includes('dq'));if(dq.length)OPT[s.d]=dq.map(b=>b.textContent.replace(/^▶/,''))}
function runUntil(fn,max){let n=0;while(n++<(max||6000)){noteOpts();if(fn())return true;
  const s=state();
  const dq=panelBtns().filter(b=>String(b.className).split(' ').includes('dq'));if(dq.length&&s.view==='scene'){dq[0].click();continue}
  const go=panelBtns().find(b=>String(b.className).split(' ').includes('go')&&b.textContent.indexOf('GO')>=0);if(go){go.click();continue}
  if(!r.step()){const nx=panelBtns().find(b=>b.textContent.indexOf('つぎへ')>=0);if(nx){nx.click();continue}
   if(r.IDS.tapHint&&r.IDS.tapHint.textContent==='▼'&&r.IDS.msg){r.IDS.msg.click();continue}return false}}return false}
/* 本編の中の作り(音声認識・こえ)は作り物。結果を読むだけ */
/* プレイヤーが言う番は、作り物の画面では文字の合わせこみが終わらないので「言えた」ことにする(マイク・発音の判定はここでは見ない) */
ev('var __sc0=showCue;showCue=function(){var T=G.scene&&G.scene.turns[G.ti];if(T&&T.opts&&G.phase!=="sample")return __sc0.apply(this,arguments);G.phase="listen";onPass()}');
/* 点検モード(?check=1)は場面のあとの寄り道(TRIP.afterScene)を飛ばすので、本編と同じく通す */
ev('window.__CHK=0');
ev('var __sv0=startVid;startVid=function(p,v,f){(window.__svs=window.__svs||[]).push(v);return __sv0.apply(this,arguments)}');
ev('window.__cont=0');
out.data=JSON.parse(ev('JSON.stringify({has:typeof STALK!=="undefined",ft:(function(){try{return STALK._D().ft}catch(e){return null}})()})')||'{}');
ev('window.__V=1;CAF242.visits=function(){return window.__V}');
const C=code;
function after(n){ev('window.__V='+n+';window.__cont=0;window.__r=STALK.done({vid:"'+C+'_cafe242"},function(){window.__cont=1})');return ev('window.__r')}
/* 1回目: 何も聞かない(今の本編のまま) */
out.v1={ret:after(1),dialog:!!dlg('wait242')};
/* 2回目: ルルが聞く。断る → そのまま続き(マップ) */
out.v2no={ret:after(2)};let d=dlg('wait242');out.v2no.dialog=!!d;out.v2no.note=d?(d.textContent.indexOf('相手の声はAIで作っています')>=0):false;out.v2no.btns=d?btnsIn(d).map(b=>b.getAttribute('data-stalk')):[];
if(d){btnsIn(d).find(b=>b.getAttribute('data-stalk')==='no').click();runUntil(()=>ev('window.__cont')===1,400)}
out.v2no.cont=ev('window.__cont');out.v2no.gone=!dlg('wait242');
/* 2〜4回目: 話す → 雑談の場面。きっかけの選択肢の数 */
out.chat={};
for(const n of [2,3,4]){after(n);d=dlg('wait242');if(!d){out.chat[n]={dialog:false};continue}
 btnsIn(d).find(b=>b.getAttribute('data-stalk')==='yes').click();
 runUntil(()=>state().view==='scene'&&state().d,400);
 const sid=state().d;let opts=0;
 runUntil(()=>{const dq=panelBtns().filter(b=>String(b.className).split(' ').includes('dq'));if(dq.length){opts=Math.max(opts,dq.length);return true}return false},3000);
 const fin=runUntil(()=>state().view==='map',6000);
 out.chat[n]={scene:sid,opts,ended:fin,seen:ev('save.seen["'+C+'_chat'+n+'"]|0')}}
out.cards=JSON.parse(ev('JSON.stringify(STALK.cards())')||'[]');
/* 5回目: 声で話せない(音声認識なし)ときは、決まった雑談(chat5) */
ev('SR=null');after(5);d=dlg('wait242');if(d){btnsIn(d).find(b=>b.getAttribute('data-stalk')==='yes').click();runUntil(()=>state().view==='scene'&&state().d,400)}
out.v5noSR=ev('(window.__svs||[]).slice(-1)[0]');runUntil(()=>state().view==='map',6000);
/* 5回目: 声で話せるとき → フリートーク(1日2回まで)。3回目は決まった雑談へ */
ev('SR=function(){};window.__ftcalls=[];var __fs=FT.startStranger;FT.startStranger=function(o,b){window.__ftcalls.push(o);__fs(o,b);window.__ftst=FT.state();b&&b()}');
out.ft=[];
for(let i=0;i<3;i++){after(5);d=dlg('wait242');if(!d){out.ft.push({dialog:false});continue}btnsIn(d).find(b=>b.getAttribute('data-stalk')==='yes').click();
 runUntil(()=>state().view==='scene'&&state().d,400);
 runUntil(()=>state().view==='map',6000);out.ft.push({scene:ev('(window.__svs||[]).slice(-1)[0]'),left:ev('STALK.ftLeft()')})}
/* 2026-12-24: フリートークを使い切ったあと(6回目からあと)、決まった雑談が来るたびに変わる。出たきっかけも残す */
out.rot=[];for(let i=0;i<9;i++){after(6+i);d=dlg('wait242');if(!d)break;btnsIn(d).find(b=>b.getAttribute('data-stalk')==='yes').click();runUntil(()=>state().view==='scene'&&state().d,400);
 out.rot.push({scene:ev('(window.__svs||[]).slice(-1)[0]'),fin:runUntil(()=>state().view==='map',6000)})}
out.rotSaved=JSON.parse(r.LS['kanpe-stalk-v1']||'{}').r||null;
const cxs=ev('(function(){var o=[];var sn=(window.__svs||[]).length;Object.keys(DLG).forEach(function(v){var L=DLG[v].lines;if(!DLG[v].stalk||!L||!L.some(function(n){return n.cx}))return;try{G.view="map";startVid({id:"stalk",snd:"cafe",tip:["Cafe"],v:[],cam:0},v,"stalk")}catch(e){}if(!G.scene||G.scene.vid!==v){o.push([v,"none"]);return}G.scene.turns.forEach(function(T){if(T.cx&&!(T.ctx&&T.ctx.who===T.cx.who&&T.ctx.sp===T.cx.sp))o.push([v,T.ctx&&T.ctx.who])})});G.view="map";window.__svs.length=sn;return JSON.stringify(o)})()');try{out.cx=JSON.parse(cxs)}catch(e){out.cx=String(cxs)}
out.ftcalls=JSON.parse(ev('JSON.stringify(window.__ftcalls)')||'[]');out.ftstate=JSON.parse(ev('JSON.stringify(window.__ftst||null)')||'null');
/* 地図の場所の再訪(キング 2026-12-22: 聞かずに直接): 1回目は今のまま。2回目から、まだ見ていない再訪の会話へそのまま入る。全部見たら、いつもの場面 */
const rv=JSON.parse(ev('JSON.stringify(STALK._D().c["'+C+'"].rv)')||'{}');const pid=Object.keys(rv)[0];
out.rv={pid,list:rv[pid],look:ev('"look" in STALK._D()'),visits:[]};
if(pid){ev('showMap()');const pv=JSON.parse(ev('JSON.stringify(PBY["'+pid+'"].v)'));out.rv.pv=pv;
 ev('save.seen={};G.view="map"');out.rv.first=ev('STALK.place(PBY["'+pid+'"])');
 ev('save.seen["'+pv[0]+'"]=1');
 for(let i=0;i<rv[pid].length;i++){ev('showMap()');const ret=ev('STALK.place(PBY["'+pid+'"])'),dialog=!!dlg('wait242');
  runUntil(()=>state().view==='scene'&&state().d,400);const scene=state().d,fin=runUntil(()=>state().view==='map',6000);
  out.rv.visits.push({ret,dialog,scene,fin,seen:ev('save.seen["'+rv[pid][i]+'"]|0')})}
 ev('showMap()');out.rv.after=ev('STALK.place(PBY["'+pid+'"])');
 ev('enterPlace("'+pid+'")');out.rv.afterDialog=!!dlg('wait242');runUntil(()=>state().view==='scene'&&state().d,400);out.rv.afterScene=ev('(window.__svs||[]).slice(-1)[0]');runUntil(()=>state().view==='map',6000)}
/* 2026-12-24: 地図のカフェの再訪で、ほかの再訪の会話を全部見たあとに1回だけ出る、隣の人との雑談(<都市>_rv_talk) */
{const T=C+'_rv_talk',tp=Object.keys(rv).find(k=>rv[k].indexOf(T)>=0);out.talk={place:tp||null,last:tp?rv[tp][rv[tp].length-1]===T:false};
 if(tp){ev('showMap()');const b=ev('STALK._D().c["'+C+'"].base');out.talk.base=b;
  ev('save.seen={};G.view="map"');out.talk.first=ev('STALK.place(PBY["'+tp+'"])');
  ev('save.seen["'+b+'"]=1');rv[tp].filter(v=>v!==T).forEach(v=>ev('save.seen["'+v+'"]=1'));
  out.talk.ret=ev('STALK.place(PBY["'+tp+'"])');runUntil(()=>state().view==='scene'&&state().d,400);out.talk.scene=state().d;
  out.talk.fin=runUntil(()=>state().view==='map',6000);out.talk.seen=ev('save.seen["'+T+'"]|0');ev('showMap()');out.talk.again=ev('STALK.place(PBY["'+tp+'"])');
  out.talk.cards=JSON.parse(ev('JSON.stringify(STALK.cards())')||'[]').map(x=>x.text)}}
out.opt=OPT;
/* きっかけ帳 */
ev('STALK.book()');d=dlg('stalkBook');out.book={open:!!d,text:d?d.textContent:'',btns:d?btnsIn(d).length:0};
out.pocket=!!ev('!!document.getElementById("stalkPocket")||!!document.getElementById("crysPocket")');
out.svs=JSON.parse(ev('JSON.stringify(window.__svs||[])'));out.errs=r.errs.slice(0,8);
console.log(JSON.stringify(out));
