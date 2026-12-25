/* ===== 2026-12-22(キング「キングとルルのキャラクター設定・成長パック」・設計案 v1 をキングが「この形で進める」): キングの成長と選択肢・ルルの応援 =====
   ・気持ち・行動の選択(台本の番の feel=1): 日本語の文字だけのカード(読み上げない・タスク240)。選んだ文だけ見本の声→カンペ→キングが言う(pick240)。
     カードの種類 o.g: base=いつも / step=一歩出る(中盤から) / wow=思ってもいなかった(後半) / koko=ここぞ(いつでも・光る)。
     段階は都市で決める(GROW.cities の順に5都市ずつ。場面の gst があればそれ)。一歩出るカードを GROW.early 回選んだ人は、1都市早く次の段階。
     点検モード(?check=1 の __CHK)では全部のカードを出す。段階・回数は画面に出さない。
   ・キングの心の声(T.kj): カードの上に日本語の文字だけ(声なし)。
   ・ルルの一言(o.rl=[英語, 話す人]): 相手の反応(rep)のあとに1行(タップで飛ばせる)。話す人が Lulu 以外ならその場の相手の声。
   ・ルルの応援: 場面を言い終えたとき(Clear のところ)に英語で1つ(ルルがいない場面・割りこみ・窓口・夢・店番・先生・会話のあとに演出がある場面は出さない)。直近10個と同じものは出さない。L は後半だけ。
     1場面でルルに2回以上言わせたら応援のかわりに細かく言う(NAG)。3日以上あいて最初の場面は「Long time no see!」。
     中盤から「いつも」のカードが4回続いたら、その場面のルルの一言を「You've been quiet lately…」に。
   ・セーブ save.gr = {b:一歩出るカードを選んだ回数, k:ここぞを選んだ回数, bs:中盤から「いつも」が続いた回数, lp:直近の応援の番号, ln:直近のお尻叩きの番号, d:最後に遊んだ日}
   ・人物の登録・必須の往復は変えない。画面に「復習」「テスト」「測定」は出さない。 */
var GROW=/*GROW1222*/null;
function grSv(){var g=save.gr;if(!g||typeof g!=='object'||Array.isArray(g))g=save.gr={};
 g.b=Math.max(0,Math.floor(+g.b||0));g.k=Math.max(0,Math.floor(+g.k||0));g.bs=Math.max(0,Math.floor(+g.bs||0));
 if(!Array.isArray(g.lp))g.lp=[];return g}
function grCity(vid){var v=String(vid||''),m=/^(?:fr_|enc_)?([a-z]{3})/.exec(v),c=m?m[1]:'';if(GROW&&GROW.alias[c])c=GROW.alias[c];return c}
function grIdx(){var S=G.scene;if(!GROW||!S)return 0;var i=GROW.cities.indexOf(grCity(S.vid));return i<0?0:i}
/* 0=前半 1=中盤 2=後半。場面の gst(帰りの羽田=2)が優先 */
function grStage(){var S=G.scene;if(S&&S.d&&S.d.gst!=null)return +S.d.gst;if(!GROW)return 0;
 var i=grIdx()+(grSv().b>=GROW.early?1:0);return Math.min(2,Math.floor(i/GROW.size))}
function grShow(o,st){if(window.__CHK)return true;var g=o.g||'base';
 if(g==='base'||g==='koko')return true;if(g==='step')return st>=1;if(g==='wow')return st>=2;return true}
function feelOpts(T){
 G.phase='opts';clearPanel();clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;var sid=G.sid,st=grStage();
 if(T.kj){try{if(typeof ja223Css==='function')ja223Css();var p=el('p','lu223 kj1222');p.setAttribute('lang','ja');p.textContent=T.kj;panel.appendChild(p)}catch(e){}}
 var box=el('div','dqbox feel1222'),bs=[],L=T.opts.filter(function(o){return grShow(o,st)});
 L.forEach(function(o){var b=el('button','dq'+(o.g==='koko'?' koko1222':''));b.type='button';b.dataset.k=o.k;b.dataset.g=o.g||'base';
  b.appendChild(el('span','cur',o.g==='koko'?'✦':'▶'));b.appendChild(el('span','',o.fj||cueText(o.y)));
  b.addEventListener('click',function(){if(G.sid!==sid)return;feelPick(T,o)});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});sel(0)}
