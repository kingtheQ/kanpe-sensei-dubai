/* 2026-12-25(恒常テストの道具・ブラウザ不要): 空港の店・駅の丸(*apt1)を到着側へ寄せた7都市。生成ページを作り物の DOM で動かし、途中の記録ごとに、地図の見え方・押したあと・道の形を読む。
   作り物の DOM と、記録の作り方・開き方は hotel1225_harness.js の前半をそのまま使う。
   使い方: node apt7_1225_harness.js <リポジトリの根> <都市コード> <丸の id> → 標準出力に JSON */
Math.random=()=>.37;   /* 場面のくじ引き(アテネ・ローマ)を毎回同じに */
const F0=require('fs'),P0=require('path');
let SRC0=F0.readFileSync(P0.join(__dirname,'hotel1225_harness.js'),'utf8');
function cut(a,b){if(SRC0.split(a).length!==2)throw new Error('hotel1225_harness.js の形が変わった: '+a);SRC0=SRC0.replace(a,()=>b)}
cut("LON:'london'}","LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SIN:'singapore'}");
cut("MENU=JSON.parse(nev('JSON.stringify(HOTEL1225.data)')),HID=Object.keys(MENU.h)[0],ROWS=MENU.h[HID],IN=ROWS.filter(r=>r[1]!==HID)[0][1];","HID='',IN='';");
/* 道の形は onemap.js の式(smooth・segPts)をそのまま使う */
const OMJ=F0.readFileSync(P0.join(__dirname,'..','onemap.js'),'utf8'),Q0=OMJ.indexOf(' function smooth(pts){'),Q1=OMJ.indexOf('/* ---------- タスク239');if(Q0<0||Q1<Q0)throw new Error('onemap.js の形が変わった');
global.ROAD=new Function('IW','IH',OMJ.slice(Q0,Q1)+';return {smooth:smooth,segPts:segPts}')(920,1610);
const ID=process.argv[4];
(0,eval)('(function(require,process,console,ID){'+SRC0.slice(0,SRC0.indexOf('const own=ROWS.filter'))+';\n('+main.toString()+')(open,rec,all,A,J,H,nev,CLICKERR,ID)})')(require,process,console,ID);
function main(open,rec,all,A,J,H,nev,CLICKERR,ID){
 const arr=all(A),V=JSON.parse(nev('JSON.stringify(PBY["'+ID+'"].v)')),out={v:V,name:nev('PBY["'+ID+'"].name'),rec:{},play:{}};
 const trip=w=>w.trip().replace(/"lp":\d+/,'');
 const cases=[['before',[],{}],['mid',arr.slice(0,1),{}],['arr0',arr,{}],['arr1',arr.concat(V.slice(0,1)),{}],['arrall',arr.concat(V),{}],['depday',arr,{n:2,f:1,t0:Date.now()-50*H}]];
 for(const tk of ['star','ow'])for(const [nm,sn,c] of cases){const ls=rec(tk,sn,c);if(!ls)continue;const w=open(ls),s0=w.seen(),t0=trip(w),m=w.look(),o={spots:m.spots,n:m.n,err:m.err,errs:w.r.errs.slice(0,3),pick:w.pick(ID)};
  const s=m.spots.filter(x=>x.id===ID)[0],a=w.tap(ID);o.tap=s.lock?{view:a.view,phase:a.phase}:{view:a.view,vid:a.vid,pl:a.pl};
  o.same=trip(w)===t0&&w.seen()===s0;out.rec[tk+':'+nm]=o;
  if(!s.lock&&nm==='arr0'){w.ev('stopSay()');const e=w.fin(),k=JSON.parse(w.seen()),b=JSON.parse(s0);out.play[tk]={view:e.view,pos:w.look().pos,add:Object.keys(k).filter(x=>(k[x]||0)!==(b[x]||0))}}}
 {const tk=rec('star',arr,{})?'star':'ow',w=open(rec(tk,arr,{}));w.look();const O=w.O,ids=O.st.spots.map(s=>s.id);out.spots=O.st.spots.map(s=>({id:s.id,m:s.m,X:s.X,Y:s.Y}));
  out.edges=O.edges().map(e=>{const a=O.st.spots[O.idx(e.a)],b=O.st.spots[O.idx(e.b)];return Object.assign({d:ROAD.smooth(ROAD.segPts(a,b,e.w,e.ride,e.via))},e)});
  out.legs={};ids.forEach(b=>{if(b!==ID)out.legs[b]=[O.legs(ID,b),O.legs(b,ID)]})}
 out.modes=JSON.parse(nev('JSON.stringify(Object.keys(MODES).map(function(m){return [m,MODES[m].p.length,MODES[m].p.reduce(function(a,p){return a+(p.v||[]).length},0)]}))'));
 out.click=CLICKERR.slice(0,4);console.log(J(out))}
