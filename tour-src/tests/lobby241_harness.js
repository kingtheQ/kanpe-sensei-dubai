/* タスク241(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、ナイロビのホテルのロビー(hsong)の流れを読む。
   ロビーに入る → プール・バー・部屋を1つずつ選ぶ → 場面を最後まで進める(タイマーを順に動かす) → どこへ戻ったか(ロビー/マップ)を記録する。
   DOM は作り物(画面の見え方は見ない)。ボタンの押した処理と文字だけを持つ、小さな作り物の要素を使う。
   24時間ルールのチケット(TRIP.ticket241)の中身(着いた時刻・出発できる時刻・いまの時刻)も読む。
   使い方: node lobby241_harness.js <tour/index.html> <時間帯 m|d|e|n> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),CLICKERR=[];   /* 地図を描くところは作り物の DOM で止まる(239 と同じ)。押した処理の中の例外はここに集める */
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling'||k==='isConnected')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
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
  querySelector(){return null},querySelectorAll(){return []},getContext(){return stub('ctx2d')},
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
 function step(){if(!Q.size)return false;let b=null;for(const v of Q.values())if(!b||v.at<b.at||(v.at===b.at&&v.id<b.id))b=v;Q.delete(b.id);clock=Math.max(clock,b.at);try{b.f()}catch(e){errs.push('timer: '+String(e&&e.message||e))}return true}
 return {ctx,errs,LS,IDS,step,hooked,q:()=>Q.size}}

const file=process.argv[2],slot=process.argv[3]||'m';
const r=boot(file,slot),c=r.ctx,ev=s=>{try{return c.__T241.ev(s)}catch(e){return 'ERR '+e.message}};
/* hubs: そのページの「中に選択肢がある場所(hub)」と、選んだあとマップへ出る作り(hubMap)の一覧だけを出す(全都市の点検用) */
if(slot==='hubs'){if(!c.__T241){console.log(JSON.stringify({errs:r.errs.slice(0,3),hooked:r.hooked}));process.exit(1)}console.log(JSON.stringify({errs:r.errs.slice(0,3),hooked:r.hooked,hubs:JSON.parse(ev('JSON.stringify(Object.keys(PBY).filter(function(k){return PBY[k].hub}).map(function(k){var p=PBY[k];return {id:k,onMap:Object.keys(MODES).some(function(m){return MODES[m].p.some(function(q){return q.id===k})}),hubMap:!!p.hubMap,menu:(p.menu||[]).map(function(m){return m[1]})}}))')||'[]')}));process.exit(0)}
const panel=()=>r.IDS.panel;
function walk(e,f){if(!e||!e.children)return;e.children.forEach(x=>{f(x);walk(x,f)})}
function buttons(){const out=[];walk(panel(),x=>{if(x.tagName==='BUTTON')out.push(x)});return out}
function labels(){return buttons().filter(b=>String(b.className).split(' ').includes('dq')).map(b=>({t:b.textContent.replace('▶','').replace('✓','').trim(),ok:b.textContent.indexOf('✓')>=0,sel:String(b.className).split(' ').includes('sel')}))}
function press(label){const b=buttons().find(x=>x.textContent.replace('▶','').replace('✓','').trim()===label);if(!b)return false;b.click();return true}
function state(){return {view:ev('G.view'),phase:ev('G.phase'),pl:ev('G.scene&&G.scene.pl&&G.scene.pl.id'),d:ev('G.scene&&G.scene.d&&G.scene.d.id||null'),msg:r.IDS.msgText?r.IDS.msgText.textContent:''}}
/* 場面を最後まで: GO があれば押し、タイマーを動かす。ロビーかマップに出たら止まる */
function runScene(max){let n=0,seen=[];while(n++<(max||4000)){const s=state();if(n>1&&(s.view==='map'||s.phase==='hub'))return {steps:n,lines:seen,end:s};
  if(s.msg&&seen[seen.length-1]!==s.msg)seen.push(s.msg);
  const go=buttons().find(b=>String(b.className).split(' ').includes('go')&&b.textContent.indexOf('GO')>=0);if(go){go.click();continue}
  if(!r.step()){const nx=buttons().find(b=>b.textContent.indexOf('つぎへ')>=0);if(nx){nx.click();continue}
   /* タスク240: 自動で進む行(歌の20秒後など)は「つぎへ」でなく ▼。メッセージ欄のタップで先へ */
   if(r.IDS.tapHint&&r.IDS.tapHint.textContent==='▼'&&r.IDS.msg){r.IDS.msg.click();continue}return {steps:n,lines:seen,end:state(),stuck:1}}}
 return {steps:n,lines:seen,end:state(),stuck:2}}
