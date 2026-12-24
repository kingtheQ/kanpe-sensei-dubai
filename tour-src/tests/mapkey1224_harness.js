/* 2026-12-24(恒常テストの道具・ブラウザ不要): 地図の鍵と日の進み。
   使い方: node mapkey1224_harness.js <リポジトリの根> trip            → trip.js だけを動かして、記録の全パターンを最後まで遊び切れるか(詰まり探し)
           node mapkey1224_harness.js <リポジトリの根> page <都市…>    → 生成ページを動かして、地図の場所の見え方(open/lock/fin)を読む
   画面の見え方・声・マイクは見ない(画面は test_mapkey1224_ui.py) */
const fs=require('fs'),vm=require('vm');const ROOT=process.argv[2],WHAT=process.argv[3];
const PAGE={NBO:'tour',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
/* ---------- trip.js だけの小さなページ ---------- */
function mkEl(made){return function(tag){const o={tag,kids:[],l:{},style:{},className:'',textContent:'',gone:0,classList:{add(){},remove(){},toggle(){}},appendChild(c){o.kids.push(c);return c},insertBefore(c){return c},setAttribute(){},getAttribute(){return null},
 addEventListener(t,f){(o.l[t]=o.l[t]||[]).push(f)},removeEventListener(){},remove(){o.gone=1},focus(){},querySelector(){return null},getContext(){return new Proxy({},{get:(t,k)=>k in t?t[k]:()=>({}),set:(t,k,v)=>{t[k]=v;return true}})},
 click(){(o.l.click||[]).slice().forEach(f=>f({stopPropagation(){},preventDefault(){}}))}};made.push(o);return o}}
const SRC=fs.readFileSync(ROOT+'/tour-src/trip.js','utf8');
function bootTrip(ls){const LS=Object.assign({},ls),made=[],T=[];
 const localStorage={getItem:k=>k in LS?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]}};
 const el=mkEl(made);const document={createElement:el,createElementNS:(n,t)=>el(t),head:el('head'),body:el('body'),getElementById:()=>null,addEventListener(){},removeEventListener(){},querySelector:()=>null};
 const w={localStorage,document,setTimeout:f=>{T.push(f);return T.length},clearTimeout(){},setInterval:()=>0,clearInterval(){},Date,Math,JSON,Intl,Image:function(){},location:{pathname:'/tour/',href:''},console};
 w.window=w;vm.createContext(w);vm.runInContext(SRC,w);w.LS=LS;w.cards=[];
 const ov=()=>made.filter(e=>/^trip-ov|^sr-ov/.test(e.className)&&!e.gone);w.ov=ov;
 w.flush=n=>{for(let i=0;i<(n||60);i++){while(T.length){const f=T.shift();try{f()}catch(e){}}const o=ov();if(!o.length)return;const t=o[o.length-1];w.cards.push(t.kids.map(k=>k.textContent).filter(Boolean).join(' / ').slice(0,80));t.click()}};
 return w}
