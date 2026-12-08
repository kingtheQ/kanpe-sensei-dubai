/* ===== フォニックス体験(タスク161・試作版): 口の形のアニメーション＋ルルの実演。チェックモード(?check=1)の「口の形 u-e(合宿)」からだけ入る =====
   ・通常プレイには入口も表示もない。入口は check.js のパネルだけ(mthEnter)。camp.js の gsReady が mthTake() で入口の合図を1回だけ受けとる。
   ・対象音は [juː](u-e)だけ。教材は1セット: 仕上げの文 MTH.sent と、その単語列 MTH.words。口のアニメは [juː] のある語(MTH.anim)だけ。
   ・流れ(文→単語→文): ①ビフォー録音(文) → ②口の形の実演(大きな口のパネル＋お手本 "you") → ③ "you" の口まね → ④1語ずつ(カード＋お手本＋口まね)
     → ⑤アフター録音(文) → ⑥聞き比べ(ビフォー→アフターを続けて再生。各再生ボタンつき)。
   ・画面に日本語の説明文・点数・合否は出さない。ルルの台詞は短い英語だけ(MTH.lines)。
   ・舞台(タスク163): 案内役は合宿ルル＝先生ルル(メガネ＋指し棒)、背景は黒板の教室。どちらも強化合宿・フォニックス画面(#phoView)の既存の絵(SVG)を複製して使う(新しい絵は作らない)。
     この画面(.mth の間)だけ。ジムのマッスルルル・ジムの背景・合宿の本体には触らない(mthOff で元に戻る)。
   ・発音は合宿の「聞く→言う」(gsPlayList)をそのまま使う。録音は合宿の自分の声の仕組み(gsRecOn/gsRecTake)をそのまま使い、
     ビフォー/アフターの項目(take)だけ、合否のどちらでも録れた声を受けとって先へ進む(ブザー・お手本・言い直しはしない)。
   ・ビフォー/アフターの声はメモリと、チェックモードの専用の置き場(IndexedDB。check_shim.js が chk1: の名前へ向ける)だけ。通常のセーブには書かない。
   ・口のアニメとお手本の声の同期: say() を呼んだあと、声が実際に鳴り始めた瞬間を見張る(Azure の声=AZV.audio が再生中で currentTime>0 /
     ブラウザの読み上げ=speechSynthesis.speaking)。鳴り始めたらコマ送りを始め、Azure の声のときは音声の再生位置(currentTime)でコマを決める。
     鳴り始めが分からないとき(声なしなど)は1.5秒でコマ送りだけ始める。 */
var MTH={
 sent:'You put a cube of sugar in my coffee.',
 words:['you','put','a','cube','of','sugar','in','my','coffee'],
 anim:{you:{at:0},cube:{at:.2}},                    /* 口のアニメを出す語と、声のどこから [juː] が始まるか(声の長さに対する割合) */
 dir:'assets/art/mouth161/',
 frames:['mouth-anim-1.png','mouth-anim-2.png','mouth-anim-3.png','mouth-anim-4.png'],   /* 1=イ 2・3=途中 4=ウ */
 key:[0,.15,.35,.55],                               /* 各コマに切りかわる位置(アニメの長さに対する割合) */
 dur:[800,1200],durDef:1000,                        /* イ→ウのアニメの長さ(ミリ秒): 声の長さに合わせて、この範囲に収める */
 waitMs:1500,
 idleMs:2500,                                       /* ②の実演のあと、口のパネルを見ていられる時間(ミリ秒)。タップするとそのたびに待ち直す */                                       /* 声が鳴り始めたのが分からないときに、アニメだけ始めるまでの時間 */
 rateDemo:.7,rateWord:.75,
 lines:{before:'Try this one.',show:'Watch my mouth.',again:'One more time.',you:'Your turn!',words:'Now, word by word.',
        after:'Now, the whole sentence.',cmp:'Listen. Before...',cmp2:'And after!',react:'Wow! Great job!',react0:'Great job!'}};
