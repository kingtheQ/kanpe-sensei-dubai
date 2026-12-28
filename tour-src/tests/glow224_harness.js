/* タスク224(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、1枚の地図の「光る場所」(OM198.states().glow)を
   手続きの1歩ずつ読む。到着の手続き → 街 → (1日目の自由時間) → 出発の日 → 出発の手続き。羽田は出発の日(1日目)と帰りの日。
   DOM は何を聞かれても受け流す作り物(画面の見え方は見ない)。glow217_harness.js と同じ作り。
   使い方: node glow224_harness.js <リポジトリの根> <都市コード(HND・NBO・DOH…)> → 標準出力に JSON */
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
const PAGE={HND:'tour',NBO:'tour',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
const ROOT=process.argv[2],CODE=process.argv[3],TK=process.argv[4]||'star';
const FILE=ROOT+'/tour/'+(PAGE[CODE]==='tour'?'':PAGE[CODE]+'/')+'index.html';
const B0=boot(FILE);if(B0.errs.length){console.error(B0.errs.join('\n'))}const B=B0.ctx,T=B.TRIP,OM0=B.OM198;
function ymd(code){const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day}
/* その場所の場面(どれか1つ見れば済み)。券で場面がちがう場所は、その券の場面 */
function pv(id){const p=OM0.place(id);if(!p)return [];return (p.tkv&&p.tkv[TK])||p.v||[]}
/* kind: trip(旅の中)・chk(チェックモード)・none(券の前)。o: {seen:[場所], td, f(出発の日), ret(帰りの日), keep} */
function run(kind,o){
 const ls={},sv={};(o.seen||[]).forEach(id=>pv(id).forEach(v=>sv[v]=1));
 if(kind==='trip'){
  const legs=T.LEGS[TK].map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:0,l:0}));
  if(CODE!=='HND'||o.ret){for(let i=0;i<legs.length;i++){legs[i].f=1;legs[i].l=1;if(!o.ret&&legs[i].to===CODE)break}}
  let td;if(CODE==='HND'){td=o.ret?T.ROWS[TK].filter(r=>r[5].indexOf('hnd_ret')>=0)[0][0]:1}else td=T.groupTd(T.ARRGRP[CODE]);
  const s={v:1,trip:1,rev:999,tk:TK,day:td,td,ph:'day',legs,days:[],cur:{led:[],pick:[]},bun:1};
  if(CODE!=='HND'){s.r210=1;s.c={code:CODE,t0:Date.now()-(o.f?30:25)*3600e3,n:o.f?1:0,ld:ymd(CODE),lp:Date.now()};if(o.f)s.c.f=1}   /* 2026-12-28: 着いてから25時間。24時間たつ前の出発は光らず時計になった(test_depclock1225.py・test_onestop1228.py)ので、光り方は出発できる時刻のあとで見る */
  ls['kanpe-trip-v1']=JSON.stringify(s);
 }
 const tv={seen:sv};if(kind!=='none')tv.ticket=TK;if(o.keep)tv.keep={hnd1:1};
 ls['kanpe-tour-save-v1']=JSON.stringify(tv);
 const r=boot(FILE,{ls,chk:kind==='chk'}),OM=r.ctx.OM198;
 const m0=CODE==='HND'?(o.ret?'hret':'hdep'):'arr';
 try{OM.setMode(m0)}catch(e){}try{OM.showMap()}catch(e){}try{OM.render(true)}catch(e){}
 const S=OM.states(),id=i=>OM.st.spots[i].id;
 return {errs:r.errs,map:OM.st.m&&OM.st.m.city||null,pos:OM.st.pos,spots:OM.st.spots.map(s=>s.id),glow:S.glow.map(id),lock:S.a.map((a,i)=>a.lock?id(i):null).filter(Boolean),done:S.a.map((a,i)=>a.done?id(i):null).filter(Boolean)};
}
/* 場所を場面の並び順(その MODE の PLACES の並び)で */
function order(ids){const ms=['hdep','hret','arr','city','stay','air','dep'],pi=id=>{for(const m of ms){const L=OM0.modePlaces(m);const q=L.indexOf(id);if(q>=0)return q}return 999};return ids.slice().sort((a,b)=>pi(a)-pi(b))}
const PG=T.PLACEGRP,out={code:CODE,tk:TK,steps:[]};
function add(name,kind,o){const r=run(kind,o);r.name=name;r.kind=kind;out.steps.push(r)}
if(CODE==='HND'){
 const dep=order(Object.keys(PG).filter(id=>PG[id]==='hnd_dep'));out.arr=[];out.dep=dep;out.ret=['hreturn'];out.xtra=['hndschool'];out.town=[];
 ['trip','chk'].forEach(k=>{for(let i=0;i<dep.length;i++)add('dep'+i,k,{seen:dep.slice(0,i)})});
 add('ret0','trip',{ret:1,keep:1,seen:dep});add('ret1','trip',{ret:1,keep:1,seen:dep.concat(['hreturn'])});
 add('chk_ret0','chk',{seen:dep});add('chk_ret1','chk',{seen:dep.concat(['hreturn'])});
 add('none','none',{});
}else{
 const A=T.ARRGRP[CODE],REQ=T.REQ210[CODE],DEP=T.DEP210[CODE],X=T.XTRA214;
 const all=Object.keys(PG);
 const arr=order(all.filter(id=>PG[id]===A)),dep=order(all.filter(id=>PG[id]===DEP&&!/apt2$/.test(id))),   /* 2026-12-28: 空港の寄り道(<都市>apt2)は手続きに数えない。12都市では 2026-12-20 に出発の場所の▶へ統合済み(丸がない) */
  town=all.filter(id=>REQ.indexOf(PG[id])>=0&&PG[id]!==A);
 out.arr=arr;out.dep=dep;out.town=town;out.xtra=Object.keys(X).filter(id=>X[id]===CODE);out.ret=[];
 ['trip','chk','none'].forEach(k=>{
  for(let i=0;i<=arr.length;i++)add('arr'+i,k,{seen:arr.slice(0,i)});
  add('free',k,{seen:arr.concat(town)});   /* 1日目: 街の必須を終えた・出発はまだ */
  for(let i=0;i<dep.length;i++)add('dep'+i,k,{seen:arr.concat(town,dep.slice(0,i)),f:1});   /* 出発の日 */
 });
}
out.names={};out.steps.forEach(r=>r.spots.forEach(id=>{const p=OM0.place(id);out.names[id]=(p&&p.name)||id}));
console.log(JSON.stringify(out));