const T0=bootTrip({}).TRIP,all=g=>T0.GROUPS[g].map(r=>r[0]);
function rec(tk,td,ph,nl,seen,x){const s=Object.assign({v:1,trip:1,rev:187,tk,day:Math.max(1,td),td,ph,bun:1,r210:1,legs:T0.LEGS[tk].map((l,i)=>({i,fr:l[0],to:l[1],d:null,f:i<nl?1:0,l:i<nl?1:0})),days:[],cur:{led:[],pick:[]}},x||{});
 return {'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:tk}),'kanpe-trip-v1':JSON.stringify(s)}}
/* 開いて、行ける場所を1つずつ終えていき、出発の最後まで行けるか。行ける場所がなく、次の日への入口(dayGate)もなければ「詰まり」 */
function play(tk,code,w,o){o=o||{};
 const T=w.TRIP;T.setPage(PAGE[code]);T.enter(()=>{},PAGE[code]);w.flush();
 const ids=Object.keys(T.PLACEGRP).filter(i=>{const g=T.PLACEGRP[i];return g===T.DEP210[code]||T.REQ210[code].indexOf(g)>=0||(T.OPT1222[code]||[]).indexOf(g)>=0}).filter(i=>!/apt2$/.test(i));
 const sv=()=>JSON.parse(w.LS['kanpe-tour-save-v1']),order={};ids.forEach(i=>{const g=T.PLACEGRP[i];(order[g]=order[g]||[]).push(i)});
 const vid=i=>all(T.PLACEGRP[i])[order[T.PLACEGRP[i]].indexOf(i)],done=i=>!!sv().seen[vid(i)];
 const r={code,why:'',n:0,gates:0,open0:ids.filter(i=>!T.lockedPlace(i)),x0:Object.keys(T.XTRA214).filter(i=>T.XTRA214[i]===code&&!T.lockedPlace(i)),gate0:T.dayGate(),td0:T.state().td,ph0:T.state().ph,day0:T.state().day,relock:[]};
 const was={};
 for(;r.n<90;r.n++){
  const st=T.state();if(ids.filter(i=>T.PLACEGRP[i]===T.DEP210[code]).every(done))break;
  if(T.dayGate()){if(++r.gates>30){r.why='gate loop';break}T.dayGo(()=>{});w.flush();continue}
  const op=ids.filter(i=>!T.lockedPlace(i));
  if(!T.restToday())ids.forEach(i=>{const o2=op.indexOf(i)>=0;if(was[i]&&!o2)r.relock.push(i+'@'+st.td);if(o2)was[i]=1});   /* 開いた場所が、また鍵に戻らない(休養日は除く) */
  const c=op.filter(i=>!done(i));
  if(!c.length){r.why='stuck td='+st.td+' ph='+st.ph;break}
  const s=sv();s.seen[vid(c[0])]=1;w.LS['kanpe-tour-save-v1']=JSON.stringify(s);T.afterScene({vid:vid(c[0]),pl:{id:c[0]}},()=>{});w.flush()}
 r.td=T.state().td;r.day=T.state().day;return r}
const NL={NBO:2,DOH:3,RVN:5};
function tripOut(){
 const out={exh:{},x:{}};
 /* X1 oneworld: 表の日 1〜16 × 朝・昼・夜・待ち × 遊んだ所 × (ドーハは)前の都市の記録あり/なし */
 const PREV=[].concat(...['nbo_arr','nbo_market','nbo_safari','nbo_air','nbo_dep'].map(all));
 for(const code of ['NBO','DOH','RVN']){const A=T0.ARRGRP[code],req=T0.REQ210[code].slice(1).concat(T0.OPT1222[code]||[]),bad=[],rel=[];let n=0;
  const P=[['none',[]],['one',all(A).slice(0,1)],['arr-1',all(A).slice(0,-1)],['arr',all(A)],['arr+1',all(A).concat(all(req[0]).slice(0,1))],['town',all(A).concat(...req.map(all))]];
  for(let td=1;td<=16;td++)for(const ph of ['morning','day','night','wait'])for(const [nm,sn] of P)for(const pv of [0,1]){if(pv&&code!=='DOH')continue;
   const r=play('ow',code,bootTrip(rec('ow',td,ph,NL[code],sn.concat(pv?PREV:[]))));n++;const k=[td,ph,nm,pv].join('/');if(r.why)bad.push(k+' '+r.why);if(r.relock.length)rel.push(k+' '+r.relock.join(','))}
  out.exh[code]={n,bad,rel}}
 /* X2 はじめから: 券を買って、羽田→ナイロビ→ドーハ→ロヴァニエミの出発まで。1枚の並び(DAY)も見る */
 {const w=bootTrip({'kanpe-tour-save-v1':JSON.stringify({seen:{},ticket:null})}),T=w.TRIP,log=[];
  const S=v=>{const s=JSON.parse(w.LS['kanpe-tour-save-v1']);s.seen[v]=1;if(v==='ticket_ow')s.ticket='ow';w.LS['kanpe-tour-save-v1']=JSON.stringify(s);T.setPage('tour');T.afterScene({vid:v,pl:{id:'x'}},()=>{});w.flush()};
  T.setPage('tour');T.enter(()=>{},'tour');w.flush();S('ticket_ow');all('hnd_dep').map(v=>v==='hnd_checkin_ow'?v:v.replace('_star','_ow')).forEach(S);T.fly('nairobi');
  for(const [c,to] of [['NBO','doha'],['DOH','rovaniemi'],['RVN',null]]){const r=play('ow',c,w);log.push([c,r.why||'ok',r.td0,r.day0,r.td,r.day,r.relock]);if(r.why)break;if(to&&!T.fly(to)){log.push(['fly',to]);break}}
  out.natural={log,cards:w.cards}}
 /* X3 どの日・どの段階でナイロビから飛んでも、着いたドーハで詰まらない(夜の1枚・朝の1枚の前に世界マップから飛ぶ形) */
 {const bad=[];let n=0;for(let td=2;td<=6;td++)for(const ph of ['morning','day','night']){const w=bootTrip(rec('ow',td,ph,2,all('nbo_arr').concat(all('nbo_dep'))));w.TRIP.enter(()=>{},'x');w.made=0;
   const s=JSON.parse(w.LS['kanpe-trip-v1']);const w2=bootTrip(w.LS);w2.TRIP.sync();const f=w2.TRIP.fly('doha');const r=play('ow','DOH',bootTrip(w2.LS));n++;if(!f||r.why||r.day0<s.day)bad.push([td,ph,!!f,r.why,s.day,r.day0])}
  out.flight={n,bad}}
 /* X4 券だけある古い記録(旅の記録なし)を migrate で移した直後も詰まない */
 {const bad=[];let n=0;for(const tk of ['ow','star'])for(const at of ['nairobi','doha'])for(const sn of [[],all('nbo_arr'),PREV.slice(),all('doh_arr'),PREV.concat(all('doh_arr'))]){
   const seen=['ticket_'+tk].concat(all('hnd_dep'),sn),ls={'kanpe-tour-save-v1':JSON.stringify({seen:Object.fromEntries(seen.map(v=>[v,1])),ticket:tk}),'kanpe-world-v1':JSON.stringify({v:1,at,seen:{haneda:1},cleared:{haneda:1}})};
   const w=bootTrip(ls);w.TRIP.sync();const code=w.TRIP.here();const r=play(tk,code,w);n++;if(r.why&&!(tk==='star'&&/stuck/.test(r.why)&&w.TRIP.reqDone()))bad.push([tk,at,sn.length,code,r.why])}
  out.migrate={n,bad}}
 /* X5 時間だけたっても、表の日は動かない(アプリを開かない間に日付が変わっても、都市は閉じない) */
 {const bad=[];for(const [td,sn] of [[6,['doh_immig1']],[7,all('doh_arr')]]){const ls=rec('ow',td,'day',3,PREV.concat(sn));const a=bootTrip(ls),b=bootTrip(ls);b.__CLK210=9*864e5;b.Date=class extends Date{constructor(...x){if(x.length)super(...x);else super(Date.now()+9*864e5)}};
   for(const w of [a,b]){w.TRIP.setPage('doha');w.TRIP.enter(()=>{},'doha')}
   const f=w=>[w.TRIP.state().td,w.TRIP.state().ph,w.TRIP.state().day,Object.keys(w.TRIP.PLACEGRP).filter(i=>!w.TRIP.lockedPlace(i)).join()].join('|');if(f(a)!==f(b))bad.push([td,f(a),f(b)])}
  out.idle={bad}}
 /* X6 入口(dayGate): 休養日・到着を終えた6日目(ナイロビの記録なし)・ふだんの日 */
 {const g=(td,ph,sn,nl)=>{const w=bootTrip(rec('ow',td,ph,nl||3,sn));w.TRIP.setPage('doha');w.TRIP.sync();const o={gate:w.TRIP.dayGate(),lock:Object.keys(w.TRIP.XTRA214).filter(i=>w.TRIP.XTRA214[i]==='DOH'&&!w.TRIP.lockedPlace(i)),open:Object.keys(w.TRIP.PLACEGRP).filter(i=>/^(doh)_/.test(w.TRIP.PLACEGRP[i])&&!w.TRIP.lockedPlace(i))};
    w.TRIP.dayGo(()=>{});w.flush(1);o.card=w.cards.slice();const b=w.TRIP.state();o.mid=[b.td,b.ph];w.flush(1);const c=w.TRIP.state();o.after=[c.td,c.ph,c.day];o.cards=w.cards.slice();o.depOpen=!w.TRIP.lockedPlace('dcounter');o.townOpen=!w.TRIP.lockedPlace('csouq');return o};
  const D=all('doh_arr'),C=D.concat(all('doh_city'),all('doh_hotel_am'));
  out.x.rest=g(8,'day',PREV.concat(C));out.x.restNight=g(8,'night',PREV.concat(C));out.x.arr48=g(6,'day',D);out.x.arr34=g(6,'day',D.slice(0,3));out.x.town=g(7,'day',D.concat(all('doh_city').slice(0,2)));out.x.lostMorning=g(9,'morning',PREV.concat(C))}
 return out}
/* ---------- 生成ページ(地図の見え方) ---------- */
function stub(name){const f=function(){return stub(name+'()')};return new Proxy(f,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;
 if(k==='then'||k==='firstChild'||k==='lastChild'||k==='nextSibling')return undefined;if(k in t&&k!=='name')return t[k];return t[k]=stub(name+'.'+String(k))},set(t,k,v){t[k]=v;return true},apply(){return stub(name+'()')},construct(){return stub('new '+name)}})}
