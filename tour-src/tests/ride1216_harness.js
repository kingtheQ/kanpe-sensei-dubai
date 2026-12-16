/* 2026-12-16 ride1216(恒常テストの道具・ブラウザ不要。ride239_harness.js と同じ作り): 乗り場で「選んだ移動手段」と地図の乗り物が合っているかを読む。元の説明: タスク239(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、1枚の地図の道(OM198.edges())と
   2つの場所の間の移動の道すじ(OM198.legs(): 乗り物か歩きか)を14都市ぶん読む。DOM は glow224_harness.js と同じ作り物。
   使い方: node ride1216_harness.js <リポジトリの根> → 標準出力に JSON */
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
const ROOT=process.argv[2],out={};
for(const c of Object.keys(PAGE)){
 const F=ROOT+'/tour/'+(PAGE[c]==='tour'?'':PAGE[c]+'/')+'index.html';
 const B0=boot(F,{chk:1}),B=B0.ctx,OM=B.OM198;
 try{OM.setMode('arr')}catch(e){}try{OM.showMap()}catch(e){}try{OM.render(true)}catch(e){}
 const sp=OM.st.spots,hub=OM.hub(),r={errs:B0.errs,hub:hub,spots:[],choices:{},town:{}};
 sp.forEach(s=>{const p=OM.place(s.id)||{};r.spots.push({id:s.id,m:s.m,ride:s.ride||'',rb:s.rb||null,v:p.v||[],isHub:!!p.hub,menu:(p.menu||[]).map(x=>x[1]),hubEn:p.hubEn||''})});
 const arr=sp.filter(s=>s.m==='arr');
 /* 到着の各スポットから ホテルまでの道すじ(選ぶ場所は、選んだ場面ごとに) */
 arr.forEach(s=>{
  const p=OM.place(s.id)||{},vs=(s.rb?Object.keys(s.rb):[null]);
  r.choices[s.id]={};
  vs.forEach(v=>{if(v)OM.choose(s.id,v);r.choices[s.id][v||'']=OM.legs(s.id,hub)});
 });
 /* ホテルから街のスポットへの道すじ(歩きだけのはず) */
 sp.filter(s=>s.m!=='arr'&&s.m!=='dep'&&s.id!==hub&&!(s.br0)).slice(0,6).forEach(s=>{r.town[s.id]=OM.legs(hub,s.id)});
 out[c]=r;
}
console.log(JSON.stringify(out));
