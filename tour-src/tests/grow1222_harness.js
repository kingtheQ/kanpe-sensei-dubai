/* 2026-12-22(キングとルルの成長・恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、気持ち・行動の選択(feel)・ルルの一言・応援を確かめる。
   起動の部分は wplane228_harness.js と同じ作法(時計は作り物・画面は作り物の部品・Azure と端末の読み上げは記録だけ)。
   使い方: node grow1222_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T1222={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
 const LS=Object.assign({},opt.ls||{});
 const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const Q=[];let now=0,seq=0;const errs=[];
 function st(fn,ms){const id=++seq;Q.push({id,t:now+Math.max(0,+ms||0),fn});return id}
 function ct(id){const i=Q.findIndex(x=>x.id===id);if(i>=0)Q.splice(i,1)}
 async function run(maxMs,until){const end=now+maxMs;let n=0;await flush();
  while(Q.length&&n<20000&&!(until&&until())){Q.sort((a,b)=>a.t-b.t||a.id-b.id);if(Q[0].t>end)break;const x=Q.shift();now=x.t;n++;
   try{x.fn()}catch(e){errs.push('timer: '+String(e&&e.message||e))}await flush()}
  if(now<end&&!(until&&until()))now=end}
 const made=[];
 function mkEl(tag){const o={tagName:String(tag).toUpperCase(),gone:0,l:{},kids:[],style:{},dataset:{},className:'',textContent:'',
  classList:{add(){},remove(){},toggle(){},contains(){return false}},
  addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},
  click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){},target:p}))},
  appendChild(c){o.kids.push(c);return c},insertBefore(c){o.kids.push(c);return c},remove(){o.gone=1},
  setAttribute(){},getAttribute(){return null},querySelector(){return null},querySelectorAll(){return new Proxy([],{get(t,k){if(typeof k==='string'&&/^\d+$/.test(k))return stub('qa'+k);return t[k]}})},focus(){},blur(){},
  getContext(){return stub('ctx2d')},getBoundingClientRect(){return {left:0,top:0,width:100,height:40,right:100,bottom:40}}};
  const p=new Proxy(o,{get(t,k){if(k in t)return t[k];return stub('el.'+String(k))},set(t,k,v){t[k]=v;return true}});made.push(p);return p}
 const doc=stub('document');doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 doc.createElement=mkEl;const ids={};doc.getElementById=id=>id==='panel'?(ids[id]=ids[id]||mkEl('div')):stub('#'+id);
 /* ---- 鳴っている声の記録(2本の線) ---- */
 const L={said:[],over:[],az:null,nat:null,log:[]};
 function overlap(tag){if(L.az&&L.nat)L.over.push({at:now,tag,az:L.az.text,azWho:L.az.who,nat:L.nat.text})}
 const synth={speak(u){const it={text:String(u&&u.text||''),pitch:u&&u.pitch};L.said.push({how:'native',text:it.text,at:now});L.nat=it;overlap('native-start');
   const dur=Math.max(800,it.text.length*70);st(()=>{if(L.nat===it){L.nat=null;try{u.onend&&u.onend()}catch(e){}}},dur)},
  cancel(){L.nat=null},pause(){},resume(){},getVoices(){return []},get speaking(){return !!L.nat},pending:false,addEventListener(){}};
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,sessionStorage:localStorage,document:doc,navigator:{userAgent:'node',language:'ja',onLine:true},
  location:{search:opt.search||'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:st,clearTimeout:ct,setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  speechSynthesis:synth,SpeechSynthesisUtterance:function(t){this.text=t},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>now},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 if(!hooked||!ctx.__T1222)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T1222?ctx.__T1222.ev:(()=>undefined);
 /* ---- Azure の外側を作り物に。plan(text) が {ms:作るのにかかる時間, fail:true} を返す ---- */
 const A=ev('AZV');let plan=()=>({ms:600});
 if(A){
  A.enabled=()=>true;A.warm=()=>{};
  const g=function(vo,text,rate){const p=plan(text,vo)||{};L.log.push({get:text,v:vo.v,at:now});
   return new Promise((res,rej)=>{st(()=>{if(p.fail)rej('synth_fail');else res({url:'az|'+vo.v+'|'+text,src:'live'})},p.ms||600)})};
  if(typeof A.get0==='function')A.get0=g;else A.get=g;   /* 変更前のページ(get0 が無い)でも同じ条件で比べられるように */
  const stop0=A.stop;
  A.stop=function(){if(L.az)L.az.stopped=1;L.az=null;return stop0.apply(this,arguments)};
  A.play=function(url,onStart,onEnd,onErr,who){
   const tok={};A.cur=tok;A.curWho=who||null;const parts=String(url).split('|'),it={v:parts[1],text:parts.slice(2).join('|'),who:who||null};
   st(()=>{if(A.cur!==tok)return;L.az=it;L.said.push({how:'azure',v:it.v,text:it.text,who:it.who,at:now});overlap('azure-start');onStart();
    st(()=>{if(A.cur===tok){A.cur=null;A.curWho=null;if(L.az===it)L.az=null;onEnd()}},Math.max(900,it.text.length*65))},40)};
 }
 return {ctx,ev,run,made,L,errs,clock:()=>now,setPlan(f){plan=f},A,
  press(label){for(let i=made.length-1;i>=0;i--){const e=made[i];if(e.tagName==='BUTTON'&&!e.gone&&String(e.textContent).indexOf(label)>=0&&(e.l.click||[]).length){e.gone=1;e.click();return true}}return false}};
}
const ROOT=process.argv[2];
const out={};
function btns(c){return c("(function(){var o=[];(panel.kids||[]).forEach(function(b){if(b&&b.className&&String(b.className).indexOf('feel1222')>=0)(b.kids||[]).forEach(function(x){o.push({k:x.dataset.k,g:x.dataset.g,cls:String(x.className),lb:x.kids&&x.kids[1]?String(x.kids[1].textContent):''})})});return o})()")}
function kj(c){return c("(function(){var o=null;(panel.kids||[]).forEach(function(b){if(b&&String(b.className).indexOf('kj1222')>=0)o=String(b.textContent)});return o})()")}
async function scene(page,vid,ti,opt){
 opt=opt||{};const B=boot(ROOT+page,{search:opt.search||''});const c=B.ev;const r={vid,page};
 try{
  c("window.__m1222=[];(function(){var f=setMsgInstant;setMsgInstant=function(a,b){window.__m1222.push([String(a),String(b||''),G.phase]);return f.apply(this,arguments)}})()");
  if(opt.pre)c(opt.pre);
  c("startVid({id:'t1222',tip:['']},'"+vid+"',null)");await B.run(300);
  if(opt.plain)c("clearTimers();stopSay();G.ti="+ti+";G.phase='cue'");   /* 選択の無い番はマイクの画面を出さない(実機でしか分からない) */
  else{c("clearTimers();stopSay();G.ti="+ti+";G.phase='cue';showCue()");await B.run(50)}
  r.phase=c("G.phase");r.stage=c("grStage()");r.btns=btns(c);r.kj=kj(c);r.turns=c("G.scene.turns.length");
  if(opt.pick||opt.plain){
   const n0=B.L.said.length;
   if(opt.plain){c("clearTimers();stopSay();G.phase='cue'")}   /* 選択の無い番(ルルのおっちょこちょいの一言など) */
   else c("(function(){var T=G.scene.turns[G.ti],L=T.opts.filter(function(x){return grShow(x,grStage())}),o='"+opt.pick+"'==='@last'?L[L.length-1]:T.opts.filter(function(x){return x.k==='"+opt.pick+"'})[0];feelPick(T,o)})()");
   await B.run(30);r.phaseAfterPick=c("G.phase");r.cue=c("G.scene.turns[G.ti].cue");
   c("clearTimers();stopSay();G.phase='cue'");   /* マイク(実機でしか分からない)は飛ばし、発音が通ったところから */
   c("onPass()");
   for(let i=0;i<120&&c("G.ti")<= ti;i++)await B.run(100);
   r.tiAfter=c("G.ti");r.said=B.L.said.slice(n0).map(x=>[x.text,x.who||x.how]);r.msgs=c("window.__m1222").slice(-8);
   r.gr=c("JSON.stringify(save.gr)")}
  if(opt.after)r.after=c(opt.after);
 }catch(e){r.err=String(e&&e.message||e)}
 r.errs=B.errs.slice(0,5);return r}