var MTHQ=0,MT=null;
function mthEnter(go){MTHQ=Date.now();go()}
function mthTake(){var q=MTHQ;MTHQ=0;return !!q&&Date.now()-q<4000}
/* ---- 口のパネル(同じ固定の箱に4コマを重ね、contain・中央寄せ。表示するコマだけ不透明にする) ---- */
function mthMouth(cls){
 var b=el('div','mtM '+(cls||''));b.setAttribute('role','img');b.setAttribute('aria-label','mouth');
 var ims=MTH.frames.map(function(f,i){var im=gsImgEl(MTH.dir+f,'');if(i===0)im.className='on';b.appendChild(im);return im});
 var m={el:b,ims:ims,f:0,tok:0};b.__m=m;return m}
function mthFrame(m,i){if(m.f===i)return;m.f=i;m.ims.forEach(function(im,k){im.className=k===i?'on':''});if(MT)MT.log.push({f:i,t:performance.now(),src:m.src||''})}
/* お手本の声を鳴らし、鳴り始めに合わせて口を イ→ウ と動かす。cb は声が終わってから */
function mthSay(m,text,rate,cb,voice){
 var a=MTH.anim[text],tok=++m.tok,t0=performance.now(),st=0,D=MTH.durDef,from=0,src='',au=null,aDur=0;
 mthFrame(m,0);
 if(MT)MT.sync.push({w:text,t0:t0});
 function begin(s,dur){
  st=performance.now();src=s;m.src=s;
  if(dur>0){D=Math.max(MTH.dur[0],Math.min(MTH.dur[1],dur*(1-(a?a.at:0))));from=(a?a.at:0)*dur}else{D=MTH.durDef;from=0}
  if(MT)MT.sync[MT.sync.length-1]=Object.assign(MT.sync[MT.sync.length-1],{src:s,lag:Math.round(st-t0),D:Math.round(D),from:Math.round(from)})}
 function pos(){   /* アニメの先頭からのミリ秒 */
  if(src==='azure'&&au&&!au.paused)return au.currentTime*1000/(au.playbackRate||1)-from;
  return performance.now()-st-from}
 (function tick(){
  if(m.tok!==tok||!document.body.contains(m.el))return;
  if(!st){
   var az=(voice!==false)&&typeof AZV!=='undefined'&&AZV&&AZV.cur&&AZV.audio&&!AZV.audio.paused&&AZV.audio.currentTime>0;
   var nat=false;try{nat=(voice!==false)&&!(typeof AZV!=='undefined'&&AZV&&AZV.cur)&&speechSynthesis.speaking}catch(e){}
   if(az){au=AZV.audio;aDur=isFinite(au.duration)?au.duration*1000/(au.playbackRate||1):0;begin('azure',aDur)}
   else if(nat)begin('native',0);
   else if(performance.now()-t0>(voice===false?0:MTH.waitMs))begin('timer',0)}
  if(st){
   var p=pos()/D,i=0;for(var k=0;k<MTH.key.length;k++)if(p>=MTH.key[k])i=k;
   if(p<0)i=0;mthFrame(m,i);if(p>=1&&(src!=='azure'||!au||au.paused||au.ended)){mthFrame(m,3);return}
   if(p>=1.05){mthFrame(m,3);return}}
  requestAnimationFrame(tick)})();
 if(voice===false){if(cb)later(D+300,cb);return}
 spSay=true;say(text,rate||MTH.rateDemo,1.35,gd(function(){spSay=false;later(350,function(){if(cb)cb()})}))}
/* パネルをタップ: 口のアニメとお手本をもう一度。聞き取り中(カンペが出ている)は声を出さず、口だけ動かす(マイクがお手本を拾わないように) */
function mthTap(m,text){
 m.el.addEventListener('pointerdown',function(e){if(e.preventDefault)e.preventDefault();
  if(!MT||MT.busy)return;var quiet=G.phase==='cue';MT.taps=(MT.taps||0)+1;
  if(quiet){mthSay(m,text,0,null,false);return}
  var w=MT.wait;MT.wait=null;if(w)clearTimeout(w.id);   /* ②の待ち時間中なら、再生が終わってから待ち直す */
  MT.busy=1;stopSay();mthSay(m,text,MTH.rateDemo,function(){if(!MT)return;MT.busy=0;if(w)mthWait(w.fn)})})}
