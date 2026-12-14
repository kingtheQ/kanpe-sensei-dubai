/* タスク238(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、🌏(世界マップへ)を出すかどうか(WB238.show)を
   地図のモードごと・場面(ハブ／ハブでない／合宿)ごとに読む。wbSync を呼んだあとの 🌏 ボタンの style.display も読む。
   DOM は何を聞かれても受け流す作り物。glow224_harness.js と同じ作り。
   使い方: node wb238_harness.js <ページのファイル> [trip] → 標準出力に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const doc=stub('document');doc.getElementById=id=>stub('#'+id);doc.querySelector=()=>stub('q');doc.querySelectorAll=sel=>(/世界マップへ/.test(String(sel))?WBTN:[]);doc.readyState='complete';doc.fonts=undefined;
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

const FILE=process.argv[2],KIND=process.argv[3]||'none';
var WBTN=[0,1,2,3].map(i=>({isConnected:true,style:{display:''},id:'wb'+i}));
const ls={};
if(KIND==='trip'){ls['kanpe-tour-save-v1']=JSON.stringify({seen:{},ticket:'star'});}
/* hnd: 券を買って羽田にいる日(1日目・出発の場面はまだ)。旅の記録は glow224_harness.js と同じ作り */
if(KIND==='hnd'){const T0=boot(FILE).ctx.TRIP;const legs=T0.LEGS.star.map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:0,l:0}));
 ls['kanpe-trip-v1']=JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:1,td:1,ph:'day',legs,days:[],cur:{led:[],pick:[]},bun:1});
 ls['kanpe-tour-save-v1']=JSON.stringify({seen:{},ticket:'star'});}
const R=boot(FILE,{ls});if(R.errs.length)console.error('ERRS',R.errs.join(' / ').slice(0,800));const C=R.ctx,out={file:FILE,errs:R.errs,hasWB:!!C.WB238,hasOM:!!C.OM198,modes:{},scene:{},btn:{}};
if(C.WB238){
 const OM=C.OM198,G=C.WB238.g(),WS=()=>C.WB238.sync();
 const modes=OM?[].concat(...OM.cfg.maps.map(m=>m.modes)):[];
 for(const m of modes){try{OM.setMode(m)}catch(e){}
  G.view='map';G.scene=null;G.camp=null;out.modes[m]=C.WB238.show();
  try{WS()}catch(e){out.errs.push('wbSync '+e.message)}out.btn[m]=WBTN.map(b=>b.style.display);
  G.view='scene';G.scene={hub:true,d:{}};out.scene[m]={hub:C.WB238.show()};
  try{WS()}catch(e){}out.scene[m].btn=WBTN.map(b=>b.style.display);
  G.scene={hub:false,d:{}};out.scene[m].talk=C.WB238.show();
  G.scene={hub:true,d:{}};G.camp={};out.scene[m].camp=C.WB238.show();G.camp=null;
 }
 G.view='map';G.scene=null;out.noMode=(()=>{try{return C.WB238.show()}catch(e){return 'err'}})();
}
console.log(JSON.stringify(out));
