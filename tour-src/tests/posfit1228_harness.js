/* 2026-12-28(恒常テスト・ブラウザ不要): 話し相手・先生・歩いて来る人の足もとと、立つ場所を書き出す(test_posfit1228.py が読む)。
   起動と drawImage の記録は size237_harness.js と同じもの(その前半を読んで使う)。使い方: node posfit1228_harness.js <リポジトリの根> <出力.json> */
const PF=require('path'),FS=require('fs');
const SRC=FS.readFileSync(PF.join(__dirname,'size237_harness.js'),'utf8');const boot=new Function('require','process',SRC.slice(0,SRC.indexOf('const PAGES='))+';return boot')(require,process);
const ROOT=process.argv[2],PG=['nbo','doha','rovaniemi','athens','rome','zurich','frankfurt','london','lisbon','newyork','honolulu','sydney','singapore','bangkok'],out={};
for(const pg of PG){const B=boot(PF.join(ROOT,'tour',pg==='nbo'?'':pg,'index.html')),c=B.ev;B.run(600);
 const o=out[pg]={errs:B.errs.slice(0,3),sc:{},wk:[],tab:null};
 o.tab=JSON.parse(c("JSON.stringify({fl:ARTFLOOR1228,wk:ARTWK1228,at:Object.keys(ART1228AT),noart:Object.keys(ART1228AT).filter(function(k){return !ART[k]})})"));
 o.nobg=JSON.parse(c("JSON.stringify(Object.keys(DLG).filter(function(v){var i=null;try{i=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null})}catch(e){}return !(i&&ART[i])}))"));
 /* 本編: 床の表・立ち位置の表がある背景と、教室の場面。じっさいに描いた絵の位置 */
 const vids=c("(function(){var r=[];Object.keys(DLG).forEach(function(v){var id=null;try{id=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null})}catch(e){}var f=id&&ART[id];if(!f)return;if(ARTFLOOR1228[f.bg]||ART1228AT[id]||/_sch_[fm]\\d\\d$/.test(v)||id==='cabinseat'||(typeof BGUNIQ0102!=='undefined'&&BGUNIQ0102[v]))r.push(v)});return r})()");
 for(const v of Array.from(vids)){try{
  c("(function(v){var pl=null;for(var k in PBY){if(PBY[k].v&&PBY[k].v.indexOf(v)>=0){pl=PBY[k];break}}if(!pl)for(var k2 in PBY){if(PBY[k2].v&&PBY[k2].v.length){pl=PBY[k2];break}}G.evCont=null;startVid(pl,v,'ev')})("+JSON.stringify(v)+")");
  B.run(200);c("G.scene.artT0=-100");B.run(400);B.rec.dr=[];B.rec.on=true;
  c("t=100;(function(){var S0=G.scene;if(!S0)return;var an0=S0.anim,A0=an0&&ANIM[an0.n];spX=0;if(A0&&A0.tick)A0.tick(0,S0);ARTframe(S0,A0,.0167)})()");B.rec.on=false;
  const g=JSON.parse(c("(function(){var id=artIdFor(G.scene),cf=ART[id]||{},D=cf.dep,ns=(D?D.npcS:cf.npcS)||{},pt=[];for(var k in ns){var q=ns[k];if(typeof q==='string')pt.push(q);else if(q&&q.n)pt.push(q.n)}((D&&D.people)||[]).forEach(function(q){if(q.spk)pt.push(q.n)});return JSON.stringify({id:id,bg:cf.bg,clerk:D&&D.clerk?1:0,pt:pt,spk:artSpKey(),walk:G.scene.d&&G.scene.d.wk1222?1:0})})()"));
  g.dr=B.rec.dr.map(r=>[String(r[0]).replace(/^.*\/art\//,''),r[7],r[8],r[9],r[10]]);o.sc[v]=g}catch(e){o.sc[v]={err:String(e&&e.message||e).slice(0,120)};B.rec.on=false}}
 /* 歩いて来る知らない人・友達: 立たせられる絵ぜんぶで、止まる場所の計算 */
 o.wk=JSON.parse(c("(function(){var U={};Object.keys(DLG).forEach(function(v){try{U[artIdFor({vid:v,d:DLG[v],hub:null,ctx:null})]=1}catch(e){}});var R=[],W=WK1222._D().w.map(function(w){return w.k});Object.keys(ART).forEach(function(id){var c=ART[id];if(!c||!WK1222.ok(c)||/^(sch_|frx_|mr_)/.test(id))return;var g=WK1222.geom(c);W.forEach(function(w){var P=WK1222.plan(c,{k:'walk',who:w});R.push([id,c.bg,w,P.xs,P.by,P.W,g.kx,g.lx,g.by,g.kw,g.back,ARTNOWK1228[c.bg]?1:0,U[id]?((c.dep&&c.dep.people)||[]).filter(function(q){return typeof q.x==='number'}).map(function(q){return (q.n||'')+'@'+q.x+'@'+(q.by||0)}).join(' '):''])});var F=WK1222.plan(c,{k:'fr',hd:140,w:220,h:300});R.push([id,c.bg,'fr',F.xs,F.by,F.W,g.kx,g.lx,g.by,g.kw,g.back,ARTNOWK1228[c.bg]?1:0,U[id]?((c.dep&&c.dep.people)||[]).filter(function(q){return typeof q.x==='number'}).map(function(q){return (q.n||'')+'@'+q.x+'@'+(q.by||0)}).join(' '):''])});return JSON.stringify(R)})()"));
}
FS.writeFileSync(process.argv[3],JSON.stringify(out));
