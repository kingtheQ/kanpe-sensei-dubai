/* タスク239(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、場面の途中で「マップにもどる」(#exitBtn)を押したときの動きを読む。
   その都市の場面に入り、会話を少し進めてから押す → 地図にもどったか・地図のモード(都市)が変わらないか・保存(localStorage と save.seen)が変わらないか。
   DOM は作り物(画面の見え方は見ない)。地図を描くところは作り物の DOM で止まるが、そこまでに状態は決まっている。
   使い方: node exit239_harness.js <ページの index.html> [<地図のモード>:]<場所のid>... → 標準出力に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 /* ゲームの本体は1つの (function(){ ... })() の中にある(218 と同じ)。最後に「中を見る口」(eval)を1つだけ足す */
 const TAIL='requestAnimationFrame(frame);\n})();\n';
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL))scripts[i]=x.slice(0,-TAIL.length)+'window.__T239={ev:function(s){return eval(s)}};'+TAIL});
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const doc=stub('document');const IDS={},H={};doc.getElementById=id=>{if(!IDS[id]){const s=stub('#'+id);s.addEventListener=(k,f)=>{(H[id+':'+k]=H[id+':'+k]||[]).push(f)};IDS[id]=s}return IDS[id]};   /* ボタンに付いた押したときの処理を取っておく */doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:opt.chk?'?check=1':'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:()=>0,clearTimeout:()=>{},setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);const errs=[];
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 return {ctx,errs,H,LS};
}

const file=process.argv[2],ids=process.argv.slice(3),out=[];
for(const arg of ids){
 const md=arg.indexOf(':')>0?arg.split(':')[0]:'',id=arg.indexOf(':')>0?arg.split(':')[1]:arg;
 const r=boot(file,{chk:1}),c=r.ctx;
 const ev=s=>{try{return c.__T239.ev(s)}catch(e){return 'ERR '+e.message}};
 const snap=()=>JSON.stringify(Object.keys(r.LS).sort().map(k=>[k,r.LS[k]]));
 const o={id,errs:r.errs.slice(0,3),hook:!!c.__T239,handlers:(r.H['exitBtn:click']||[]).length};
 if(md)ev('try{setMode('+JSON.stringify(md)+')}catch(e){}');
 o.mode0=ev('MODE');
 /* その場所より前の場所と、到着の手続きは済み(進み具合がある状態)にしておく */
 ev('(function(){var L=PLACES.map(function(p){return p.id}),i=L.indexOf('+JSON.stringify(id)+');var D=L.slice(0,Math.max(0,i));if(MODE!=="arr"&&MODES.arr)MODES.arr.p.forEach(function(p){D.push(p.id)});D.forEach(function(k){PBY[k].v.forEach(function(v){save.seen[v]=1})});storeSave()})()');
 o.done0=ev('Object.keys(save.seen).filter(function(k){return save.seen[k]>0}).length');
 o.enter=ev('try{enterPlace('+JSON.stringify(id)+');"ok"}catch(e){"E "+e.message}');
 o.scene=ev('G.scene&&G.scene.vid');
 /* 会話を少し進める(相手の番→自分の番)。作り物の DOM で止まっても、その場面の途中にいる */
 ev('try{if(G.scene){G.ti=Math.min(1,(G.scene.turns||[]).length-1);G.phase="cue"}}catch(e){}');
 o.mid={view:ev('G.view'),ti:ev('G.ti'),phase:ev('G.phase')};
 const ls=snap(),seen=ev('JSON.stringify(save.seen)');
 let err='';try{(r.H['exitBtn:click']||[]).forEach(f=>f())}catch(e){err=String(e&&e.message||e)}
 o.after={view:ev('G.view'),scene:ev('G.scene'),mode:ev('MODE'),at:ev('G.at'),phase:ev('G.phase'),lsSame:ls===snap(),seenSame:seen===ev('JSON.stringify(save.seen)'),err};
 out.push(o)}
console.log(JSON.stringify(out));
