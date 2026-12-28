/* タスク235(恒常テストの道具・ブラウザ不要。glow217_harness.js の作り方をそのまま使う): チェックモードの「通常の開き方で見る」切替(kanpe-chk235-normal)と「到着直後にもどす」を、生成ページを node で動かして確かめる。
   元の説明: タスク217: 生成ページ(tour/<都市>/index.html)の中の script を node の vm でそのまま動かし、
   1枚の地図の「光る場所」(OM198.states().glow)を読む。DOM は何を聞かれても受け流す作り物(画面の見え方は見ない)。
   使い方: node glow217_harness.js <リポジトリの根> <都市コード> → 標準出力に JSON(場面ごとの 光る場所・鍵・済み) */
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
  ls['kanpe-trip-v1']=JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:td,td,ph:'day',legs,days:[],cur:{led:[],pick:[]},bun:1,r210:1,c:{code:CODE,t0:Date.now()-25*3600e3,n:0,ld:ymd(CODE),lp:Date.now()}});   /* 2026-12-28: 着いてから25時間。24時間たつ前の出発は光らず時計になった(test_depclock1225.py・test_onestop1228.py)ので、光り方は出発できる時刻のあとで見る */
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
const av=vids([A]);
const out={code:CODE,spots:null,PG:{},X:T.XTRA214,A,DEP,REQ,cases:{}};
[['start',[]],['mid',av.slice(0,1)],['arrdone',av],['req',vids(REQ)]].forEach(([k,sn])=>{
 out.cases['trip_'+k]=run('trip',sn,false);
 out.cases['chk_'+k]=run('chk',sn,false);
 out.cases['chkn_'+k]=run('chk',sn,true);
});
/* 通常のプレイ(チェックモードでない)に切替の名前が置かれていても、何も変わらない */
out.cases['tripkey_start']=run('trip',[],true);
/* 切替をボタンで入れる・切る */
(function(){const x=mk('chk',av,false);const a=snap(x.r,x.OM);const on=x.OM.setNormal(true);const b=snap(x.r,x.OM);const off=x.OM.setNormal(false);const c=snap(x.r,x.OM);
 out.toggle={before:a,on,afterOn:b,off,afterOff:c}})();
/* 到着直後にもどす: 街の必須まで済ませた点検の記録から、この都市の済みを消す */
(function(){const x=mk('chk',vids(REQ),true);const a=snap(x.r,x.OM);const ok=x.OM.arrive();const b=snap(x.r,x.OM);
 const sv=x.r.ctx.OM198.save().seen,left=vids(REQ).filter(v=>sv[v]);out.arrive={before:a,ok,after:b,left}})();
/* 通常のプレイでは arrive・setNormal は何もしない */
(function(){const x=mk('trip',av,false);out.tripApi={arrive:x.OM.arrive(),set:x.OM.setNormal(true),normal:x.OM.chkNormal(),seenLeft:av.filter(v=>x.OM.save().seen[v]).length}})();
const P=boot(FILE).ctx;try{P.OM198.setMode('arr')}catch(e){}try{P.OM198.render(true)}catch(e){}
out.spots=P.OM198.st.spots.map(s=>({id:s.id,m:s.m,br:s.bp>=0}));
out.spots.forEach(s=>{out.PG[s.id]=T.PLACEGRP[s.id]||null});
console.log(JSON.stringify(out));