/* ②のあと、少し待ってから先へ(待っているあいだに口のパネルをタップすると、もう一度見せてから待ち直す) */
function mthWait(fn){var sd=G.sid,w={fn:fn};w.id=setTimeout(function(){if(MT&&MT.wait===w&&G.sid===sd){MT.wait=null;fn()}},MTH.idleMs);MT.wait=w}
/* ---- カード(黒板の上の合宿のカードの位置に、文 / 単語＋小さい口 を出す) ---- */
function mthCardInit(){
 $m('sceneView').classList.add('mth');
 var old=document.getElementById('mtCard');if(old&&old.parentNode)old.parentNode.removeChild(old);
 var c=el('div','');c.id='mtCard';GS.cardBox.appendChild(c);GS.mtCard=c;
 mthTeach()}
/* ---- 舞台(タスク163): 強化合宿・フォニックス画面(#phoView)の教室の絵と先生ルルを、そのまま複製して161の舞台に使う ----
   背景 = 教室のSVG(黒板・チョーク受け・木の床)から、人物のグループ(キング・ルル・影)を除いたもの。
   ルル = 同じSVGの g.lulu(メガネ＋指し棒＋「…」の吹き出し)と、その足もとの影。ルルは左・カードは右なので、指し棒がカードのほうを向くよう左右を反転して置く。
   CSS は .mth の間だけ(camp.css)。ジムの背景の canvas とマッスルルルのコマは隠すだけで、mthOff で元の表示に戻る。 */
function mthTeach(){
 var NS='http://www.w3.org/2000/svg',src=document.querySelector('#phoView .phostage > svg:not(#phoLips)');
 var lu=src&&src.querySelector('.lulu');if(!lu||!lu.parentNode||!GS||!GS.lulu)return false;
 var st=document.querySelector('#sceneView .stage');if(!st)return false;
 ['mtBg','mtTch'].forEach(function(id){var o=document.getElementById(id);if(o&&o.parentNode)o.parentNode.removeChild(o)});
 var bg=src.cloneNode(true);bg.id='mtBg';bg.setAttribute('aria-hidden','true');
 var bl=bg.querySelector('.lulu');if(bl&&bl.parentNode&&bl.parentNode.parentNode)bl.parentNode.parentNode.removeChild(bl.parentNode);   /* 人物(キング・ルル・影)のグループを除く */
 st.insertBefore(bg,GS.box);
 var t=document.createElementNS(NS,'svg');t.id='mtTch';t.setAttribute('class','fr on');t.setAttribute('viewBox','224 99 68 51');
 t.setAttribute('preserveAspectRatio','xMidYMax meet');t.setAttribute('shape-rendering','crispEdges');t.setAttribute('aria-hidden','true');
 var sh=lu.previousElementSibling;if(sh&&sh.tagName.toLowerCase()==='path')t.appendChild(sh.cloneNode(true));
 t.appendChild(lu.cloneNode(true));
 GS.lulu.appendChild(t);GS.mtTch=t;return true}
function mthCardSent(){var c=GS.mtCard;c.className='sent';c.textContent='';c.appendChild(el('div','ms',MTH.sent))}
function mthCardWord(w,noMouth){
 var c=GS.mtCard;c.className='word';c.textContent='';var t=el('div','mw',w);c.appendChild(t);
 t.style.fontSize=(w.length>5?34:42)+'px';
 if(MTH.anim[w]&&!noMouth){var m=mthMouth('sm');c.appendChild(m.el);mthTap(m,w);GS.mtSmall=m;return m}
 GS.mtSmall=null;return null}
/* ---- 録音(ビフォー/アフター)。メモリ＋チェックモードの専用の置き場(IndexedDB)だけ ---- */
var MTH_DB='kanpe-mouth161-v1',MTH_ST='rec';
function mthIdb(fn){if(!window.__CHK)return;try{var q=indexedDB.open(MTH_DB,1);q.onupgradeneeded=function(){try{q.result.createObjectStore(MTH_ST)}catch(e){}};
 q.onsuccess=function(){var db=q.result;try{fn(db,function(){try{db.close()}catch(e){}})}catch(e){try{db.close()}catch(e2){}}};q.onerror=function(){}}catch(e){}}
