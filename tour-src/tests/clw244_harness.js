/* タスク244(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、
   「紫で聞き返された単語」を、次の自分の番・次の発音の場面で、発音記号つきで出すかを読む。
   起動は exit239_harness.js と同じ(作り物の DOM)。舞台(#sceneView .stage)と、そこに足す札だけは、中身を読める小さな作り物にする。
   使い方: node clw244_harness.js <ページの index.html> <場所1> <場所2> <場所3> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'exit239_harness.js'),'utf8');
eval(src.slice(src.indexOf('function stub'),src.indexOf('const file=process.argv[2]')));
function fakeEl(tag){/* 読める作り物の要素(244 の札を作るあいだだけ使う) */
 const e={tag,children:[],attrs:{},className:'',hidden:false,parentNode:null,_t:'',
 appendChild(c){c.parentNode=e;e.children.push(c);return c},setAttribute(k,v){e.attrs[k]=String(v)},getAttribute(k){return e.attrs[k]},
 get textContent(){return e._t+e.children.map(c=>c.textContent).join('')},set textContent(v){e._t=String(v);e.children=[]}};return e}
const file=process.argv[2];let places=process.argv.slice(3);
if(places[0]==='auto'){   /* 場所を自分で選ぶ: 地図の場所を順に入ってみて、自分の番が3つ以上ある場面の場所を3つ(2つめと3つめは別の場所) */
 const s=boot(file,{chk:1}),sev=x=>{try{return s.ctx.__T239.ev(x)}catch(e){return null}};
 const all=JSON.parse(sev('JSON.stringify([].concat.apply([],Object.keys(MODES).map(function(k){return MODES[k].p.map(function(p){return k+":"+p.id})})))')||'[]');
 places=[];for(const a of all){if(places.length>=3)break;const md=a.split(':')[0],id=a.split(':')[1];
  const n=sev('(function(){try{setMode('+JSON.stringify(md)+')}catch(e){}try{G.camp=null;enterPlace('+JSON.stringify(id)+')}catch(e){}var S=G.scene;var k=S&&!S.hub&&S.turns?S.turns.length:0;try{showMap()}catch(e){}return k})()');
  if(n>=3)places.push(a)}
 if(places.length===2)places.push(places[0])}
if(!places.length){const r0=boot(file,{chk:1}),ev0=x=>{try{return r0.ctx.__T239.ev(x)}catch(e){return 'ERR '+e.message}};   /* 場所の無いページ(エンディング): 仕組みが入っているかだけ */
 console.log(JSON.stringify({errs:r0.errs.slice(0,3),hook:!!r0.ctx.__T239,places:[],steps:[],wrapped:JSON.parse(ev0('JSON.stringify([String(showCue).indexOf("clw244Show")>=0||String(__sc197).indexOf("__sc244")>=0,String(onClarify).indexOf("clw244Add")>=0,String(finishScene).indexOf("clw244Done")>=0])')),ipaSlowly:ev0('clw244Ipa("slowly")')}));process.exit(0)}
const r=boot(file,{chk:1}),c=r.ctx;const ev=s=>{try{return c.__T239.ev(s)}catch(e){return 'ERR '+e.message}};
const stage=fakeEl('div');const doc=c.document,qs0=doc.querySelector,ce0=doc.createElement;
doc.querySelector=s=>s==='#sceneView .stage'?stage:qs0(s);doc.createElement=t=>c.__fake244?fakeEl(t):ce0(t);
ev('var __cs244t=clw244Show;clw244Show=function(){window.__fake244=1;try{return __cs244t.apply(this,arguments)}finally{window.__fake244=0}}');   /* 札を作るあいだだけ、読める作り物の要素にする */
const o={errs:r.errs.slice(0,3),hook:!!c.__T239,places,steps:[]};
function box(){const b=stage.children.find(x=>x.className==='clw244');if(!b)return null;
 return {hidden:b.hidden,role:b.attrs.role,items:b.children.map(it=>({cls:it.className,w:it.children[0]&&it.children[0].textContent,lang:it.children[0]&&it.children[0].attrs.lang,ip:it.children[1]?it.children[1].textContent:''}))}}
