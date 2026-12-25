/* 2026-12-25(恒常テストの道具・ブラウザ不要): ホテルの中を選ぶ画面(hotel1225.js)と、記録の引き継ぎ。
   生成ページを作り物の DOM で動かし、いろいろな途中の記録で開いて、ホテルの画面の行・地図の光り方・立つ場所・進み具合・旅の記録を読む。
   画面の見え方・声・マイクは見ない(画面は test_hotel1225_ui.py)。作り物の DOM は lobby241_harness.js と同じ形。
   使い方: node hotel1225_harness.js <リポジトリの根> <都市コード> → 標準出力に JSON */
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
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:o.chk?'?check=1':'?pho=1',hash:'',href:'http://x/',pathname:'/'},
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


const ROOT=process.argv[2],CODE=process.argv[3],J=JSON.stringify,H=36e5;
const PAGE={DOH:'doha',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london'},FILE=ROOT+'/tour/'+PAGE[CODE]+'/index.html';
const NB=boot(FILE,null,{'kd_prefs_v1':'{"silent":1}'}),T0=NB.ctx.TRIP,all=g=>T0.GROUPS[g].map(r=>r[0]);
if(!NB.ctx.__T241){console.log(J({errs:NB.errs,hooked:NB.hooked}));process.exit(1)}
const nev=s=>NB.ctx.__T241.ev(s),MENU=JSON.parse(nev('JSON.stringify(HOTEL1225.data)')),HID=Object.keys(MENU.h)[0],ROWS=MENU.h[HID],IN=ROWS.filter(r=>r[1]!==HID)[0][1];
let SH=0;const NOW=()=>Date.now()+SH;
function ymd(code,t){const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date(t||NOW())).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day}
const A=T0.ARRGRP[CODE],REQ=T0.REQ210[CODE],DEP=T0.DEP210[CODE];
function rec(tk,seen,c,extra){const nl=T0.LEGS[tk].map(l=>l[1]).lastIndexOf(CODE)+1,row=T0.ROWS[tk].filter(r=>r[5].indexOf(A)>=0)[0];if(!nl||!row)return null;const td=row[0],now=NOW();
 const s=Object.assign({v:1,trip:1,rev:187,tk,day:td+1,td,ph:'day',bun:1,r210:1,mp1221:1,d1221:1,legs:T0.LEGS[tk].map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:i<nl?1:0,l:i<nl?1:0})),days:[],cur:{led:[],pick:[]},c:Object.assign({code:CODE,t0:now-H,n:0,ld:ymd(CODE),lp:now},c||{}),dd:ymd(CODE)},tk==='ow'?{ow2:1}:{});
 return Object.assign({'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':J({seen:Object.fromEntries(['ticket_'+tk].concat(all('hnd_dep'),seen).map(v=>[v,1])),ticket:tk}),'kanpe-trip-v1':J(s)},extra||{})}