function mthStore(k,r){
 MT.rec[k]=r&&r.blob?r:null;if(!MT.rec[k])return;
 var ty=r.blob.type||'audio/mp4',ms=r.ms;
 try{r.blob.arrayBuffer().then(function(buf){mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readwrite');tx.objectStore(MTH_ST).put({buf:buf,type:ty,ms:ms,ts:Date.now()},k);tx.oncomplete=function(){if(MT)MT.saved[k]=1;done()};tx.onerror=tx.onabort=done})},function(){})}catch(e){}}
function mthLoad(cb){   /* 聞き比べは専用の置き場から読む(読めなければメモリの声) */
 var out={},n=0,fin=false;function end(){if(fin)return;fin=true;cb(out)}
 if(!window.__CHK){out=MT.rec;end();return}
 mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readonly'),st=tx.objectStore(MTH_ST);
  ['before','after'].forEach(function(k){var q=st.get(k);q.onsuccess=function(){var v=q.result;if(v&&v.buf)out[k]={blob:new Blob([v.buf],{type:v.type}),ms:v.ms,from:'idb'};else if(MT.rec[k])out[k]=MT.rec[k];if(++n>=2)end()};q.onerror=function(){if(MT.rec[k])out[k]=MT.rec[k];if(++n>=2)end()}});
  tx.oncomplete=tx.onerror=tx.onabort=done});
 setTimeout(function(){if(!fin){out={before:MT.rec.before,after:MT.rec.after};end()}},2500)}
function mthClear(){mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readwrite');tx.objectStore(MTH_ST).clear();tx.oncomplete=tx.onerror=tx.onabort=done})}
var MTAU=null;
function mthStopPlay(){var o=MTAU;MTAU=null;if(!o)return;try{o.au.onended=o.au.onerror=null;o.au.pause()}catch(e){}try{URL.revokeObjectURL(o.url)}catch(e){}}
function mthPlay(r,btn,cb){   /* 自分の声を鳴らす(声は捨てない。聞き比べで何度でも) */
 mthStopPlay();if(!r||!r.blob){if(cb)later(200,cb);return}
 var o={url:null,au:null},fin=false,sd=G.sid;MTAU=o;if(btn)btn.classList.add('on');
 function end(){if(fin)return;fin=true;if(btn)btn.classList.remove('on');if(MTAU===o)mthStopPlay();if(MT)MT.played.push(btn?btn.getAttribute('data-k'):'');if(cb&&G.sid===sd)later(350,cb)}
 try{o.url=URL.createObjectURL(r.blob);o.au=new Audio(o.url);o.au.volume=Math.max(0,Math.min(1,(PREF.voice==null?100:PREF.voice)/100));
  o.au.onended=end;o.au.onerror=end;var p=o.au.play();if(p&&p.catch)p.catch(end);setTimeout(end,Math.min(15000,(r.ms||5000)+2500))}catch(e){end()}}
/* ---- 流れ ---- */
function mthTakeItem(k,npc){return {cue:gsStar(MTH.sent),i:null,text:MTH.sent,kind:'whole',npc:npc,take:function(r){mthStore(k,r)}}}
function mthRun(){
 MT={gs:GS,rec:{},saved:{},played:[],log:[],sync:[],step:'',busy:0};
 if(!GS.mtCard)mthCardInit();
 mthStep1()}
function mthStep(s){MT.step=s;try{$m('sceneView').setAttribute('data-mth',s)}catch(e){}}
function mthStep1(){   /* ① ビフォー録音 */
 mthStep('before');mthCardSent();
 gsLine(MTH.lines.before,function(){gsPlayList([mthTakeItem('before',MTH.lines.before)],mthStep2)})}
function mthStep2(){   /* ② 口の形の実演: 大きな口のパネル(下の枠)。カードには "you" */
 mthStep('show');mthCardWord('you',true);   /* 実演のあいだ、カードは語だけ(口は下の大きいパネルだけ) */
 clearPanel();
 var m=mthMouth('big');panel.appendChild(m.el);mthTap(m,'you');GS.mtBig=m;
 gsLine(MTH.lines.show,function(){
  MT.busy=1;mthSay(m,'you',MTH.rateDemo,function(){
   later(300,function(){who.textContent='Lulu';setMsgInstant(MTH.lines.again,'Lulu');
    mthSay(m,'you',MTH.rateDemo,function(){MT.busy=0;mthWait(mthStep3)})})})})}
function mthStep3(){   /* ③ "you" の口まね(合宿の発音の流れ。点数は出ない) */
 mthStep('you');GS.mtBig=null;mthCardWord('you');   /* カードの語に小さい口(タップで口をもう一度) */
 gsPlayList([{cue:'*you*',i:null,text:'you',kind:'word',npc:MTH.lines.you}],function(){later(300,mthStep4)})}
function mthStep4(){   /* ④ 1語ずつ: カード＋お手本(you・cube は小さい口も)＋口まね */
 mthStep('words');
 gsLine(MTH.lines.words,function(){
  (function next(k){
   if(k>=MTH.words.length){later(300,mthStep5);return}
   var w=MTH.words[k],m=mthCardWord(w);MT.wi=k;clearPanel();gsBig(w);
   var go=function(){gsPlayList([{cue:'*'+w+'*',i:null,text:w,kind:'word'}],function(){later(250,function(){next(k+1)})})};
   if(m)mthSay(m,w,MTH.rateWord,go);
   else{spSay=true;say(w,MTH.rateWord,1.35,gd(function(){spSay=false;later(350,go)}))}})(0)})}
function mthStep5(){   /* ⑤ アフター録音 */
 mthStep('after');mthCardSent();clearPanel();
 gsLine(MTH.lines.after,function(){gsPlayList([mthTakeItem('after',MTH.lines.after)],mthStep6)})}
function mthStep6(){   /* ⑥ 聞き比べ: ビフォー→アフターを続けて再生。ボタンでいつでも聞き直せる。点数・合否は出さない */
 mthStep('cmp');mthCardSent();clearPanel();
 mthLoad(function(rec){
  if(!MT)return;MT.cmp=rec;
  var box=el('div','mtCmp'),bb=el('button','btn sub','▶ Before'),ba=el('button','btn sub','▶ After'),ok=el('button','btn go','OK');
  [bb,ba,ok].forEach(function(b){b.type='button'});bb.setAttribute('data-k','before');ba.setAttribute('data-k','after');
  if(!rec.before)bb.disabled=true;if(!rec.after)ba.disabled=true;
  var row=el('div','row');row.appendChild(bb);row.appendChild(ba);box.appendChild(row);ok.hidden=true;box.appendChild(ok);panel.appendChild(box);
  var auto=true;
  bb.addEventListener('click',function(){if(auto)return;stopSay();mthPlay(rec.before,bb)});
  ba.addEventListener('click',function(){if(auto)return;stopSay();mthPlay(rec.after,ba)});
  ok.addEventListener('click',function(){ok.disabled=true;mthStopPlay();gsEnd()});
  function done(){auto=false;ok.hidden=false}
  if(!rec.before&&!rec.after){gsLine(MTH.lines.react0,done);return}
  gsLine(MTH.lines.cmp,function(){mthPlay(rec.before,bb,function(){
   gsLine(MTH.lines.cmp2,function(){mthPlay(rec.after,ba,function(){
    gsLine(MTH.lines.react,done)})})})})})}
/* camp.js から: ビフォー/アフターの項目(take)が判定を終えたら、録れた声を受けとって先へ(合否は見せない) */
function mthTakeEnd(it){
 G.phase='idle';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}
 var f=it.take;it.take=null;
 gsRecTake(function(r){if(f)f(r);later(300,gsAfter)})}
/* camp.js から: ビフォー/アフターで聞き取れなかったとき。録れた声があれば(Android でマイクの取り合いが起きたとき)それを受けとって先へ。
   なければもう一度聞く(2回目も聞き取れなければ、録れた声がなくても先へ。止まらない) */
function mthNoRes(it){
 G.phase='gsfail';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}
 MT.nr=(MT.nr||0)+1;var sd=G.sid;
 gsRecTake(function(r){if(G.sid!==sd)return;
  if((r&&r.blob&&r.blob.size>2000)||MT.nr>=2){var f=it.take;it.take=null;MT.nr=0;if(f)f(r);later(300,gsAfter)}
  else gsAsk(it)})}
function mthOff(){if(MT&&MT.wait){clearTimeout(MT.wait.id)}mthStopPlay();MT=null;
 ['mtBg','mtTch'].forEach(function(id){var o=document.getElementById(id);if(o&&o.parentNode)o.parentNode.removeChild(o)});try{var sv=$m('sceneView');if(sv){sv.classList.remove('mth');sv.removeAttribute('data-mth')}}catch(e){}}
