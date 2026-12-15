/* タスク244(恒常テストの道具・ブラウザ不要): 生成ページの script を node の vm で動かし、
   「紫で聞き返された単語」のカードの出し方を読む(キングの実機確認 2026-12-15 で変えた出し方)。
   ・聞き返されたその場で、メッセージ枠(#msg)の中の本文(#msgText = 紫の聞き返しの文字)のすぐ右に出る
   ・言い直す番・同じ会話のあとの番でも出たまま / 別の単語なら入れ替わる(1枚) / 会話が終わったら・マップにもどったら消える
   起動は exit239_harness.js と同じ(作り物の DOM)。#msg・#msgText とカードだけは、中身と並びを読める小さな作り物にする。
   使い方: node clw244_harness.js <ページの index.html> auto|<場所1> <場所2> → 標準出力に JSON */
const fs=require('fs'),vm=require('vm'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'exit239_harness.js'),'utf8');
eval(src.slice(src.indexOf('function stub'),src.indexOf('const file=process.argv[2]')));
function fakeEl(tag,id){/* 読める作り物の要素 */
 const e={tag,id:id||'',children:[],attrs:{},className:'',hidden:false,parentNode:null,_t:'',_cl:new Set(),
 appendChild(c){return e.insertBefore(c,null)},
 insertBefore(c,ref){if(c.parentNode)c.parentNode.removeChild(c);const i=ref?e.children.indexOf(ref):-1;if(i<0)e.children.push(c);else e.children.splice(i,0,c);c.parentNode=e;return c},
 removeChild(c){const i=e.children.indexOf(c);if(i>=0)e.children.splice(i,1);c.parentNode=null;return c},
 get nextSibling(){const p=e.parentNode;if(!p)return null;return p.children[p.children.indexOf(e)+1]||null},
 get previousSibling(){const p=e.parentNode;if(!p)return null;return p.children[p.children.indexOf(e)-1]||null},
 setAttribute(k,v){e.attrs[k]=String(v)},getAttribute(k){return e.attrs[k]},
 classList:{add(...k){k.forEach(x=>e._cl.add(x))},remove(...k){k.forEach(x=>e._cl.delete(x))},contains(k){return e._cl.has(k)}},
 get textContent(){return e._t+e.children.map(c=>c.textContent).join('')},set textContent(v){e._t=String(v);e.children.forEach(c=>c.parentNode=null);e.children=[]}};return e}
const file=process.argv[2];let places=process.argv.slice(3);
if(places[0]==='auto'){   /* 場所を自分で選ぶ: 地図の場所を順に入ってみて、自分の番が3つ以上ある場面の場所を2つ(別の場所) */
 const s=boot(file,{chk:1}),sev=x=>{try{return s.ctx.__T239.ev(x)}catch(e){return null}};
 const all=JSON.parse(sev('JSON.stringify([].concat.apply([],Object.keys(MODES).map(function(k){return MODES[k].p.map(function(p){return k+":"+p.id})})))')||'[]');
 places=[];for(const a of all){if(places.length>=2)break;const md=a.split(':')[0],id=a.split(':')[1];
  const n=sev('(function(){try{setMode('+JSON.stringify(md)+')}catch(e){}try{G.camp=null;enterPlace('+JSON.stringify(id)+')}catch(e){}var S=G.scene;var k=S&&!S.hub&&S.turns?S.turns.length:0;try{showMap()}catch(e){}return k})()');
  if(n>=3)places.push(a)}
 if(places.length===1)places.push(places[0])}
const W=x=>'JSON.stringify(['+x+'])';
const WRAP='typeof __oc244==="function"&&String(onClarify).length>0,typeof __sc244==="function",typeof __fs244==="function",typeof __sm244==="function"&&typeof __sv244==="function"';   /* 244 のラップ(聞き返し・自分の番・会話の終わり・マップ/次の会話)が入っているか。動きは下の手順で見る */
if(!places.length){const r0=boot(file,{chk:1}),ev0=x=>{try{return r0.ctx.__T239.ev(x)}catch(e){return 'ERR '+e.message}};   /* 場所の無いページ(エンディング): 仕組みが入っているかだけ */
 console.log(JSON.stringify({errs:r0.errs.slice(0,3),hook:!!r0.ctx.__T239,places:[],steps:[],wrapped:JSON.parse(ev0(W(WRAP))),ipaSlowly:ev0('clw244Ipa("slowly")')}));process.exit(0)}