function open(ls,o){const r=boot(FILE,(o||{}).slot,ls,o),c=r.ctx,ev=s=>{try{return c.__T241.ev(s)}catch(e){return 'ERR '+e.message}};
 const O=c.OM198;const w={r,c,ev,O,T:c.TRIP};
 w.map=()=>{try{ev('G.view="map";refreshMap()')}catch(e){}try{O.render(true)}catch(e){w.mapErr=String(e)}};
 w.kids=(e,f)=>{(e&&e.children||[]).forEach(x=>{f(x);w.kids(x,f)})};
 w.panel=()=>{const o=[];w.kids(r.IDS.panel,b=>{if(b.tagName==='BUTTON'&&/\bdq\b/.test(b.className))o.push(b)});return o};
 w.menu=()=>w.panel().map(b=>({v:b.getAttribute('data-hv')||'',t:(b.children[1]||{}).textContent||'',lock:b.getAttribute('data-lock')||'',tag:b.children.length>2?b.children[2].textContent:'',sel:/\bsel\b/.test(b.className),map:/map244/.test(b.className),dis:b.getAttribute('aria-disabled')||''}));
 w.st=()=>({view:ev('G.view'),phase:ev('G.phase'),pl:ev('G.scene&&G.scene.pl&&G.scene.pl.id'),vid:ev('G.scene&&G.scene.vid'),at:ev('G.at'),msg:r.IDS.msgText?r.IDS.msgText.textContent:'',mode:ev('MODE')});
 /* 夜の1枚・朝の1枚(trip-ov)を閉じ、待っているタイマーを進める */
 w.flush=()=>{for(let i=0;i<60;i++){for(let q=0;q<200&&r.q();q++)r.step();const ov=c.document.body.children.filter(e=>/^trip-ov|^sr-ov/.test(e.className));if(!ov.length)return;const t=ov[ov.length-1];if(/trip-ask/.test(t.className)){t.children[1].children[0].click();continue}   /* もう1日いる */
   const row=(t.children.filter(k=>k.className==='trip-list')[0]||{children:[]}).children[0];if(row&&/calm-opt/.test(row.className))row.click();t.click()}w.loop=c.document.body.children.map(e=>e.className+':'+e.textContent.slice(0,80)).join('|')||1};
 w.look=()=>{w.map();const S=O.states();return {pos:O.pos(),at:ev('G.at'),mode:ev('MODE'),spots:O.st.spots.map((s,i)=>({id:s.id,done:S.a[i].done,lock:S.a[i].lock,glow:S.glow.indexOf(i)>=0,k:O.kind3(s.id)})),n:[ev('(function(){var d=0;PLACES.forEach(function(p){p.v.forEach(function(v){if(save.seen[v])d++})});return d})()'),ev('TOTALV')],err:w.mapErr||''}};
 w.tap=id=>{ev('G.view="map"');O.st.pos=id;ev('G.at="'+id+'"');O.st.lastAt=id;O.tap(id);return w.st()};
 w.locks=()=>Object.fromEntries([HID,IN].map(k=>[k,!!c.TRIP.lockedPlace(k)]));
 w.pick=k=>ev('pickV(PBY["'+k+'"])');
 w.press=v=>{const b=w.panel().filter(x=>x.getAttribute('data-hv')===v)[0];if(!b)return null;b.click();return w.st()};
 w.back=()=>{const b=w.panel().filter(x=>/map244/.test(x.className))[0];if(!b)return null;b.click();return w.st()};
 w.fin=()=>{ev('finishScene()');w.flush();return w.st()};
 w.seen=()=>ev('JSON.stringify(save.seen)');w.trip=()=>c.__T241.ev('JSON.stringify(TRIP.state())');w.LS=r.LS;
 return w}
const own=ROWS.filter(r=>r[1]===HID).map(r=>r[0]),inn=ROWS.filter(r=>r[1]===IN).map(r=>r[0]),arr=all(A);
const out={code:CODE,hotel:HID,inside:IN,rows:ROWS,text:MENU.t,errs:NB.errs.slice(0,3),rec:{},play:{}};
/* ---------- 1. 途中の記録 ---------- */
const N2={n:1,t0:Date.now()-26*H},DEPD={n:2,f:1,t0:Date.now()-50*H};
const CASES=[['none',[],{}],['arrived',arr,{}],['first',arr.concat(own.slice(0,1)),{}],['hotel',arr.concat(own),{}],['inside',arr.concat(inn),{}],['inside1',arr.concat(own,inn.slice(0,1)),N2],['both',arr.concat(own,inn),N2],['nextday',arr.concat(own),N2],['nextday0',arr,N2],['depday',arr.concat(own),DEPD],
 ['pos_in',arr.concat(own),N2,IN],['pos_in_wait',arr.concat(own),{},IN],['pos_other',arr.concat(own),{},'zzz']];
