/* 2026-12-22 マップ演出の試作(mapfx1222.js)の恒常テストの道具・ブラウザ不要。glow235_harness.js の作り方をそのまま使う。
   生成ページを node の vm で動かし、地図の見た目が変わったときに演出の部品へ「スタンプ・解放・出発ゲート」が正しく渡るかを読む(画面の見え方は見ない)。
   使い方: node mapfx1222_harness.js <リポジトリの根> <都市コード> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const doc=stub('document');doc.getElementById=id=>stub('#'+id);doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:opt.chk?'?check=1':'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:()=>0,clearTimeout:()=>{},setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);const errs=[];
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 return {ctx,errs};
}
const PAGE={NBO:'tour',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
const ROOT=process.argv[2],CODE=process.argv[3];
const FILE=ROOT+'/tour/'+(PAGE[CODE]==='tour'?'':PAGE[CODE]+'/')+'index.html';
const T=boot(FILE).ctx.TRIP;
function ymd(code){const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day}
function vids(gs){const a=[];gs.forEach(g=>T.GROUPS[g].forEach(r=>a.push(r[0])));return a}
function mk(kind,seen,normal){
 const ls={},sv={};seen.forEach(v=>sv[v]=1);
 if(kind==='trip'){
  const legs=T.LEGS.star.map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:0,l:0}));
  for(let i=0;i<legs.length;i++){legs[i].f=1;legs[i].l=1;if(legs[i].to===CODE)break}
  const td=T.groupTd(T.ARRGRP[CODE]);
  ls['kanpe-trip-v1']=JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:td,td,ph:'day',legs,days:[],cur:{led:[],pick:[]},bun:1,r210:1,c:{code:CODE,t0:Date.now()-3600e3,n:0,ld:ymd(CODE),lp:Date.now()}});
 }
 if(normal)ls['kanpe-chk235-normal']='1';   /* 作り物の Storage では chk1: へ向ける仕組みが効かないので、そのままの名前で置く */
 ls['kanpe-tour-save-v1']=JSON.stringify({ticket:'star',seen:sv});
 const r=boot(FILE,{ls,chk:kind!=='trip'}),OM=r.ctx.OM198;
 try{OM.setMode('arr')}catch(e){}try{OM.showMap()}catch(e){}try{OM.render(true)}catch(e){}
 return {r,OM};
}
function snap(r,OM){const S=OM.states(),id=i=>OM.st.spots[i].id;
 return {errs:r.errs,pos:OM.st.pos,glow:S.glow.map(id),lock:S.a.map((a,i)=>a.lock?id(i):null).filter(Boolean),
  tapLock:OM.st.spots.map((s,i)=>OM.lockedIn(s.id,s.m)?s.id:null).filter(Boolean),normal:!!OM.chkNormal(),done:S.a.map((a,i)=>a.done?id(i):null).filter(Boolean)}}
function run(kind,seen,normal){const x=mk(kind,seen,normal);return snap(x.r,x.OM)}
const A=T.ARRGRP[CODE],REQ=T.REQ210[CODE],DEP=T.DEP210[CODE];
/* 同じページの中で save.seen を足していき、地図を描きなおすたびに演出の部品が受け取ったもの(待ちの列・前の見た目のまま残すもの)を読む */
function steps(kind,list){
 const x=mk(kind,[],kind!=="trip"),OM=x.OM,F=x.r.ctx.MAPFX1222,out=[];
 const one=(label)=>{try{OM.render(true)}catch(e){}const S=OM.states(),id=i=>OM.st.spots[i].id;
  out.push({label,has:!!F,queued:F?F.dbg.queued():-1,queue:F?F.dbg.queue():null,hold:F?F.dbg.hold():null,glow:S.glow.map(id),done:S.a.map((a,i)=>a.done?id(i):null).filter(Boolean),pos:OM.st.pos});
  /* 次の段のために、待っている演出を片づける(本物ではブラウザで流れて消える) */
  if(F){try{F.dbg.pause(true)}catch(e){}}};
 one('start');
 list.forEach(([label,vs])=>{vs.forEach(v=>OM.seen(v,1));one(label)});
 return {errs:x.r.errs,has:!!F,steps:out,dur:F?F.dbg.DUR:null,lines:F?F.dbg.LINES:null};
}
function seenOf(g){return T.GROUPS[g].map(r=>r[0])}
const out={code:CODE,A,REQ,DEP,depIds:[],trip:null,chk:null};
const arr=seenOf(A),town=[];REQ.filter(g=>g!==A).forEach(g=>seenOf(g).forEach(v=>town.push(v)));
const L=[['arr1',arr.slice(0,1)],['arrRest',arr.slice(1)],['town',town]];
out.trip=steps('trip',L);out.chk=steps('chk',L);
console.log(JSON.stringify(out));
