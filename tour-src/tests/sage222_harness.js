/* タスク222(恒常テストの道具・ブラウザ不要): 生成ページ tour/index.html の script を node の vm でそのまま動かし、
   賢者が話すときに「どの声で鳴ったか(Azure の声名 / 端末の読み上げ)」と「2つの声が同時に鳴っていないか」を記録する。
   本物の say() / sayVoiced() / AZV をそのまま通す。差しかえるのは外側だけ:
     - AZV.enabled (Azure が使える) / AZV.get (声を作る。かかる時間・失敗を場面ごとに決める) / AZV.play (再生。作り物の時計で鳴り終わる)
     - speechSynthesis(端末の読み上げ。speak / cancel を記録)
   鳴っている声を「Azure の音」「端末の読み上げ」の2本の線で持ち、2本が同時に鳴った瞬間を重なりとして記録する。
   時計は作り物(setTimeout を仮想の時刻で順に進める。Promise の後始末は1つ進めるごとに流す)。画面の見え方は見ない。
   使い方: node sage222_harness.js <リポジトリの根> → 標準出力の最後の行に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const flush=()=>new Promise(r=>setImmediate(r));
function boot(file,opt){
 opt=opt||{};const html=fs.readFileSync(file,'utf8');
 const scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 const TAIL='requestAnimationFrame(frame);\n})();\n';let hooked=0;
 scripts.forEach((x,i)=>{if(x.endsWith(TAIL)){scripts[i]=x.slice(0,-TAIL.length)+'window.__T222={ev:function(s){return eval(s)}};'+TAIL;hooked++}});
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
 if(!hooked||!ctx.__T222)errs.push('hook: ゲーム本体の終わりが見つからない');
 const ev=ctx.__T222?ctx.__T222.ev:(()=>undefined);
 /* ---- Azure の外側を作り物に。plan(text) が {ms:作るのにかかる時間, fail:true} を返す ---- */
 const A=ev('AZV');let plan=()=>({ms:600});
 if(A){
  A.enabled=()=>true;A.warm=()=>{};
  const g=function(vo,text,rate){const p=plan(text,vo)||{};L.log.push({get:text,v:vo.v,at:now});
   return new Promise((res,rej)=>{st(()=>{if(p.fail)rej('synth_fail');else res({url:'az|'+vo.v+'|'+text,src:'live'})},p.ms||600)})};
  if(typeof A.get0==='function')A.get0=g;else A.get=g;
  if(A.pend)A.pend={};   /* 2026-12-21: はじめから(券を買う前)は DAY 1 の1枚を待たずに、ページを開いたときに賢者が始まる。そのとき本物の get0 で作りかけた行を捨てる */   /* 変更前のページ(get0 が無い)でも同じ条件で比べられるように */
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
const SAVE='kanpe-tour-save-v1';
async function rev(name,planF,extra){
 const B=boot(ROOT+'/tour/index.html');const c=B.ev;if(planF)B.setPlan(planF);
 let err=null;
 try{c('revStart')()}catch(e){err=String(e&&e.message||e)}
 await B.run(120000);
 if(extra)await extra(B,c);
 out[name]={err,errs:B.errs.slice(0,5),said:B.L.said,over:B.L.over,gets:B.L.log,phase:c('G.phase'),lines:c('REVLINES'),sageVoice:c("AZV_MAP.sp.sage"),trace:c('AZV.trace').slice(-40)};
 return B}
(async()=>{
 /* R1 ふつう: Azure がすぐ作れる */
 await rev('normal',()=>({ms:600}));
 /* R2 最初の1行だけ 7 秒かかる(以前は 4.5 秒で端末の声に切り替わっていた) */
 await rev('slowFirst',t=>/If they do not understand/.test(t)?{ms:7000}:{ms:600});
 /* R3 3行目だけ作れない(失敗) */
 await rev('failThird',t=>/What matters/.test(t)?{fail:true,ms:300}:{ms:600});
 /* R4 2行目・3行目が作れない(2回続けて失敗 → 60秒 Azure を休む。そのあいだの行も端末の声にしない) */
 await rev('failTwice',t=>/Enjoy every|What matters/.test(t)?{fail:true,ms:300}:{ms:600});
 /* R5 とても遅い(25秒。待ちきれず、あとから声が届く) */
 await rev('verySlow',t=>/Enjoy every/.test(t)?{ms:25000}:{ms:600});
 /* R6 Azure が使えない(オフライン等) */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;B.A.enabled=()=>false;c('revStart')();await B.run(120000);
  out.offline={errs:B.errs.slice(0,5),said:B.L.said,over:B.L.over,phase:c('G.phase'),lines:c('REVLINES')}}
 /* O1 重なり: 端末の読み上げ(お手本)が鳴っている最中に賢者の行が始まる / 賢者の声が鳴っている最中にルルの行(端末の声に落ちる)が始まる */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;
  c("sayD('Where do we start?',.9,1,null)");await B.run(200);
  c("say('Good. One ticket can take you to many countries.',.95,.8,null,'sage')");await B.run(1000);
  const mid=!!B.L.az;
  B.A.enabled=()=>true;B.setPlan(t=>/Which ticket/.test(t)?{fail:true,ms:100}:{ms:600});
  c("say('Which ticket, King?',.95,1.35,null,'lulu')");await B.run(8000);
  out.overlap={errs:B.errs.slice(0,5),said:B.L.said,over:B.L.over,sageWasPlaying:mid}}
 /* D1 夢の賢者(dream_1。絵の話者IDは dream)・水晶の一言・広間の呼びかけ・sage_1〜3 の相手の台詞 */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;
  const r={};
  c("G.scene={id:'dream',vid:'dream_1',pl:{id:'dream'},d:{who:'Sage',sp:'dream'},turns:[],words:[],pitch:.8,lastSp:'dream'}");
  c("sayNpc('Never mind. It is only a dream.',.9,.8,null)");await B.run(5000);
  r.dreamWho=c("AZV.who('x',.8,'npc')");r.dreamVoice=c("(AZV.voiceOf('dream')||{}).v");
  c("say('This hall remembers voices.',.9,.8,null,'sage')");await B.run(5000);
  r.said=B.L.said.slice();
  /* sage_1〜3: 場面を開いて、相手の最初の台詞まで進める(プレイヤーの番では止まる) */
  r.scenes={};
  for(const v of ['sage_1','sage_2','sage_3']){const n0=B.L.said.length;let e=null;try{c("startVid(PBY.sage,'"+v+"','hub')")}catch(x){e=String(x&&x.message||x)}await B.run(800);B.press('GO！');await B.run(15000,()=>B.L.said.length>n0);
   r.scenes[v]={err:e,said:B.L.said.slice(n0),first:(c('DLG')[v].lines[0]||{}).n,lastSp:c('G.scene.lastSp')}}
  /* 広間の呼びかけ(券を持っているときの広間) */
  {const n0=B.L.said.length;c("save.ticket=save.ticket||'star'");try{c("enterHub(PBY.sage)")}catch(x){r.hubErr=String(x&&x.message||x)}await B.run(8000);r.hub=B.L.said.slice(n0)}
  r.errs=B.errs.slice(0,5);r.over=B.L.over;out.who=r}
 /* N1 賢者以外は今までどおり(ルルの行で Azure が失敗したら端末の読み上げに戻る) */
 {const B=boot(ROOT+'/tour/index.html');const c=B.ev;B.setPlan(()=>({fail:true,ms:100}));
  c("say('Which ticket, King?',.95,1.35,null,'lulu')");await B.run(8000);out.lulu={said:B.L.said,errs:B.errs.slice(0,5)}}
 /* P 全ページ: 賢者の声の対応表と、夢の賢者の寄せ先 */
 out.pages={};
 for(const d of ['','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok','ending']){
  const f=ROOT+'/tour/'+(d?d+'/':'')+'index.html';if(!fs.existsSync(f))continue;
  const B=boot(f);const c=B.ev;let r={errs:B.errs.slice(0,5)};
  try{r.sage=c("AZV_MAP.sp.sage");r.dream=c("(AZV.voiceOf('dream')||{}).v");r.dreamWho=c("AZV.who('x',.8,'dream')");r.hasDream=c("typeof dreamStart==='function'")}catch(e){r.err=String(e&&e.message||e)}
  out.pages[d||'nairobi']=r}
 console.log(JSON.stringify(out));
})().catch(e=>{console.error(e&&e.stack||e);process.exit(1)});