for(const tk of ['star','ow'])for(const [nm,sn,c,pos] of CASES){const ls=rec(tk,sn,c,pos?{'kanpe-pos210-v1':J({[PAGE[CODE]]:pos})}:{});if(!ls)continue;
 const w=open(ls),b0=w.seen(),t0=w.trip(),o={};o.seen=ROWS.map(r=>r[0]).filter(v=>JSON.parse(b0)[v]>0);o.map=w.look();o.locks=w.locks();o.errs=w.r.errs.slice(0,3);
 if(!o.locks[HID]){o.pickH=w.pick(HID);o.pickI=w.pick(IN);o.tap=w.tap(HID);o.menu=w.menu()}
 o.same=w.seen()===b0;o.trip=w.trip().replace(/"lp":\d+/,'')===t0.replace(/"lp":\d+/,'');out.rec[tk+':'+nm]=o}
{const w=open({'kd_prefs_v1':'{"silent":1}'});out.rec['none:none']={map:w.look(),locks:w.locks(),tap:w.tap(HID),menu:w.menu(),errs:w.r.errs.slice(0,3),same:true,trip:true}}
{const w=open({'chk1:kd_prefs_v1':'{"silent":1}'},{chk:1});out.rec['chk:none']={map:w.look(),locks:w.locks(),tap:w.tap(HID),menu:w.menu(),errs:w.r.errs.slice(0,3),same:true,trip:true}}
/* 時間帯の決まり(TODONLY。ロンドンの朝食は朝だけ): 時計を6時間ずつずらして、4つの時間帯で行を読む */
out.tod=[0,6,12,18].map(h=>{SH=h*H;const w=open(rec('star',arr.concat(own.slice(0,1)),{}),{shift:SH});SH=0;w.look();w.tap(HID);return {slot:w.ev('TOD.now()'),pick:w.pick(HID),seq:w.ev('PBY["'+HID+'"].seq||0'),menu:w.menu(),only:JSON.parse(J(w.c.TODONLY||{}))}});
/* ---------- 2. 着いた日 → 次の朝まで、選んで遊ぶ ---------- */
for(const tk of ['star','ow']){const ls=rec(tk,arr,{});if(!ls)continue;const L=[],w=open(ls);
 const push=(k,x)=>L.push(Object.assign({k},x));
 push('enter',{st:w.tap(HID),menu:w.menu()});
 let g=0;for(;g++<12;){const m=w.menu(),nx=m.filter(x=>x.v&&!x.lock&&!/✓|💬/.test(x.tag))[0];if(!nx)break;const s=w.press(nx.v);push('scene',{v:nx.v,st:s,hour:w.ev('TRIP.hourAt?TRIP.hourAt(null,G.at):null')});w.ev('stopSay()');push('after',{v:nx.v,st:w.fin(),menu:w.menu()})}
 const shut=w.menu().filter(x=>x.lock)[0];if(shut)push('shut',{v:shut.v,st:w.press(shut.v),menu:w.menu(),seen:w.seen().indexOf('"'+shut.v+'"')>=0});
 push('map',{st:w.back(),look:w.look(),td:w.T.state().td,day:w.T.state().day,n:w.T.stayInfo().n});
 /* 25時間後に開き直す: 日が進み、次の朝 */
 const w2=open(w.LS,{clk:25*H});w2.ev('TRIP.enter(function(){},"'+PAGE[CODE]+'")');w2.flush();
 push('day2',{look:w2.look(),day:w2.T.state().day,n:w2.T.stayInfo().n,locks:w2.locks(),st:w2.tap(HID),menu:w2.menu()});
 for(g=0;g++<12;){const m=w2.menu(),nx=m.filter(x=>x.v&&!x.lock&&!/✓|💬/.test(x.tag))[0];if(!nx)break;const s=w2.press(nx.v);push('scene',{v:nx.v,st:s,hour:w2.ev('TRIP.hourAt?TRIP.hourAt(null,G.at):null')});push('after',{v:nx.v,st:w2.fin(),menu:w2.menu()})}
 /* 再訪: ✓/💬 の行を選ぶ。終わったらホテルに戻る。数え方・日付は変わらない */
 const rv=w2.menu().filter(x=>x.v&&/💬/.test(x.tag)).map(x=>x.v),d0=w2.T.state().day;for(const v of rv){const s=w2.press(v);push('revisit',{v,st:s,rvb:w2.ev('(function(){var c=STALK._D().c;c=c[Object.keys(c)[0]];return (c.rvn&&c.rvn[G.scene.vid])||c.rvb[G.scene.vid]})()')});push('after',{v:s.vid,rv:1,st:w2.fin(),menu:w2.menu(),dday:w2.T.state().day-d0})}
 const again=w2.menu().filter(x=>x.v&&/✓/.test(x.tag))[0];if(again){push('again',{v:again.v,st:w2.press(again.v)});w2.r.IDS.exitBtn.click();push('exit',{st:w2.st(),look:w2.look()})}
 out.play[tk]={L,err:[w.r.errs.slice(0,2),w2.r.errs.slice(0,2),CLICKERR.slice(0,3),w.loop||0,w2.loop||0]}}
/* ---------- 3. 場面と丸の数 ---------- */
out.count=JSON.parse(nev('JSON.stringify({places:Object.keys(MODES).map(function(m){return [m,MODES[m].p.map(function(p){return [p.id,(p.v||[]).length]})]}),spots:OM198.cfg.maps[0].spots.map(function(s){return s.id}),inh:OM198.inh,grp:TRIP.PLACEGRP,hour:TRIP.HOUR||null})'));
console.log(J(out));
