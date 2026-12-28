/* 2026-12-28(恒常テストの道具・ブラウザ不要): 1か所は1回で終わる・光る所は入れる所だけ(キング実機「ギフトショップとAhkioを通ったのに、まだ光っていて次の国に飛べませんでした」)。
   生成ページを作り物の DOM で動かし、都市に着いた所から、地図で光っている所を押して1回ずつ終えていき、出発の最後まで行けるかを見る。
   画面の見え方・声・マイクは見ない(画面は test_onestop1228_ui.py)。作り物の DOM は hotel1225_harness.js と同じ形。
   使い方: node onestop1228_harness.js <リポジトリの根> walk <都市> / node ... unit <都市> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),CLICKERR=[];   /* 地図を描くところは作り物の DOM で止まる(239 と同じ)。押した処理の中の例外はここに集める */
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling'||k==='isConnected')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
/* 作り物の要素: 子・文字・クラス・属性・押したときの処理だけ本物らしく持つ。ほかは stub */
function fake(tag,id){
 const o={tagName:String(tag||'div').toUpperCase(),id:id||'',children:[],parentNode:null,_t:'',_h:{},_a:{},style:{},dataset:{},className:'',hidden:false,busy:false,
  appendChild(c){if(c&&c.__fake){if(c.parentNode)c.parentNode.removeChild(c);c.parentNode=P;o.children.push(c)}return c},
  insertBefore(c,ref){if(c&&c.__fake){if(c.parentNode)c.parentNode.removeChild(c);c.parentNode=P;const i=o.children.indexOf(ref);if(i<0)o.children.push(c);else o.children.splice(i,0,c)}return c},
  removeChild(c){const i=o.children.indexOf(c);if(i>=0){o.children.splice(i,1);c.parentNode=null}return c},
  remove(){if(o.parentNode)o.parentNode.removeChild(P)},
  addEventListener(k,f){(o._h[k]=o._h[k]||[]).push(f)},removeEventListener(){},
  click(){(o._h.click||[]).slice().forEach(f=>{try{f({preventDefault(){},stopPropagation(){},target:P})}catch(e){CLICKERR.push(String(e&&e.message||e))}})},
  setAttribute(k,v){o._a[k]=String(v)},getAttribute(k){return k in o._a?o._a[k]:null},removeAttribute(k){delete o._a[k]},hasAttribute(k){return k in o._a},
  focus(){},blur(){},scrollIntoView(){},getBoundingClientRect(){return {left:0,top:0,right:100,bottom:20,width:100,height:20}},
  querySelector(){return null},querySelectorAll(){return new Proxy([],{get:(t,k)=>typeof k==='string'&&/^\d+$/.test(k)?stub('qi'):Reflect.get(t,k)})},getContext(){return stub('ctx2d')},
  classList:{add(...a){const s=new Set(o.className.split(/\s+/).filter(Boolean));a.forEach(x=>s.add(x));o.className=[...s].join(' ')},remove(...a){o.className=o.className.split(/\s+/).filter(x=>x&&!a.includes(x)).join(' ')},
   toggle(x,f){const has=o.className.split(/\s+/).includes(x);const on=f===undefined?!has:!!f;if(on&&!has)o.className=(o.className+' '+x).trim();if(!on&&has)o.classList.remove(x);return on},contains(x){return o.className.split(/\s+/).includes(x)}}};
 const P=new Proxy(o,{get(t,k){if(k==='__fake')return true;if(k==='textContent'||k==='innerText')return t._t+t.children.map(c=>c.textContent).join('');
   if(k==='isConnected')return true;if(k==='firstChild')return t.children[0];if(k==='lastChild')return t.children[t.children.length-1];if(k in t)return t[k];return t[k]=stub(String(k))},
  set(t,k,v){if(k==='textContent'||k==='innerText'||k==='innerHTML'){t._t=String(v);t.children.forEach(c=>c.parentNode=null);t.children=[];return true}t[k]=v;return true}});
 return P}
