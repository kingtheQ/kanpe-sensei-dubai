/* タスク221(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、賢者の広間のチケット選び(pickRun)の中身と、選んだあとの動きを読む。
   DOM は作り物(画面の見え方は見ない)。使い方: node pick221_harness.js <ページの index.html> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 /* ゲームの本体は1つの (function(){ ... })() の中にある(218 と同じ)。最後に「中を見る口」(eval)を1つだけ足す */
 const TAIL='requestAnimationFrame(frame);\n})();\n';
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL))scripts[i]=x.slice(0,-TAIL.length)+'window.__T221={ev:function(s){return eval(s)}};'+TAIL});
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

function fakeEl(tag){const e={tag,className:'',textContent:'',children:[],dataset:{},classList:null,h:{},type:'',
 appendChild(c){this.children.push(c);return c},addEventListener(k,f){this.h[k]=f},setAttribute(){},style:{}};
 const cls=new Set();e.classList={add(...a){a.forEach(x=>cls.add(x))},remove(...a){a.forEach(x=>cls.delete(x))},contains(x){return cls.has(x)},toggle(x,on){if(on===undefined?!cls.has(x):on)cls.add(x);else cls.delete(x)}};
 Object.defineProperty(e,'cls',{get(){return (e.className+' '+[...cls].join(' ')).trim()}});return e}
function tree(e){return {cls:e.cls,text:e.textContent,tk:e.dataset.tk||null,ch:e.children.map(tree)}}
function run(file,vid,view){
 const r=boot(file,{ls:{}}),c=r.ctx;const Q=[];const calls=[];
 if(!c.__T221)return {errs:r.errs.concat(['no hook'])};
 const ev=s=>c.__T221.ev(s);
 c.document.createElement=t=>fakeEl(t);
 const panel=fakeEl('div');c.__panel=panel;c.__calls=calls;c.__Q=Q;
 ev("panel=window.__panel;later=function(ms,fn){window.__Q.push(fn)};"+
  "['say','stopSay','setMsgInstant','applyCtx','storeSave','winStart','winRun','showMap'].forEach(function(k){});"+
  "say=function(){window.__calls.push('say')};stopSay=function(){};setMsgInstant=function(){};applyCtx=function(){};"+
  "storeSave=function(){window.__calls.push('storeSave')};winStart=function(){window.__calls.push('winStart')};"+
  "winRun=function(){window.__calls.push('winRun')};showMap=function(){window.__calls.push('showMap')};"+
  "clearPanel=function(){window.__panel.children=[]};Snd={fx:function(){}};G.sid=7;save.win=null;");
 const S={vid,d:ev('DLG')[vid]};
 ev('pickRun')(S);
 const t=tree(panel);
 const wrap=panel.children[0],box=wrap&&wrap.children.find(x=>x.cls.indexOf('tkpick')>=0);
 const btn=box&&box.children.find(x=>x.dataset.tk===(view?'star':'ow'));
 if(btn)btn.h.click();
 for(let i=0;i<5&&Q.length;i++){const f=Q.shift();try{f()}catch(e){r.errs.push('later: '+e.message)}}
 const ART=ev('typeof ART!=="undefined"?ART:null'),D=ev('DLG')[vid];
 return {errs:r.errs,tree:t,calls,phase:ev('G.phase'),win:ev('save.win'),dlg:D?{bg:D.bg,hook:D.hook,view:!!D.view}:null,
  art:ART&&ART.sage?{bg:ART.sage.bg,strips:ART.sage.strips,globe:ART.sage.hall.globe,crystal:ART.sage.hall.crystal,sage:ART.sage.hall.sage,lulu:ART.sage.hall.lulu,king:ART.sage.hall.king,chand:ART.sage.hall.chandelier||null}:null,
  pick:ev('PICK221')}}
const f=process.argv[2];
console.log(JSON.stringify({main:run(f,'sage_rev',false),view:run(f,'pick221',true)}));
