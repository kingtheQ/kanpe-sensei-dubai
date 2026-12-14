/* タスク233(恒常テストの道具・ブラウザ不要): スター券で、羽田の出発から14都市を回って羽田に帰るまでを、1本の記録(localStorage)で通す。
   都市ごとに、その都市の生成ページを node の vm で開き直す(実機で都市のページを移るのと同じ)。DOM は何を聞かれても受け流す作り物(画面の見え方は見ない)。
   場面を遊んだことは「見た」の記録(kanpe-tour-save-v1 の seen)を足して表す。時計は window.__CLK210 でずらす(trip.js の now210 と同じ仕組み)。
   日の区切り(都市の真夜中)は、閉じている間に日付が変わったときと同じ静かな道(夜をアルバムへ→朝の1枚)で進める。
   trip.js の中の関数をいくつか外から呼ぶため、読み込む前に返す表へ __i233 を足す(ページのファイルは書き換えない)。
   使い方: node flow233_harness.js <リポジトリの根> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm');
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},
 set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
const ROOT=process.argv[2];
const PAGE={HND:'tour',NBO:'tour',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
const LS={};let CLK=0;
const localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
const EXPOSE='return {__i233:{stayClose:stayClose,stayMorning:stayMorning,stayDue:stayDue,openMorning:openMorning,closeNight:closeNight,morningInfo:morningInfo,gateShown:gateShown,lockedGroup:lockedGroup,stayRef:stayRef,S:S,seen:seen},KEY:KEY,AIRP:AIRP,';
function boot(code){
 const file=ROOT+'/tour/'+(PAGE[code]==='tour'?'':PAGE[code]+'/')+'index.html';
 const html=fs.readFileSync(file,'utf8');
 let scripts=[...html.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
 let hooked=0;scripts=scripts.map(s=>{if(s.indexOf('return {KEY:KEY,AIRP:AIRP,')>=0){hooked++;return s.replace('return {KEY:KEY,AIRP:AIRP,',EXPOSE)}return s});
 const doc=stub('document');doc.getElementById=id=>stub('#'+id);doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:'',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:()=>0,clearTimeout:()=>{},setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},
  matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,__CLK210:CLK,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
 vm.createContext(ctx);const errs=[];
 scripts.forEach((s,i)=>{try{vm.runInContext(s,ctx,{filename:'s'+i,timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});
 return {ctx,errs,hooked,T:ctx.TRIP,I:ctx.TRIP&&ctx.TRIP.__i233,OM:ctx.OM198};
}
function tour(){try{return JSON.parse(LS['kanpe-tour-save-v1']||'{}')}catch(e){return {}}}
function see(vids){const t=tour();t.seen=t.seen||{};vids.forEach(v=>t.seen[v]=1);LS['kanpe-tour-save-v1']=JSON.stringify(t)}
/* まとまりの場面を全部「見た」にする(場所ごとの選び場面は、最初の1つ) */
function playGroup(T,g){const G=T.GROUPS[g]||[];see(G.map(a=>a[0]));return G.length}
function setClk(P,ms){CLK=ms;P.ctx.__CLK210=ms}
function now(P){return Date.now()+CLK}
const out={steps:[],cities:[],errs:[],hooked:{}};
function step(city,name,o){out.steps.push(Object.assign({city,name},o))}
let P,T,I,fr;
/* 券を買った1日目の朝を開いたところ(glow224_harness.js と同じ記録の形) */
function startHnd(){
 for(const key in LS)delete LS[key];CLK=0;
 P=boot('HND');const legs=P.T.LEGS.star.map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:0,l:0}));
 LS['kanpe-tour-save-v1']=JSON.stringify({ticket:'star',seen:{}});
 LS['kanpe-trip-v1']=JSON.stringify({v:1,trip:1,rev:999,tk:'star',day:1,td:1,ph:'day',legs,days:[],cur:{led:[],pick:[]},bun:1});
 P=boot('HND');T=P.T;I=P.I}