/* 選んだあと: 今までの ▶ の選択(evPick)と同じ。見本の声は選んだ文だけ(pick240) */
function feelPick(T,o){
 if(G.phase!=='opts')return;stopSay();var S=G.scene,g=grSv(),st=grStage();
 S.pick=o.k;T.pk=o.k;T.cue=o.y;T.cueJp=o.jp;if(o.rep)T.rep=o.rep;T.rl=o.rl||null;
 try{if(o.g==='step'||o.g==='wow'||o.g==='koko'){g.b++;g.bs=0;if(o.g==='koko')g.k++}
  else if(o.k!=='again'&&st>=1){g.bs++;if(g.bs>=GROW.nagBase){g.bs=0;T.rl=[GROW.quiet,'Lulu']}}
  storeSave()}catch(e){}
 pick240(T)}
/* ルルの一言: 相手の反応(rep)のあと。advance を包む(ui244.js と同じ作法) */
var __adv1222=advance;advance=function(){
 try{if(!G.camp&&G.scene){var D=G.scene.turns[G.ti];
  if(D&&D.rl&&!D.rld&&(!D.rep||D.repd)){D.rld=1;var lu=D.rl[1]==='Lulu',w=lu?'Lulu':whoNow();G.phase='rep';
   stg197(D.rl[0],w,function(t,cb){(lu?sayLulu:sayNpc)(t,.95,G.scene.pitch,cb)},function(){later((window.gap213?gap213('rep',450):450),advance)});return}}}catch(e){}
 return __adv1222.apply(this,arguments)};