let FA='';const CACHE={},TAIL='requestAnimationFrame(frame);\n})();\n';
function bootPage(code,ls,chk){const file=ROOT+'/tour/'+(PAGE[code]==='tour'?'':PAGE[code]+'/')+'index.html';
 const S=CACHE[file+FA]=CACHE[file+FA]||[...fs.readFileSync(file,'utf8').replace(/var ARRFIN1224=\d;/,x=>FA===''?x:'var ARRFIN1224='+FA+';').matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map((m,i)=>new vm.Script(m[1].endsWith(TAIL)?m[1].slice(0,-TAIL.length)+'window.__EV1224=function(s){return eval(s)};'+TAIL:m[1],{filename:'s'+i}));
 const LS=Object.assign({},ls),localStorage={getItem:k=>Object.prototype.hasOwnProperty.call(LS,k)?LS[k]:null,setItem:(k,v)=>{LS[k]=String(v)},removeItem:k=>{delete LS[k]},key:i=>Object.keys(LS)[i]||null,get length(){return Object.keys(LS).length}};
 const doc=stub('document');doc.getElementById=id=>stub('#'+id);doc.querySelector=()=>stub('q');doc.querySelectorAll=()=>[];doc.readyState='complete';doc.fonts=undefined;
 const ctx={console:{log(){},warn(){},error(){},info(){}},localStorage,document:doc,navigator:{userAgent:'node',language:'ja'},location:{search:chk?'?check=1':'?pho=1',hash:'',href:'http://x/',pathname:'/'},
  setTimeout:()=>0,clearTimeout:()=>{},setInterval:()=>0,clearInterval:()=>{},requestAnimationFrame:()=>0,cancelAnimationFrame:()=>{},
  Intl,Date,Math,JSON,Object,Array,String,Number,Boolean,RegExp,Error,Promise,Map,Set,parseInt,parseFloat,isNaN,encodeURIComponent,decodeURIComponent,
  Storage:function(){},IDBFactory:function(){},indexedDB:stub('idb'),Image:function(){return stub('img')},Audio:function(){return stub('audio')},matchMedia:()=>({matches:false,addEventListener(){}}),innerWidth:390,innerHeight:844,devicePixelRatio:2,
  addEventListener(){},removeEventListener(){},getComputedStyle:()=>stub('cs'),fetch:()=>new Promise(()=>{}),performance:{now:()=>0},screen:{width:390,height:844}};
 ctx.Storage.prototype=Object.getPrototypeOf(localStorage);ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;vm.createContext(ctx);const errs=[];
 S.forEach((s,i)=>{try{s.runInContext(ctx,{timeout:20000})}catch(e){errs.push(i+': '+String(e&&e.message||e))}});ctx.__errs=errs;ctx.__LS=LS;return ctx}
function ymd(code){const o={};new Intl.DateTimeFormat('en-CA',{timeZone:T0.TZ210[code],year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date()).forEach(x=>o[x.type]=x.value);return o.year+'-'+o.month+'-'+o.day}
function look(code,ls,chk){const c=bootPage(code,ls,chk),O=c.OM198;try{O.setMode('arr')}catch(e){}try{O.showMap()}catch(e){}try{O.render(true)}catch(e){}
 const S=O.states(),o={errs:c.__errs,spots:O.st.spots.map((s,i)=>({id:s.id,k:O.kind3(s.id),g:T0.PLACEGRP[s.id]||'',x:T0.XTRA214[s.id]||'',done:S.a[i].done,glow:S.glow.indexOf(i)>=0,can:S.a[i].can})),gate:c.TRIP.dayGate(),world:JSON.parse(c.__LS['kanpe-world-v1']||'null')};return o}
function pageOut(code){
 const out={code,star:{},ow:{},misc:{}},A=T0.ARRGRP[code],DEP=T0.DEP210[code],REQ=T0.REQ210[code],arr=all(A),town=[].concat(...REQ.slice(1).concat(T0.OPT1222[code]||[]).map(all));
 const H=['ticket_star'].concat(all('hnd_dep')),nl=T0.LEGS.star.findIndex(l=>l[1]===code)+1,td=T0.groupTd?0:0;
 const stTd=T0.ROWS.star.filter(r=>r[5].indexOf(A)>=0)[0][0],now=Date.now();
 const star=(n,sn,c,t,ph)=>look(code,rec('star',t||stTd,ph||'day',n,H.concat(sn),c?{c:Object.assign({t0:now-36e5,n:0,ld:ymd(c.code),lp:now},c),dd:ymd(c.code)}:{}));
 const prev=nl>1?T0.LEGS.star[nl-1][0]:'HND',pc=PAGE[prev]?prev:(prev==='AKL'?'HNL':null),pn=prev==='AKL'?nl-2:nl-1;
 out.star.before=star(pn,[],pc?{code:pc}:null,pc?null:1);
 out.star.arrive=star(nl,[],{code});out.star.mid=star(nl,arr.slice(0,1),{code});out.star.arrived=star(nl,arr,{code});
 out.star.depday=star(nl,arr.concat(all(REQ[1])),{code,n:2,f:1,t0:now-50*36e5});
 if(nl<T0.LEGS.star.length-1&&PAGE[T0.LEGS.star[nl][1]])out.star.left=star(nl+1,arr.concat(town,all(DEP)),{code:T0.LEGS.star[nl][1]},stTd+1);
 const ow=(n,sn,t,ph)=>look(code,rec('ow',t,ph||'day',n,['ticket_ow'].concat(sn)));
 out.ow.before=ow(0,[],1);
 if(NL[code]){const a=T0.ROWS.ow.filter(r=>r[5].indexOf(A)>=0)[0][0],d=T0.ROWS.ow.filter(r=>r[5].indexOf(DEP)>=0)[0][0],tw=T0.ROWS.ow.filter(r=>r[5].indexOf(REQ[1])>=0)[0][0],n=NL[code];
  if(code!=='NBO'){out.ow.dayBefore=ow(code==='DOH'?2:3,[],a-1);out.ow.sameDayNotLanded=ow(code==='DOH'?2:3,[],a)}
  out.ow.early0=ow(n,[],1);out.ow.earlyArr=ow(n,arr,1);out.ow.earlyTown=ow(n,arr.concat(town),1);
  out.ow.arrive=ow(n,[],a);out.ow.arrDone=ow(n,arr,a);out.ow.town=ow(n,arr,tw);out.ow.dep=ow(n,arr.concat(town),d);out.ow.late=ow(n,[],d);
  const rest=T0.ROWS.ow.filter(r=>r[1]===code&&r[2]==='rest')[0];if(rest)out.ow.rest=ow(n,arr.concat(town),rest[0])}
 out.misc.none=look(code,{'kd_prefs_v1':'{"silent":1}'});out.misc.chk=look(code,{'chk1:kd_prefs_v1':'{"silent":1}'},1);
 /* 世界マップの「いま」: 別の都市にいる旅の途中で、このページを開いただけでは現在地は変わらない */
 if(pc&&nl>1){const ls=rec('star',stTd,'day',pn,H,{c:{code:pc,t0:now-36e5,n:0,ld:ymd(pc),lp:now},dd:ymd(pc)});const id=T0.AIRP[pc].id;ls['kanpe-world-v1']=JSON.stringify({v:1,at:id,seen:{haneda:1,[id]:1},cleared:{haneda:1}});out.misc.world={want:id,got:(look(code,ls).world||{}).at}}
 /* グレーにする範囲の切りかえ(onemap.js の ARRFIN1224)を 0 と 1 の両方で */
 if(code==='DOH')out.misc.fin=['0','1'].map(f=>{FA=f;const r=ow(NL[code],arr,6);FA='';return r.spots.filter(s=>s.k==='fin').map(s=>s.id)});
 /* 場所の名前・アイコン・場面(押したら始まるもの) */
 {const c=bootPage(code,{'kd_prefs_v1':'{"silent":1}'},1);out.places=JSON.parse(JSON.stringify(c.__EV1224("OM198.cfg.maps.map(function(m){return m.spots}).reduce(function(a,b){return a.concat(b)},[]).filter(function(s){return PBY[s.id]&&MODES[s.m]}).map(function(s){var p=PBY[s.id];return [s.id,p.name,p.ico||'',(p.v||[]).slice()]})")))}
 return out}
if(WHAT==='trip')console.log(JSON.stringify(tripOut()));else{const o={};process.argv.slice(4).forEach(c=>{o[c]=pageOut(c)});console.log(JSON.stringify(o))}