function enter(a){const md=a.indexOf(':')>0?a.split(':')[0]:'',id=a.indexOf(':')>0?a.split(':')[1]:a;if(md)ev('try{setMode('+JSON.stringify(md)+')}catch(e){}');
 return ev('try{G.camp=null;enterPlace('+JSON.stringify(id)+');"ok"}catch(e){"E "+e.message}')}
/* 自分の番を始める(showCue)。カンペの画面づくり(244 より内側のラップと元の showCue)は作り物の DOM では重いので空にし、
   244 のラップ(元の showCue のあとに clw244Show)だけを通す */
ev('__sc244=function(){G.phase="cue"}');
function cue(ti){return ev('(function(){G.ti='+ti+';var e="";try{showCue()}catch(x){e=String(x&&x.message||x)}return e})()')}
function snap(name,extra){o.steps.push(Object.assign({name,scene:ev('G.scene&&G.scene.vid'),ti:ev('G.ti'),q:JSON.parse(ev('JSON.stringify(CLW244.q.map(function(x){return x.w}))')),box:box()},extra||{}))}
o.wrapped=ev('[String(showCue).indexOf("clw244Show")>=0||String(__sc197).indexOf("__sc244")>=0,String(onClarify).indexOf("clw244Add")>=0,String(finishScene).indexOf("clw244Done")>=0]');
o.ipaSlowly=ev('clw244Ipa("slowly")');o.ipaUnknown=ev('clw244Ipa("zzqx")');
o.lsKeys0=Object.keys(r.LS).sort();
/* 発音記号の表が、このページの自分の番の文(カンペ・選択肢)の単語をどこまで覆うか */
o.cover=JSON.parse(ev(`(function(){var S={};function add(s){String(s||'').replace(/[A-Za-z][A-Za-z']*/g,function(w){var k=w.toLowerCase().replace(/[^a-z']/g,'').replace(/^'+|'+$/g,'');if(k.length>=2)S[k]=1})}
 Object.keys(DLG).forEach(function(id){var T=[];try{T=turnsOf(id)}catch(e){}T.forEach(function(t){add(t.cue);(t.opts||[]).forEach(function(o){add(o.en);add(o.y);if(o.then)add(o.then.y)});var cb=t.cueBy||{};Object.keys(cb).forEach(function(k){add(cb[k].y)})})});
 var all=Object.keys(S),no=all.filter(function(k){return !clw244Ipa(k)});return JSON.stringify({n:all.length,no:no})})()`));
// 1つめの場面: 0番目の番で slowly が聞き返される
snap('enter1',{enter:enter(places[0])});
ev('try{onClarify("slowy","slowly",G.scene.turns[0])}catch(e){}');
snap('clarified');
snap('same-turn',{err:cue(0)});
snap('next-turn',{err:cue(1)});
ev('try{onClarify("lowly","slowly",G.scene.turns[1])}catch(e){}');   /* 同じ単語がまた聞き返されても1つだけ */
ev('try{onClarify("wader","water",G.scene.turns[1])}catch(e){}');
snap('next-turn-2',{err:cue(2)});
const S1=ev('(window.__S1=G.scene,1)');
ev('try{finishScene()}catch(e){}');snap('finish1');
// 2つめの場面(次の発音場面): 出る → 終わったら消える
snap('enter2',{enter:enter(places[1])});snap('scene2-cue0',{err:cue(0)});
ev('try{showMap()}catch(e){}');snap('map-mid');   /* 途中で地図にもどる: 隠れるが、まだ消えない */
snap('enter2b',{enter:enter(places[1])});snap('scene2b-cue0',{err:cue(0)});
ev('try{finishScene()}catch(e){}');snap('finish2');
// 3つめの場面: もう出ない
snap('enter3',{enter:enter(places[2])});snap('scene3-cue0',{err:cue(0)});
o.lsKeys1=Object.keys(r.LS).sort();
console.log(JSON.stringify(o));