(async()=>{
 if(process.argv[3]==='g1224'){   /* 2026-12-24(task-5): 全都市へ広げた選択(test_grow1224.py) */
  out.early=await scene('/tour/index.html','nbo_rv_safari_b',1,{pick:'@last'});
  out.mid=await scene('/tour/rome/index.html','rom_rv_mouth_b',2,{pick:'@last'});
  out.late=await scene('/tour/newyork/index.html','nyc_rv_gct_pizza',3,{pick:'@last'});
  out.koko=await scene('/tour/zurich/index.html','fr_rom_trouble',0,{pick:'@last'});
  out.hnl=await scene('/tour/honolulu/index.html','hnl_ev_bag',0,{pick:'@last'});
  out.clumsy=await scene('/tour/rome/index.html','rom_x_keyhole',1,{plain:1});
  out.clumsy2=await scene('/tour/sydney/index.html','syd_x_wharf_tap',1,{plain:1});
  console.log(JSON.stringify(out));return}
 if(process.env.ONLY){const t0=Date.now();out.one=await scene(process.env.PAGE,process.env.ONLY,+process.env.TI,{pick:process.env.PICK});out.ms=Date.now()-t0;console.log(JSON.stringify(out));return}
 /* ① 羽田の機内放送: ここぞを選ぶ。割りこみの場面(ev)では、場面を言い終えたときの応援は出さない */
 out.ca=await scene('/tour/index.html','hnd_ev_ca_ow',0,{pick:'yes',after:"[grow1222Praise()]"});
 /* ② ナイロビの重いスーツケース(心の声)。ここで仕組みの決まりもまとめて見る(ページを起こす回数を減らす) */
 out.bag=await scene('/tour/index.html','nbo_bag1',3,{pick:'no',after:"(function(){var o={};"
  +"o.show=[grShow({g:'step'},0),grShow({g:'wow'},1),grShow({g:'wow'},2),grShow({g:'koko'},0),grShow({g:'base'},0),grShow({g:'step'},1)];"
  +"window.__CHK=1;o.chk=[grShow({g:'step'},0),grShow({g:'wow'},0)];window.__CHK=0;"
  +"var S0=G.scene;o.st=[];[['ath_immig1',0],['ath_immig1',6],['rom_x_any',0],['lis_x_any',0],['nyc_x_any',0],['syd_immig1',0],['fr_hon_meet',0],['bkk_x_any',0],['hnd_sec',0],['lis_x_any',6]].forEach(function(x){G.scene={vid:x[0],d:{}};save.gr.b=x[1];o.st.push(grStage())});G.scene=S0;save.gr.b=0;"
  +"save.gr.lp=[];GR_AWAY=2;o.pr=[];for(var i=0;i<60;i++)o.pr.push(grow1222Praise());"
  +"G.scene.gsub=2;o.nag=grow1222Praise();o.nags=[];for(var j=0;j<30;j++)o.nags.push(grow1222Praise());G.scene.gsub=0;"
  +"GR_AWAY=null;save.gr.d='2000-01-01';o.away=[grow1222Praise(),grow1222Praise()];"
  +"var p=pick240;pick240=function(){};var S1=G.scene;G.scene={vid:'lon_x_any',d:{}};save.gr.bs=3;var T={opts:[]};G.phase='opts';feelPick(T,{k:'down',g:'base',y:'x'});o.quiet=T.rl;"
  +"save.gr.bs=3;T={opts:[]};G.phase='opts';feelPick(T,{k:'again',g:'base',y:'x'});o.again=[T.rl,save.gr.bs];"
  +"T={opts:[]};G.phase='opts';feelPick(T,{k:'x',g:'step',y:'x'});o.step=[T.rl,save.gr.bs];G.scene=S1;pick240=p;"
  +"return o})()"});
 out.santa=await scene('/tour/rovaniemi/index.html','rvn_santa1',3,{pick:'lulu'});
 out.bus=await scene('/tour/london/index.html','lon_x_ev_lulu_bus',2,{pick:'run',after:"G.scene.turns[4].npc"});
 out.ele=await scene('/tour/bangkok/index.html','bkk_x_pty_elephant',2,{pick:'guard',after:"(function(){var o={};o.last=G.scene.turns[G.scene.turns.length-1].npc;save.gr.lp=[];GR_AWAY=2;o.pr=[];for(var i=0;i<120;i++)o.pr.push(grow1222Praise());return o})()"});
 out.ret=await scene('/tour/index.html','hnd_return',3,{pick:'tell'});
 console.log(JSON.stringify(out));
})().catch(e=>{console.error(e&&e.stack||e);process.exit(1)});