/* 1場面でルルに代わりに言わせた回数(場面の中だけ) */
var __luc1222=luSayCue;luSayCue=function(T){try{if(G.scene&&!G.camp)G.scene.gsub=(G.scene.gsub||0)+1}catch(e){}return __luc1222.apply(this,arguments)};
function grDay(){var d=new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
var GR_AWAY=null;   /* このページを開いてから最初の場面だけ、前に遊んだ日を見る */
/* 場面を言い終えたときのルルの一言(応援・細かく言う・久しぶり)。ルルがいない場面・店番・夢・窓口・割りこみでは出さない(null) */
function grow1222Praise(){
 try{if(!GROW||!G.scene||!G.scene.d)return null;var d=G.scene.d;
  if(d.win||d.ev||d.dream||d.shop||d.nohelp||d.school||d.camp78||(d.inter&&d.inter.length)||(typeof OUT!=='undefined'&&OUT.lvis===0))return null;   /* 会話のあとに演出(inter)がある場面は、最後の一言から間があくので出さない(羽田のゲートの木の飛行機など) */
  /* 2026-12-25(キング「重なるのはくどい」): 場面のあとにスタッフの褒め言葉(都市で1回。trip.js の up212)が出る場面では、ルルの応援を出さない(記録も動かさない) */
  if(!window.__CHK&&window.TRIP&&TRIP.up212Want&&TRIP.up212Want(G.scene)){G.scene.u212q=1;return null}
  var g=grSv(),st=grStage(),today=grDay(),txt=null;
  if(GR_AWAY===null){GR_AWAY=0;if(g.d){var a=new Date(g.d+'T00:00:00'),b=new Date(today+'T00:00:00');if((b-a)/864e5>=GROW.awayDays)GR_AWAY=1}}
  g.d=today;
  if(GR_AWAY===1){GR_AWAY=2;txt=GROW.away}
  else if((G.scene.gsub||0)>=GROW.nagSub){if(!Array.isArray(g.ln))g.ln=[];var cn=[];GROW.nag.forEach(function(x,i){if(g.ln.indexOf(i)<0)cn.push(i)});var kn=cn[Math.floor(Math.random()*cn.length)];g.ln.push(kn);while(g.ln.length>(GROW.nagLast||5))g.ln.shift();txt=GROW.nag[kn]}   /* 2026-12-24(task-5): 直近5つと同じお尻叩きは出さない */
  else{var c=[];GROW.praise.forEach(function(p,i){if(p[1]==='L'&&st<2)return;if(g.lp.indexOf(i)<0)c.push(i)});
   if(!c.length)c=GROW.praise.map(function(p,i){return i}).filter(function(i){return i!==g.lp[g.lp.length-1]});
   var k=c[Math.floor(Math.random()*c.length)];g.lp.push(k);while(g.lp.length>10)g.lp.shift();txt=GROW.praise[k][0]}
  storeSave();return txt}catch(e){return null}}
/* 2026-12-22夜(キング実機「ルルの最後の一言が、言った瞬間に次の場面へ変わるので何と言ったか分からない」): ルルの一言は、文字を出したまま、声が終わってから少し置いて次へ進む。
   ・文字: メッセージ枠に「Lulu」の札つきで出したまま(耳学モードでも出す。ルルが言う英文は文字と音を結びつける=087 と同じ)。右下に ▼(賢者の広間のルルの行と同じ印)。
   ・声: クリアの音(約1.9秒)に重ならないよう、音が鳴りやむころ(GROWHOLD.pre)に言い始める。
   ・次へ: 声が終わってから GROWHOLD.hold ミリ秒、かつ文字を出してから GROWHOLD.min ミリ秒たったら進む。メッセージ枠か場面の絵をタップしたら、すぐ進む(声は止める)。
   ・保険: 声の終わりの合図が来ないときは GROWHOLD.max で進む(場面は止まらない)。数字はこの1か所。 */
var GROWHOLD={pre:1300,hold:1100,min:2600,max:9000,guard:350};
function grow1222Hold(txt,next){
 var sid=G.sid,S=G.scene,t0=Date.now(),went=false,tm=0,hint=$m('tapHint'),box=$m('msg'),cvs=[$m('sceneA'),$m('scene')];
 function off(){clearTimeout(tm);try{box.removeEventListener('click',tap);cvs.forEach(function(c){if(c)c.removeEventListener('click',tap)})}catch(e){}if(hint&&hint.textContent==='▼')hint.textContent=''}
 function go(){if(went)return;went=true;off();if(G.sid!==sid||G.scene!==S||G.phase!=='clear')return;spSay=false;next()}
 function tap(){if(Date.now()-t0<GROWHOLD.guard)return;if(G.sid===sid&&G.scene===S&&G.phase==='clear')stopSay();go()}
 if(hint)hint.textContent='▼';
 box.addEventListener('click',tap);cvs.forEach(function(c){if(c)c.addEventListener('click',tap)});
 later(GROWHOLD.pre,function(){if(went)return;spSay=true;
  sayLulu(txt,.95,S.pitch,function(){spSay=false;if(went||G.sid!==sid)return;later(Math.max(GROWHOLD.hold,GROWHOLD.min-(Date.now()-t0)),go)})});
 tm=setTimeout(go,GROWHOLD.max)}
(function(){try{var st=document.createElement('style');st.textContent=
 '.dqbox.feel1222 .dq.koko1222{border-color:#e8b33a;box-shadow:0 0 0 2px rgba(232,179,58,.55),0 0 14px rgba(232,179,58,.75);animation:koko1222 1.6s ease-in-out infinite}'
 +'.dqbox.feel1222 .dq.koko1222 .cur{color:#e8b33a}'
 +'@keyframes koko1222{0%,100%{box-shadow:0 0 0 2px rgba(232,179,58,.45),0 0 8px rgba(232,179,58,.5)}50%{box-shadow:0 0 0 2px rgba(232,179,58,.8),0 0 18px rgba(232,179,58,.95)}}'
 +'@media (prefers-reduced-motion:reduce){.dqbox.feel1222 .dq.koko1222{animation:none}}';
 document.head.appendChild(st)}catch(e){}})();