const HTML={},SCR={};
const sized=e=>{e.clientWidth=390;e.clientHeight=700;return e};
function boot(file,slot,ls,o){
 o=o||{};
 const html=HTML[file]=HTML[file]||fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T241={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS=Object.assign({},ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const IDS={},doc=stub('document');
 doc.getElementById=id=>IDS[id]||(IDS[id]=sized(fake('div',id)));doc.createElement=t=>fake(t);doc.createElementNS=(n,t)=>{const e=fake(t);e.getComputedTextLength=()=>60;e.getBBox=()=>({x:0,y:0,width:60,height:20});e.getTotalLength=()=>100;e.getPointAtLength=()=>({x:0,y:0});return e};doc.createTextNode=t=>{const e=fake('#text');e.textContent=t;return e};
 doc.querySelector=()=>null;doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;doc.body=fake('body');doc.head=fake('head');doc.addEventListener=()=>{};doc.removeEventListener=()=>{};
 /* タイマーは列に積み、test が順に動かす(待ち時間の短い順・同じなら積んだ順) */
 let tid=0,clock=0;const Q=new Map();
 const setT=(f,ms)=>{const id=++tid;Q.set(id,{f,at:clock+(+ms||0),id});return id},clrT=id=>{Q.delete(id)};
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:(o.chk?'?check=1':'?pho=1')+(o.ev?'':'&ev=off'),hash:'',href:'http://x/',pathname:'/'},
  setTimeout:setT,clearTimeout:clrT,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 if(o.shift){const RD=Date,sh=o.shift;ctx.Date=class extends RD{constructor(...a){a.length?super(...a):super(RD.now()+sh)}static now(){return RD.now()+sh}}}   /* 時計をずらす(時間帯の決まり) */
 if(slot)ctx.__TODFORCE=slot;if(o.clk)ctx.__CLK210=o.clk;
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);const errs=[];
 const CS=SCR[file]=SCR[file]||scripts.map((s,i)=>new vm.Script(s,{filename:'s'+i}));
 CS.forEach((s,i)=>{try{s.runInContext(ctx,{timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 /* いちばん早いタイマーを1つ動かす */
 function step(){if(!Q.size)return false;let b=null;for(const v of Q.values())if(!b||v.at<b.at||(v.at===b.at&&v.id<b.id))b=v;Q.delete(b.id);clock=Math.max(clock,b.at);try{b.f()}catch(e){errs.push('timer: '+String(e&&e.message||e))}return true}
 return {ctx,errs,LS,IDS,step,hooked,q:()=>Q.size}}


const ROOT=process.argv[2],WHAT=process.argv[3],CODE=process.argv[4],J=JSON.stringify,H=36e5;
const PAGE={NBO:'',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
const FILE=c=>ROOT+'/tour/'+(PAGE[c]?PAGE[c]+'/':'')+'index.html';
/* oneworld券で「滞在」になる都市だけ(1回目のドーハは乗り継ぎ) */
const OWC={NBO:1,DOH:1,RVN:1,HNL:1};
let SH=0;const NOW=()=>Date.now()+SH;
function mk(T0,CODE){
 const all=g=>T0.GROUPS[g].map(r=>r[0]),A=T0.ARRGRP[CODE],REQ=T0.REQ210[CODE],DEP=T0.DEP210[CODE];
 const ymd=t=>{const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[CODE],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(t||NOW())).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day};
 const rec=(tk,seen,hrs,x)=>{const nl=T0.LEGS[tk].map(l=>l[1]).lastIndexOf(CODE)+1,row=T0.ROWS[tk].filter(r=>r[5].indexOf(A)>=0)[0];if(!nl||!row)return null;const td=row[0],now=NOW();
  const s=Object.assign({v:1,trip:1,rev:187,tk,day:td+1,td,ph:'day',bun:1,r210:1,mp1221:1,d1221:1,legs:T0.LEGS[tk].map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:i<nl?1:0,l:i<nl?1:0})),days:[],cur:{led:[],pick:[]},c:Object.assign({code:CODE,t0:now-hrs*H,n:hrs>=24?1:0,ld:ymd(),lp:now},x||{}),dd:ymd()},tk==='ow'?{ow2:1}:{});
  return {'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':J({seen:Object.fromEntries(['ticket_'+tk].concat(CODE==='HND'?[]:all('hnd_dep'),seen).map(v=>[v,1])),ticket:tk}),'kanpe-trip-v1':J(s)}};
 return {all,A,REQ,DEP,rec}}
function open(CODE,ls,o){
 const r=boot(FILE(CODE),null,ls,Object.assign({shift:SH},o||{})),c=r.ctx,ev=s=>{try{return c.__T241.ev(s)}catch(e){return 'ERR '+e.message}},O=c.OM198,w={r,c,ev,O,T:c.TRIP,LS:r.LS};
 w.kids=(e,f)=>{(e&&e.children||[]).forEach(x=>{f(x);w.kids(x,f)})};
 w.map=()=>{try{O.render(true)}catch(e){w.mapErr=String(e)}};
 w.btns=()=>{const o=[];w.kids(r.IDS.panel,b=>{if(b.tagName==='BUTTON'&&/\bdq\b/.test(b.className))o.push(b)});return o};
 w.ovs=()=>c.document.body.children.filter(e=>/^trip-ov|^sr-ov/.test(e.className));
 w.flush=n=>{for(let i=0;i<60;i++){for(let q=0;q<(n||200)&&r.q();q++)r.step();const ov=w.ovs();if(!ov.length)return;const t=ov[ov.length-1];if(/trip-ask/.test(t.className)){t.children[1].children[0].click();continue}
   const row=(t.children.filter(k=>k.className==='trip-list')[0]||{children:[]}).children[0];if(row&&/calm-opt/.test(row.className))row.click();t.click()}w.loop=1};
 w.look=()=>{w.map();const S=O.states();return O.st.spots.map((s,i)=>({id:s.id,m:s.m,done:!!S.a[i].done,lock:!!S.a[i].lock,wait:!!S.a[i].wait,glow:S.glow.indexOf(i)>=0,k:O.kind3(s.id),g:s.m==='apt'?'':c.TRIP.PLACEGRP[s.id]||''}))};
 w.st=()=>({view:ev('G.view'),phase:ev('G.phase'),vid:ev('G.scene&&G.scene.vid'),pl:ev('G.scene&&G.scene.pl&&G.scene.pl.id'),ev:!!ev('!!(G.scene&&G.scene.d&&G.scene.d.ev)'),hub:!!ev('!!(G.scene&&G.scene.hub)')});
 w.tap=id=>{ev('G.view="map"');O.st.pos=id;ev('G.at="'+id+'"');O.st.lastAt=id;O.tap(id);return w.st()};
 w.exit=()=>{r.IDS.exitBtn.click();return w.st()};
 w.seen=()=>JSON.parse(ev('JSON.stringify(save.seen)'));
 w.href=()=>c.location.href;
 w.school=()=>{const e=c.document.body.children.filter(e=>e.id==='sch208')[0];return !!(e&&!e.hidden)};
 w.pickSchool=n=>{const e=c.document.body.children.filter(e=>e.id==='sch208')[0],B=[];w.kids(e,b=>{if(b.tagName==='BUTTON')B.push(b)});(B[Math.min(n,1)]||B[0]).click()};
 return w}

const T0=open(CODE,{'kd_prefs_v1':'{"silent":1}'}).T,TKS=OWC[CODE]?['star','ow']:['star'],out={code:CODE};
/* 光っている所を1つ押して入り、始まった場面を1回で終える。how: fin=最後まで / exit=最後の言葉のあと ◀ / pr=▶の何番目を選ぶか */
function visit(w,id,how,pr){
 let s=w.tap(id),t=0;while(s.view==='map'&&!w.school()&&t++<3){w.flush();s=w.st();if(s.view==='map'&&!w.school())s=w.tap(id)}
 if(w.school()){w.pickSchool(pr);s=w.st()}
 if(s.view==='cliff'||s.view==='skate'||(s.view!=='scene'&&s.view!=='map')){w.ev('showMap()');w.flush();return {in:1,rows:0,vid:'mini'}}
 if(s.view==='map')return {in:0,rows:0};
 let rows=0;
 if(s.hub){const B=w.btns().filter(b=>!/map244/.test(b.className)&&!b.getAttribute('data-lock')),b=B[Math.min(pr,B.length-1)];rows=B.length;if(!b)return {in:0,rows};b.click();s=w.st()}
 if(s.view!=='scene'||s.hub)return {in:0,rows};
 if(!s.vid){w.ev('lob241.end()');w.ev('showMap()');w.flush();return {in:1,rows,vid:'mini'}}   /* ナイロビのホテルの、聞くだけの場面(song.js)。終わると lob241.end */
 const vid=s.vid,c0=w.seen()[vid]||0;
 if(how==='exit'){w.ev('G.ti=G.scene.turns.length;G.phase="clear"');w.exit()}else{w.ev('stopSay()');w.ev('finishScene()')}
 w.flush();for(let q=0;q<4&&w.school();q++){w.pickSchool(1);w.flush()}   /* 先生を替える? → No */
 const r={in:1,rows,vid,add:(w.seen()[vid]||0)-c0,hub:w.st().hub};if(w.st().view!=='map')w.ev('showMap()');w.flush();return r}
/* 都市に着いてから、光る所をぜんぶ1回ずつ。寄り道(opt=1)は出発の前に全部 */
function walk(tk,h,pr,how,opt,chk){
 SH=h*H;const M=mk(T0,CODE);let ls=M.rec(tk,[],30);const o={tag:[tk,h,pr,how,opt?'opt':'req',chk?'chk':''].join('/'),bad:[],rows:0,order:[]};if(!ls){o.none=1;return o}
 if(chk)ls={'chk1:kd_prefs_v1':'{"silent":1}'};
 const w=open(CODE,ls,chk?{chk:1}:{}),vis={},grp=M.REQ.concat([M.DEP]);w.flush();if(w.r.errs.length)o.bad.push('errs '+w.r.errs[0]);
 if(chk&&w.ev('MODES.arr'))w.ev('setMode("arr")');
 const PIP=()=>w.r.IDS.pips&&w.r.IDS.pips.textContent;
 for(let g=0;g<70;g++){
  const L=w.look(),gl=L.filter(s=>s.glow);
  gl.filter(s=>s.done).forEach(s=>o.bad.push('済んだのに光る '+s.id));gl.filter(s=>s.lock||s.wait).forEach(s=>o.bad.push('入れないのに光る '+s.id));
  if(L.filter(s=>s.g===M.DEP).every(s=>s.done))break;
  const c=opt?(gl.filter(s=>s.g!==M.DEP)[0]||gl[0]):gl.filter(s=>grp.indexOf(s.g)>=0)[0];
  if(!c){o.bad.push('詰まり: 光る所がない '+L.filter(s=>grp.indexOf(s.g)>=0&&!s.done).map(s=>s.id));break}
  if(vis[c.id]){o.bad.push('2回目が要る '+c.id);break}vis[c.id]=1;o.order.push(c.id);
  const last=c.g===M.DEP&&L.filter(s=>s.g===M.DEP&&!s.done).length===1,r=visit(w,c.id,how,pr);o.rows=Math.max(o.rows,r.rows);
  if(!r.in){o.bad.push('光るのに入れない '+c.id);break}
  if(r.vid!=='mini'&&r.add!==1)o.bad.push('記録が1回でない '+c.id+' '+r.vid+' +'+r.add);
  if(!w.look().filter(s=>s.id===c.id)[0].done)o.bad.push('終えたのに済みにならない '+c.id+' '+r.vid);
  if(last){o.jump=w.href();o.lastHub=r.hub;w.ev('G.view="map";G.at="'+c.id+'";setMode(PBY["'+c.id+'"]&&MODES.dep?"dep":MODE)');w.ev('refreshMap()');o.pips=PIP();o.pt=[...new Set(L.filter(s=>M.REQ.indexOf(s.g)>=0).map(s=>s.m))].map(m=>{w.ev('setMode("'+m+'");refreshMap()');return m+' '+PIP()});o.go=w.T.goNow1228();o.globe=w.ev('ONE1228.globe()')}}
 o.n=o.order.length;SH=0;return o}
if(WHAT==='walk'){
 out.walks=[];
 for(const tk of TKS)for(const h of [0,6,12,18])for(const how of ['fin','exit']){let mx=1;for(let pr=0;pr<mx&&pr<8;pr++){const a=walk(tk,h,pr,how,0);out.walks.push(a);mx=Math.max(mx,a.rows);if(h%12===0){const b=walk(tk,h,pr,how,1);out.walks.push(b);mx=Math.max(mx,b.rows)}   /* 寄り道も全部の回は、昼夜の反対の2つの時刻で */
  }}
 for(const how of ['fin','exit'])for(const pr of [0,1])out.walks.push(walk('star',0,pr,how,0,1));
}else{
 const M=mk(T0,CODE),town=[].concat(...M.REQ.slice(1).map(M.all)),arr=M.all(M.A),dep=M.all(M.DEP),ALT=T0.ALT1228,U=out.unit={};
 out.alt=ALT;out.tk=[];
 for(const tk of TKS){const X=out[tk]={};
  /* 1. ◀: 会話の途中は記録しない／最後の言葉のあとは1回だけ記録／終わったあとにもう1回押しても増えない */
  {const id=M.A&&open(CODE,M.rec(tk,[],30)).look().filter(s=>s.glow)[0].id;
   const run=f=>{const w=open(CODE,M.rec(tk,[],30));w.look();w.tap(id);const v=w.st().vid;f(w);w.flush();const s=w.seen()[v]||0;w.exit();w.flush();return {vid:v,seen:s,again:w.seen()[v]||0,view:w.st().view,done:w.look().filter(x=>x.id===id)[0].done}};
   X.exit={id,start:run(w=>{w.exit()}),mid:run(w=>{w.ev('G.ti=G.scene.turns.length-1;G.phase="cue"');w.exit()}),ack:run(w=>{w.ev('G.ti=G.scene.turns.length-1;G.phase="pass"');w.exit()}),clear:run(w=>{w.ev('G.ti=G.scene.turns.length;G.phase="clear"');w.exit()}),twice:run(w=>{w.ev('G.ti=G.scene.turns.length;G.phase="clear"');w.exit();w.exit()}),
    /* 場面のあとの出来事の途中で ◀(出来事は作り物: evGate の入口で始める) */
    ev:run(w=>{w.ev('G.ti=G.scene.turns.length;G.phase="clear"');w.ev('EVQ="";EVSLOTS.length=0;(function(){var k=Object.keys(DLG).filter(function(v){return DLG[v].ev})[0];EVSLOTS.push({id:"t1228",vid:k,at:"after",key:"'+id+'",sign:0})})()');w.ev('finishScene()');X.evIn=w.st();w.exit()}),
    evEnter:(()=>{const w=open(CODE,M.rec(tk,[],30));w.look();w.ev('EVQ="";EVSLOTS.length=0;(function(){var k=Object.keys(DLG).filter(function(v){return DLG[v].ev})[0];EVSLOTS.push({id:"t1228",vid:k,at:"enter",key:"'+id+'",sign:0})})()');w.tap(id);const a=w.st();w.exit();w.flush();return {ev:a.ev,view:w.st().view,done:w.look().filter(x=>x.id===id)[0].done}})(),
    keep:(()=>{const w=open(CODE,M.rec(tk,[],30));w.look();w.tap(id);const v=w.st().vid;w.ev('ONE1228.keep()');const a=JSON.parse(w.LS['kanpe-tour-save-v1']).seen[v]||0;w.ev('G.ti=G.scene.turns.length;G.phase="clear"');w.ev('ONE1228.keep()');const b=JSON.parse(w.LS['kanpe-tour-save-v1']).seen[v]||0,m=w.seen()[v]||0;w.ev('finishScene()');w.flush();return {mid:a,end:b,mem:m,fin:w.seen()[v]}})()}}
  /* 2. 24時間たつ前: 断られる前から、出発は光らず時計が出る。押せばスタッフが時刻を言う。24時間たてば光る */
  {const at=hrs=>{const w=open(CODE,M.rec(tk,arr.concat(town),hrs)),L=w.look(),D=L.filter(s=>s.g===M.DEP),i=D.filter(s=>s.wait||s.glow)[0]||D[0],sub=(w.O.st.spots.filter(s=>s.id===i.id)[0]||{}).sub;const o={id:i.id,wait:i.wait,glow:D.filter(s=>s.glow).length,k:i.k,sub:sub||''};if(hrs<24){w.tap(i.id);o.ref=w.ovs().map(e=>e.className).join('|');o.view=w.st().view}return o};X.wait=at(2);X.open=at(25)}
  /* 3. 前からの記録: 出発の場所を、同じ丸の中の別の場面だけで終えていた・ホテルの中だけ遊んでいた・全部終えて飛んでいない */
  {const sw=L=>L.map(v=>(ALT[v]&&ALT[v][0])||v),at=(sn,x)=>{const w=open(CODE,M.rec(tk,sn,50,x)),L=w.look();w.flush();return {glow:L.filter(s=>s.glow).map(s=>s.id),left:L.filter(s=>M.REQ.concat([M.DEP]).indexOf(s.g)>=0&&!s.done).map(s=>s.id),dep:L.filter(s=>s.g===M.DEP&&!s.lock).length,go:w.T.goNow1228(),globe:w.ev('ONE1228.globe()'),can:w.T.canDepart(),errs:w.r.errs.slice(0,2),doneglow:L.filter(s=>s.glow&&s.done).map(s=>s.id)}};
   X.old={alts:at(arr.concat(sw(town),sw(dep))),half:at(arr.concat(sw(town))),full:at(arr.concat(town,dep)),fullF:at(arr.concat(town,dep),{n:2,f:1}),none:at([])}}
  /* 出発の日に開き直す・「次の国へ」を選ぶ: まだの場所の最初へ入る(済んだチェックインに入り直さない)。全部済みなら地図のまま */
  X.depart=[0,1,dep.length-1,dep.length].map(n=>{const w=open(CODE,M.rec(tk,arr.concat(town,dep.slice(0,n)),50,{n:2,f:1}));w.ev('G.view="map";refreshMap()');w.O.render(true);const L=w.ev('MODES.dep.p.map(function(p){return p.id}).join()').split(',');const nx=L[n]||'';if(nx){w.O.st.pos=nx;w.ev('G.at="'+nx+'"');w.O.st.lastAt=nx}w.T.hooks.depart();const s=w.st();return {n,want:nx,got:s.view==='map'?'':s.pl||'?'+s.view,view:s.view,vid:s.vid}});
  if(CODE==='RVN'){const w=open(CODE,M.rec(tk,arr.concat(town,['rvn_checkin1','rvn_sec1']),50));const R=[];for(const id of ['rshop','rahk']){const L=w.look();R.push([id,L.filter(s=>s.glow).map(s=>s.id)]);visit(w,id,'exit',0)}R.push(['',w.look().filter(s=>s.glow).map(s=>s.id)]);X.king=R}
  {/* 再訪: 済んだ店や案内は、もう一度入れて、場面が始まる(光らないだけ) */
   const w=open(CODE,M.rec(tk,arr.concat(town),2)),L=w.look(),c=L.filter(s=>s.done&&s.k==='open').map(s=>s.id);X.again=c.map(id=>{const s=w.tap(id);let q=s;if(q.view==='map'){w.flush();q=w.st()}w.ev('showMap()');w.flush();return [id,q.view]})}
 }}
console.log(J(out));
