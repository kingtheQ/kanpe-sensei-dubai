/* 2026-12-25(恒常テストの道具・ブラウザ不要): ドーハの空港の到着ホール(hall1225.js)。生成ページを作り物の DOM で動かし、途中の記録ごとに、地図の見え方・▶の行・始まる場面・記録を読む。
   作り物の DOM と、記録の作り方・開き方は hotel1225_harness.js の前半をそのまま使う。
   使い方: node dohhall1225_harness.js <リポジトリの根> → 標準出力に JSON */
const F0=require('fs'),P0=require('path');process.argv[3]='DOH';
const SRC0=F0.readFileSync(P0.join(__dirname,'hotel1225_harness.js'),'utf8'),CUT='const own=ROWS.filter';if(SRC0.split(CUT).length!==2)throw new Error('hotel1225_harness.js の形が変わった');
/* 道の形は onemap.js の式(smooth・segPts)をそのまま使う */
const OMJ=F0.readFileSync(P0.join(__dirname,'..','onemap.js'),'utf8'),Q0=OMJ.indexOf(' function smooth(pts){'),Q1=OMJ.indexOf('/* ---------- タスク239');if(Q0<0||Q1<Q0)throw new Error('onemap.js の形が変わった');
global.ROAD=new Function('IW','IH',OMJ.slice(Q0,Q1)+';return {smooth:smooth,segPts:segPts}')(920,1610);
(0,eval)('(function(require,process,console){'+SRC0.slice(0,SRC0.indexOf(CUT))+';\n('+main.toString()+')(open,rec,all,A,DEP,REQ,T0,J,H,nev,CLICKERR)})')(require,process,console);
function main(open,rec,all,A,DEP,REQ,T0,J,H,nev,CLICKERR){
 const ID='dohapt1',arr=all(A),V=JSON.parse(nev('JSON.stringify(PBY.dohapt1.v)')),K=V[0],S=V[1],M=V[2],out={v:V,hall:JSON.parse(nev('JSON.stringify(HALL1225.data)')),rec:{},play:{},rows:[]};
 const look=w=>{const m=w.look(),s=m.spots.filter(x=>x.id===ID)[0];return {s,pos:m.pos,n:m.n,err:m.err,other:m.spots.filter(x=>x.id!==ID).map(x=>[x.id,x.k,x.done,x.glow])}};
 const menu=w=>w.panel().map((b,i)=>({t:(b.children[1]||{}).textContent||'',ok:b.children.length>2&&b.children[2].textContent==='✓',sel:/\bsel\b/.test(b.className),map:/map244/.test(b.className)}));
 const save=w=>JSON.parse(w.seen()),trip=w=>w.trip().replace(/"lp":\d+/,'');
 /* 1. 途中の記録: 到着の前・途中・後・出発の日 × ホールの場面の済み方 */
 const HC={none:[],karak:[K],sim:[S],metro:[M],two:[K,M],three:[K,S,M],three2:[K,S,M,V[3]],all:V.slice()};
 const cases=[['before',[],{}],['mid',arr.slice(0,1),{}],['depday',arr,{n:2,f:1,t0:Date.now()-50*H}]].concat(Object.keys(HC).map(k=>['arr:'+k,arr.concat(HC[k]),{}]));
 for(const tk of ['star','ow'])for(const [nm,sn,c] of cases){const ls=rec(tk,sn,c);if(!ls)continue;const w=open(ls),s0=w.seen(),t0=trip(w),o={map:look(w),errs:w.r.errs.slice(0,3),pick:w.pick(ID)};
  if(!o.map.s.lock){o.tap=w.tap(ID);o.menu=menu(w)}else{const a=w.tap(ID);o.tap={view:a.view,phase:a.phase}}
  o.same=w.seen()===s0&&trip(w)===t0;out.rec[tk+':'+nm]=o;
  /* 2. 行ごとに始まる場面。終わったら地図へ戻り、増える記録はその場面だけ */
  if(!o.map.s.lock&&tk==='star')for(let i=0;i<3;i++){const q=open(ls),b=save(q),d0=JSON.parse(q.trip()).day;q.look();q.tap(ID);q.panel()[i].click();const st=q.st();q.ev('stopSay()');const e=q.fin(),a=save(q);
   out.rows.push({nm,i,vid:st.vid,pl:st.pl,at:st.at,end:e.view,pos:look(q).pos,add:Object.keys(a).filter(k=>(a[k]||0)!==(b[k]||0)),day:JSON.parse(q.trip()).day===d0,look:look(q).other})}}
 /* 3. ▶のまま押していく: 前(地図で押すと pickV の場面が始まる)と同じ順番。2周ぶん */
 for(const tk of ['star','ow']){const w=open(rec(tk,arr,{})),L=[];for(let i=0;i<V.length*2;i++){w.look();const want=w.pick(ID);w.tap(ID);const b=w.panel().filter(x=>/\bsel\b/.test(x.className))[0];b.click();const v=w.st().vid;w.ev('stopSay()');w.fin();L.push([want,v])}
  out.play[tk]={L,n:look(w).n,errs:w.r.errs.slice(0,3)}}
 /* 4. 「マップに もどる」・場面の途中で戻る */
 {const w=open(rec('star',arr,{}));w.look();w.tap(ID);const b=w.panel();b[b.length-1].click();out.back={st:w.st(),pos:look(w).pos,seen:Object.keys(save(w)).filter(k=>V.indexOf(k)>=0)}}
 /* 5. チェックモード */
 {const w=open({'chk1:kd_prefs_v1':'{"silent":1}'},{chk:1});w.look();out.chk={st:w.tap(ID),menu:menu(w)}}
 /* 6. 道すじと数 */
 {const w=open(rec('star',arr,{}));w.look();const O=w.O,ids=O.st.spots.map(s=>s.id);out.spots=O.st.spots.map(s=>({id:s.id,m:s.m,X:s.X,Y:s.Y}));out.edges=O.edges().map(e=>{const a=O.st.spots[O.idx(e.a)],b=O.st.spots[O.idx(e.b)];return Object.assign({d:ROAD.smooth(ROAD.segPts(a,b,e.w,e.ride,e.via))},e)});out.legs={};ids.forEach(a=>{out.legs[a]={};ids.forEach(b=>{if(a!==b)out.legs[a][b]=O.legs(a,b)})})}
 out.count=JSON.parse(nev('JSON.stringify({modes:Object.keys(MODES).map(function(m){return [m,MODES[m].p.length,MODES[m].p.reduce(function(a,p){return a+(p.v||[]).length},0)]}),dlg:Object.keys(DLG).filter(function(k){return /^doh_/.test(k)}).length,hall:PBY.dohapt1.v.length,name:PBY.dohapt1.name,ico:PBY.dohapt1.ico,x:TRIP.XTRA214.dohapt1,g:TRIP.PLACEGRP.dohapt1||""})'));
 out.click=CLICKERR.slice(0,4);
 console.log(J(out))}