const r=boot(file,{chk:1}),c=r.ctx;const ev=s=>{try{return c.__T239.ev(s)}catch(e){return 'ERR '+e.message}};
const msg=fakeEl('div','msg'),mt=fakeEl('p','msgText'),who=fakeEl('span','who');msg.appendChild(who);msg.appendChild(mt);
const doc=c.document,gi0=doc.getElementById,ce0=doc.createElement;
doc.getElementById=id=>id==='msg'?msg:id==='msgText'?mt:gi0.call(doc,id);doc.createElement=t=>c.__fake244?fakeEl(t):ce0.call(doc,t);
ev('var __cp244t=clw244Put;clw244Put=function(){window.__fake244=1;try{return __cp244t.apply(this,arguments)}finally{window.__fake244=0}}');   /* カードを作るあいだだけ、読める作り物の要素にする */
const o={errs:r.errs.slice(0,3),hook:!!c.__T239,places,steps:[]};
function cards(){return msg.children.filter(x=>x.className==='clw244')}
function card(){const L=cards();if(!L.length)return null;const b=L[0];
 return {n:L.length,afterText:b.previousSibling===mt,role:b.attrs.role,w:b.children[0]&&b.children[0].textContent,lang:b.children[0]&&b.children[0].attrs.lang,
  ip:b.children[1]?b.children[1].textContent:'',ipCls:b.children[1]?b.children[1].className:''}}
function enter(a){const md=a.indexOf(':')>0?a.split(':')[0]:'',id=a.indexOf(':')>0?a.split(':')[1]:a;if(md)ev('try{setMode('+JSON.stringify(md)+')}catch(e){}');
 return ev('try{G.camp=null;enterPlace('+JSON.stringify(id)+');"ok"}catch(e){"E "+e.message}')}
/* 自分の番を始める(showCue)。カンペの画面づくり(244 より内側)は作り物の DOM では重いので空にし、244 のラップだけを通す */
ev('__sc244=function(){G.phase="cue"}');
function cue(ti){return ev('(function(){G.ti='+ti+';var e="";try{showCue()}catch(x){e=String(x&&x.message||x)}return e})()')}
function clar(heard,tgt){return ev('(function(){try{onClarify('+JSON.stringify(heard)+','+JSON.stringify(tgt)+',G.scene.turns[G.ti])}catch(e){}return 1})()')}
function snap(name,extra){o.steps.push(Object.assign({name,scene:ev('G.scene&&G.scene.vid'),ti:ev('G.ti'),card:card(),c244:msg.classList.contains('c244')},extra||{}))}
o.wrapped=JSON.parse(ev(W(WRAP)));
o.ipaSlowly=ev('clw244Ipa("slowly")');o.ipaUnknown=ev('clw244Ipa("zzqx")');
o.lsKeys0=Object.keys(r.LS).sort();
/* 発音記号の表が、このページの自分の番の文(カンペ・選択肢)の単語をどこまで覆うか */
o.cover=JSON.parse(ev(`(function(){var S={};function add(s){String(s||'').replace(/[A-Za-z][A-Za-z']*/g,function(w){var k=w.toLowerCase().replace(/[^a-z']/g,'').replace(/^'+|'+$/g,'');if(k.length>=2)S[k]=1})}
 Object.keys(DLG).forEach(function(id){var T=[];try{T=turnsOf(id)}catch(e){}T.forEach(function(t){add(t.cue);(t.opts||[]).forEach(function(o){add(o.en);add(o.y);if(o.then)add(o.then.y)});var cb=t.cueBy||{};Object.keys(cb).forEach(function(k){add(cb[k].y)})})});
 var all=Object.keys(S),no=all.filter(function(k){return !clw244Ipa(k)});return JSON.stringify({n:all.length,no:no})})()`));
// 1つめの会話
snap('enter1',{enter:enter(places[0]),err:cue(0)});
mt.textContent='Sorry, slowy?';clar('slowy','slowly');snap('clarified');      /* 聞き返されたその場で出る */
snap('retry',{err:cue(0)});                                                   /* 言い直す番(同じ番)でも出たまま */
clar('lowly','slowly');snap('same-word');                                     /* 同じ単語がまた聞き返されても1枚 */
clar('wader','water');snap('other-word',{err:cue(0)});                        /* 別の単語なら入れ替わる(同じ番) */
ev('try{onPass()}catch(e){}');snap('passed');                                 /* その文章を言い終えた(通った)ら消える */
clar('wader','water');snap('clarified-again');                                /* もう一度聞き返されたら出る */
mt.textContent='Here you are.';snap('next-turn',{err:cue(1)});               /* 次の番に進んだら、持ち越さない(ずっと出しておかない) */
clar('lowly','slowly');snap('turn2-clarified');                               /* 次の番で聞き返されたらまた出る */
ev('try{advance()}catch(e){}');snap('advanced');                              /* ルルが代わりに言って進むときも消える */
clar('lowly','slowly');ev('try{finishScene()}catch(e){}');snap('finish1');    /* 会話が終わったら消える */
// 2つめの会話: 前の会話のカードは出ない。途中でマップにもどったら消える
snap('enter2',{enter:enter(places[1]),err:cue(0)});
clar('tink','thank');snap('clar2');
ev('try{showMap()}catch(e){}');snap('map-mid');
snap('enter2b',{enter:enter(places[1]),err:cue(0)});
o.lsKeys1=Object.keys(r.LS).sort();
console.log(JSON.stringify(o));