const out={hooked:r.hooked,errs0:r.errs.slice(0,5),slot};
out.data={hroomInModes:ev('Object.keys(MODES).some(function(m){return MODES[m].p.some(function(p){return p.id==="hroom"})})'),hroomPBY:ev('!!PBY.hroom&&PBY.hroom.rest'),
 narr:ev('PLACES_NARR.map(function(p){return p.id}).join(",")'),menu:ev('JSON.stringify(PBY.hsong.menu)'),back:ev('PBY.hsong.hubBack||""'),
 spots:ev('(function(){try{return JSON.stringify(OM198&&OM198.st&&OM198.st.spots?OM198.st.spots.map(function(s){return s.id}):null)}catch(e){return "E"}})()')};
/* 夢の場面(229)は作り物の DOM では最後まで動かせないので、「夢が終わって呼び戻す」だけの代わりに差し替える(部屋→夢→呼び戻しの順は同じ) */
ev('window.__dreamRoom=function(cb){window.__dr241=(window.__dr241|0)+1;cb()}');
ev('enterPlace("hsong")');
out.enter={st:state(),labels:labels()};
const seq=[];
for(const lb of ['The swimming pool','The Balcony Bar','Our room']){
 const okp=press(lb),s1=state(),run=runScene();
 seq.push({pick:lb,pressed:okp,scene:s1.d,scenePl:s1.pl,run:{steps:run.steps,stuck:run.stuck||0,end:run.end,nlines:run.lines.length},after:{st:state(),labels:labels()},lob:ev('JSON.stringify(window.__lob241.state())')})}
out.seq=seq;
/* もう一度プールに入って、途中で出口(✕/マップにもどる)を押す → マップへ、ロビーへ戻る印は消える */
press('The swimming pool');const mid=state();r.IDS.exitBtn.click();
out.exitMid={scene:mid.d,after:state(),lob:ev('JSON.stringify(window.__lob241.state())')};
/* ロビーに入り直して「マップに もどる」 */
/* 夢の場面(229)は作り物の DOM では最後まで動かせないので、「夢が終わって呼び戻す」だけの代わりに差し替える(部屋→夢→呼び戻しの順は同じ) */
ev('window.__dreamRoom=function(cb){window.__dr241=(window.__dr241|0)+1;cb()}');
ev('enterPlace("hsong")');out.reenter={labels:labels(),msg:state().msg};
const okm=press('マップに もどる');out.mapBtn={pressed:okm,after:state()};
/* ロビーを通らずに直接開いた場面(チェック画面など)は今までどおりマップへ */
ev('enterPlace("hroom")');const dr=state(),drun=runScene();out.direct={scene:dr.d,end:drun.end,stuck:drun.stuck||0};
/* 24時間ルールのチケット */
const now=Date.now(),until=now+5*3600e3+17*60e3;
const tk=ev('TRIP.ticket241?1:0')?ev('TRIP.ticket241({code:"NBO",until:'+until+'})'):null;
if(tk&&tk.__fake){const cls={};walk(tk,x=>{String(x.className).split(' ').forEach(k=>{if(k&&!(k in cls))cls[k]=x.textContent})});
 out.ticket={arrived:tk.getAttribute('data-arrived'),until:tk.getAttribute('data-until'),cls,text:tk.textContent,
  expArr:new Intl.DateTimeFormat('en-US',{timeZone:'Africa/Nairobi',hour:'numeric',minute:'2-digit',hour12:true}).format(new Date(until-864e5)).replace(/[  ]/g,' '),
  expDep:new Intl.DateTimeFormat('en-US',{timeZone:'Africa/Nairobi',hour:'numeric',minute:'2-digit',hour12:true}).format(new Date(until)).replace(/[  ]/g,' '),
  expNow:new Intl.DateTimeFormat('en-US',{timeZone:'Africa/Nairobi',hour:'numeric',minute:'2-digit',hour12:true}).format(new Date(now)).replace(/[  ]/g,' ')};
 out.ticketNull=ev('TRIP.ticket241({code:"NBO",kind:"arr"})===null')}
out.clickErr=CLICKERR.slice(0,4);out.dream=ev('window.__dr241|0');out.errs=r.errs.slice(0,8);
console.log(JSON.stringify(out));