function main(){
/* ---------- 羽田 1日目 ---------- */
startHnd();out.hooked.HND=P.hooked;if(P.errs.length)out.errs.push(['HND',P.errs]);
step('HND','start',{tk:I.S().tk,legs:I.S().legs.length,ex:T.exists(),lskeys:Object.keys(LS),td:I.S().td,ph:I.S().ph,day:I.S().day,pending:T.departPending(),canFlyNBO:T.canFly('nairobi')});
const hndN=playGroup(T,'hnd_dep');
/* 出発の場面を全部遊んだら、木の飛行機を拾った記録(keep.hnd1)も残る(228)。帰りの日の場面を載せるため */
{const t=tour();t.keep={hnd1:1};LS['kanpe-tour-save-v1']=JSON.stringify(t)}
step('HND','dep_done',{scenes:hndN,pending:T.departPending(),canFlyNBO:T.canFly('nairobi')});
fr=T.fly('nairobi');step('HND','fly',{ok:!!fr,here:T.here()});
/* ---------- 14都市 ---------- */
const order=T.LEGS.star.map(l=>l[1]).filter(c=>c!=='AKL');
for(let k=0;k<order.length;k++){
 const C=order[k];if(C==='HND')break;
 const NX=order[k+1];
 P=boot(C);out.hooked[C]=P.hooked;if(P.errs.length)out.errs.push([C,P.errs]);T=P.T;I=P.I;setClk(P,CLK);
 const A=T.ARRGRP[C],REQ=T.REQ210[C],DEP=T.DEP210[C],town=REQ.filter(g=>g!==A),X=Object.keys(T.XTRA214).filter(id=>T.XTRA214[id]===C);
 const placesOf=g=>Object.keys(T.PLACEGRP).filter(id=>T.PLACEGRP[id]===g);
 const nm=id=>{try{const p=P.OM&&P.OM.place(id);return (p&&p.name)||id}catch(e){return id}};
 const cityRec={code:C,arr:A,req:REQ.map(g=>({g,places:placesOf(g).map(id=>[id,nm(id)]),scenes:(T.GROUPS[g]||[]).length})),dep:{g:DEP,places:placesOf(DEP).map(id=>[id,nm(id)])},xtra:X.map(id=>[id,nm(id)])};
 out.cities.push(cityRec);
 let s=I.S();
 /* 着いた朝の1枚(着いた日)を開く */
 if(s.ph==='morning'){if(I.morningInfo())I.openMorning();else I.stayMorning()}
 s=I.S();
 const lk=g=>I.lockedGroup(g),lp=id=>T.lockedPlace(id);
 step(C,'landed',{here:T.here(),stayOn:T.stayOn(),ph:s.ph,n:s.c&&s.c.n,arrOpen:!lk(A),townLocked:town.every(lk),xtraLocked:X.every(lp),depLocked:lk(DEP),canDepart:T.canDepart(),canFlyNext:NX?T.canFly(T.AIRP[NX==='SYD'?'SYD':NX].id):null});
 /* 到着の手続き */
 playGroup(T,A);
 step(C,'arr_done',{townOpen:town.every(g=>!lk(g)),xtraOpen:X.every(id=>!lp(id)),depLocked:town.length?lk(DEP):null,canDepart:T.canDepart()});
 /* 街の必須 */
 town.forEach(g=>playGroup(T,g));
 const t0=I.S().c.t0;
 const ref=I.stayRef();
 step(C,'req_done',{reqDone:T.reqDone(),gateOpen:!lk(DEP),canDepart:T.canDepart(),depWait:T.depWait(),refKind:ref&&ref.kind,gateLine:!!T.gateRefusal()});
 /* 24時間の1分前(日付が変わっていたら、静かな道で次の日へ) */
 setClk(P,t0+864e5-6e4-Date.now());
 let rolled=0;if(I.stayDue()){I.stayClose(T.state().nph||{s:'raw',k:'face',f:0});I.stayMorning();rolled++;const c=I.S().c;if(c.n===1&&!c.ans){c.ans='stay';T.save()}}
 step(C,'h23m59',{n:I.S().c.n,f:!!I.S().c.f,rolled,canDepart:T.canDepart(),depWait:T.depWait()});
 /* 24時間を過ぎた */
 setClk(P,t0+864e5+6e4-Date.now());
 if(I.stayDue()){I.stayClose({s:'raw',k:'face',f:0});I.stayMorning();rolled++}
 step(C,'h24',{n:I.S().c.n,f:!!I.S().c.f,rolled,canDepart:T.canDepart(),gateOpen:!lk(DEP)});
 /* 出発の場面 */
 const dn=playGroup(T,DEP);
 const nid=T.AIRP[NX].id;
 const can=T.canFly(nid);fr=can?T.fly(nid):null;
 step(C,'fly',{depScenes:dn,canFly:can,ok:!!fr,here:T.here(),to:NX});
 if(!fr)break;
}
/* ---------- 羽田に帰る(28日目) ---------- */
P=boot('HND');T=P.T;I=P.I;setClk(P,CLK);
{const s=I.S();step('HND','home',{here:T.here(),ph:s.ph,td:s.td,legsAll:s.legs.every(l=>l.l===1),retTd:T.groupTd('hnd_ret'),days:s.days.length,stays:s.days.filter(d=>d.c).map(d=>d.c+d.n).join(' ')})}
/* 帰りの夜 → 28日目の羽田(木の飛行機を返す)の朝 → その日を遊ぶ → 夜 → エンディングの入口 */
I.closeNight();const m28=I.morningInfo();if(m28)I.openMorning();
{const s=I.S();step('HND','ret_day',{morning:!!m28,td:s.td,ph:s.ph,retToday:T.retToday(),retOpen:!I.lockedGroup('hnd_ret')})}
playGroup(T,'hnd_ret');T.nightInfo();I.closeNight();
{const s=I.S(),h=T.homeInfo();step('HND','ending_gate',{td:s.td,ph:s.ph,home:h&&h.en,morningAgain:!!I.morningInfo()})}
/* 2日目の朝の決まり(最大2日): どの都市も、到着の手続きだけ終えて2回日を越すと出発の日になり、必須が残っていても飛べる */
out.max2=[];
for(let k=0;k<order.length;k++){
 const C=order[k];if(C==='HND')break;const NX=order[k+1];
 /* その都市に着いた直後の記録を作る: 前の区間まで飛んだ・それまでの場面は全部見た */
 startHnd();
 playGroup(T,'hnd_dep');let okk=!!T.fly('nairobi');
 for(let j=0;j<k&&okk;j++){const Cj=order[j];P=boot(Cj);T=P.T;I=P.I;setClk(P,CLK);if(I.S().ph==='morning'){if(I.morningInfo())I.openMorning();else I.stayMorning()}
  [...T.REQ210[Cj],T.DEP210[Cj]].forEach(g=>playGroup(T,g));const c=I.S().c;c.f=1;T.save();okk=!!T.fly(T.AIRP[order[j+1]].id)}
 P=boot(C);T=P.T;I=P.I;setClk(P,CLK);if(I.S().ph==='morning'){if(I.morningInfo())I.openMorning();else I.stayMorning()}
 const A=T.ARRGRP[C],DEP=T.DEP210[C],town=T.REQ210[C].filter(g=>g!==A);
 playGroup(T,A);if(T.pend230)T.pend230();const t0=I.S().c.t0;   /* 232: 230 のナイロビは到着の手続きを終えた場面のあとに時計が始まる(実際のプレイと同じく、ここで pend230 を呼ぶ) */const r={city:C,reached:okk&&T.here()===C};
 /* 1回目の真夜中 → 次の日(滞在を選ぶ) */
 setClk(P,t0+30*3600e3-Date.now());
 if(I.stayDue()){I.stayClose({s:'raw',k:'face',f:0});I.stayMorning();const c=I.S().c;if(c.n===1&&!c.ans){c.ans='stay';T.save()}}
 r.n1=I.S().c.n;r.f1=!!I.S().c.f;r.can1=T.canDepart();
 /* 2回目の真夜中 → 出発の日 */
 setClk(P,t0+54*3600e3-Date.now());
 if(I.stayDue()){I.stayClose({s:'raw',k:'face',f:0});I.stayMorning()}
 const lk=g=>I.lockedGroup(g);
 r.n2=I.S().c.n;r.f2=!!I.S().c.f;r.reqDone=T.reqDone();r.townLocked=town.every(lk);r.depOpen=!lk(DEP);r.can2=T.canDepart();
 /* 3回目の真夜中: これ以上は日が進まない(出発の日のまま) */
 setClk(P,t0+78*3600e3-Date.now());r.due3=I.stayDue();
 playGroup(T,DEP);r.canFly=T.canFly(T.AIRP[NX].id);
 out.max2.push(r);
}
}
try{main()}catch(e){out.fatal=String(e&&e.stack||e).slice(0,600)}
console.log(JSON.stringify(out));
