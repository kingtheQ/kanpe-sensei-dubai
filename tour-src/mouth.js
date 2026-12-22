/* タスク209(2026-12-13 キング実機テストの判定): カールの練習の流れを作り直した(206の「読む→重ね聞き」を上書き)。
   紙を渡される → 先生(未選択=先生ルル・先生チェンジ後=その先生。mthTeacher())が「Listen, then copy me!」と言ってお手本(紙の全文・3〜5文)を読む
   → お手本が言い終わった「その瞬間」にマイク録音を始める(間を置かない。マイクは読む前に先に開いて待たせておく。遅れると声の頭が入らない)。合図は音でなく目に見える表示だけ(mtRec209)
   → 話し終えたら、一拍(beatMs)あけて先生が「Listen!」と一言 → 重ね聞き(左耳=先生・右耳=自分。overlay.js)
   → 「もう一度発音する」ボタン(押すと 録音→一拍→「Listen!」→重ね聞き を繰り返す)。終わるボタンは無し。3秒(againMs)何も押されなければ、そのまま終わってカールのお礼へ。
   単語ごとの階段練習はしない。「復習」「テスト」「測定」は出さない。 */
/* ===== フォニックス体験(タスク161・試作版): 口の形のアニメーション＋ルルの実演。入口はカールおじさんの遭遇(carl.js)だけ =====
   ・タスク202で、点検パネルの「口の形」の入口は消した(チェックモードもカールの遭遇と同じ入口)。mthEnter はカールの練習が呼ぶ。camp.js の gsReady が mthTake() で入口の合図を1回だけ受けとる。
   ・タスク206(2026-12-13 キング決定): カールの練習は「手紙の文を読む → 先生ルルと自分の声を重ねて聞く(タスク204)」だけ。単語ごとの口の形・発音の階段(旧②〜④・⑥)は流れから外した。
     部品(口のパネル mthMouth・口まね mthSay・単語カード mthCardWord・旧①〜⑥の関数)は、将来の別場面(フォニックスの1語練習)用に残してあるが、本番は通らない(MTH.flow==='read')。'old' にすると従来の流れが通る(常設テスト用)。
   ・対象音は [juː](u-e)だけ。教材は1セット: 仕上げの文 MTH.sent と、その単語列 MTH.words。口のアニメは [juː] のある語(MTH.anim)だけ。
   ・流れ(文→単語→文): ①ビフォー録音(文) → ②口の形の実演(大きな口のパネル＋お手本 "you") → ③ "you" の口まね → ④1語ずつ(カード＋お手本＋口まね)
     → ⑤アフター録音(文) → ⑥聞き比べ(ビフォー→アフターを続けて再生。各再生ボタンつき)。
   ・画面に日本語の説明文・点数・合否は出さない。ルルの台詞は短い英語だけ(MTH.lines)。
   ・舞台(タスク163): 案内役は合宿ルル＝先生ルル(メガネ＋指し棒)、背景は黒板の教室。背景は強化合宿・フォニックス画面(#phoView)の既存の絵(SVG)の複製、先生ルルはタスク173で新デザインのPNGに差し替え(背景の新しい絵は作らない)。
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
 teacher:'assets/art/teacher-lulu-v1.png',   /* タスク173: 先生ルルの新デザイン(ドット画。原画は docs/pm/deliverables/173-assets/) */
 frames:['mouth-v2-ju-f1.png','mouth-v2-ju-f2.png','mouth-v2-ju-f3.png','mouth-v2-ju-f4.png','mouth-v2-ju-f5.png'],   /* タスク166: 本番素材(写真忠実版v2・[juː]・704×704固定キャンバス・透明背景)。1・2=イ 3=途中 4=ウ 5=ウ(保持) */
 key:[0,.12,.28,.42,.55],                           /* 各コマに切りかわる位置(アニメの長さに対する割合)。最後のコマ(ウ)に着く位置は従来どおり .55 */
 dur:[800,1200],durDef:1000,                        /* イ→ウのアニメの長さ(ミリ秒): 声の長さに合わせて、この範囲に収める */
 waitMs:1500,
 idleMs:1500,                                       /* ②の実演のあと、口のパネルを見ていられる時間(ミリ秒)。タップするとそのたびに待ち直す */                                       /* 声が鳴り始めたのが分からないときに、アニメだけ始めるまでの時間 */
 rateDemo:.85,rateWord:.95,rateLine:.95,               /* タスク164: ルルの速さ。rateLine=.95 は本編の「NPC標準」で、Azure のルルでは決定値の 1.15 に置きかわる(AZV.rate)。以前の .85 は置きかわらず遅かった。rateDemo=口の実演(ゆっくり見せる)・rateWord=1語ずつのお手本 */
 gapMs:150,                                         /* ルルの台詞のあと次へ進むまでの間(以前は gsLine の 350) */
 recWords:false,                                    /* 単語練習で自分の声を録る(認識と同時にマイクを開く)。false=認識だけ(タスク164)。録るのはビフォー/アフターだけ */
 maxRetake:2,                                       /* ビフォー/アフターが空のときの録り直しの上限 */
 recSilenceMs:1200,recNoVoiceMs:6000,recMaxMs:10000,recMinBytes:2000,   /* 録音だけの聞き取り: 話し終えて静かになったら終わる／話し出さなければ終わる／上限 */
 micGapMs:300,                                      /* 直前の声(読み上げ)が鳴りやんでから、マイクを開くまで空ける間 */
 noResCap:3,                                        /* 単語で「聞き取れなかった」が続いたら、この回数で止まらず先へ */
 weak:{a:'ə',of:'əv'},                              /* 弱形(文中の音)で練習する語。Azure の IPA。端末の読み上げは azvoice.js の weakNat */
 paper:null,                                       /* タスク209: 読む紙の文(配列・3〜5文)。null=従来の MTH.sent だけ(旧の流れ) */
 rec209:{leadMs:450,calibMs:400,guardMs:120,frames:2,silenceMs:1800,noVoiceMs:7000,maxMs:45000,minBytes:800,beatMs:550,cueMs:160,againMs:3000,againGuardMs:350,floorCap:.05},   /* leadMs=マイクを先に開いてから先生が話し出すまで(静かなうちに雑音の量を測る)／guardMs=録音を始めた直後にスピーカーの残響を声と間違えない／frames=声と見なす最小の長さ(50ms×2=短い単語も拾う)／silenceMs=話し終えたと見なす静けさ／beatMs=録り終えてから「Listen!」までの一拍 */
 flow:'read',                                      /* タスク206: 'read'=手紙の文を読む→重ね聞き(カールの練習。いまの本番) / 'old'=単語練習つきの従来の流れ(将来の別場面用の部品。常設テストだけが使う。本番は 'read' のまま) */
 start:{beep:true,midi:84,len:.07,vol:.05},        /* タスク206: 録音が実際に始まった瞬間の短い合図(ピッ)。これを聞いてから話す。false で無音(表示だけ) */
 lines:{copy:'Listen, then copy me!',listen:'Listen!',read:'Your turn!',before:'Try this one.',show:'Watch my mouth.',again:'One more time.',skip:'See you next time.',you:'Your turn!',words:'Now, word by word.',
        after:'Now, the whole sentence.',cmp:'Listen. Before...',cmp2:'And after!',react:'Wow! Great job!'}};
/* タスク209: 今の先生。未選択=先生ルル。先生チェンジ(タスク208)後は、window.TEACHER_NOW() が {id,name(日本語の札),en(英語の名前),img(絵のPNG),sp(声の話者ID。voice_data の表にある)、rate(速さ。省略=ルルの標準)} を返せば、
   その先生が登場・お手本・「Listen!」・重ね聞きの左耳を担当する(カールの画面の橋渡しも同じ)。208が main に入る前は TEACHER_NOW が無いので、いつもルル */
function mthTeacher(){
 var t=null;try{if(typeof window.TEACHER_NOW==='function')t=window.TEACHER_NOW()}catch(e){t=null}
 t=t||{};var lulu=!t.id||t.id==='lulu';
 return {id:t.id||'lulu',name:t.name||'ルル',en:t.en||(lulu?'Lulu':String(t.id)),img:t.img||MTH.teacher,sp:t.sp||(lulu?'lulu':t.id),
  rate:+t.rate>0?+t.rate:(typeof AZV!=='undefined'&&AZV&&AZV.luStd?AZV.luStd:.95),lulu:lulu}}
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
   if(p<0)i=0;mthFrame(m,i);if(p>=1&&(src!=='azure'||!au||au.paused||au.ended)){mthFrame(m,MTH.frames.length-1);return}
   if(p>=1.05){mthFrame(m,MTH.frames.length-1);return}}
  requestAnimationFrame(tick)})();
 if(voice===false){if(cb)later(D+300,cb);return}
 spSay=true;say(text,rate||MTH.rateDemo,1.35,gd(function(){spSay=false;later(MTH.gapMs+50,function(){if(cb)cb()})}))}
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
   ルル(タスク173で差し替え) = キング作画の新デザイン(ドット画PNG・メガネ＋指し棒)。以前は同じSVGの g.lulu の複製だった。ルルは左・カードは右なので、指し棒がカードのほうを向くよう左右を反転して置く。
   CSS は .mth の間だけ(camp.css)。ジムの背景の canvas とマッスルルルのコマは隠すだけで、mthOff で元の表示に戻る。 */
function mthTeach(){
 var src=document.querySelector('#phoView .phostage > svg:not(#phoLips)');
 var lu=src&&src.querySelector('.lulu');if(!lu||!lu.parentNode||!GS||!GS.lulu)return false;   /* 背景の複製元(黒板の教室)があるときだけ */
 var st=document.querySelector('#sceneView .stage');if(!st)return false;
 ['mtBg','mtTch'].forEach(function(id){var o=document.getElementById(id);if(o&&o.parentNode)o.parentNode.removeChild(o)});
 var bg=src.cloneNode(true);bg.id='mtBg';bg.setAttribute('aria-hidden','true');
 var bl=bg.querySelector('.lulu');if(bl&&bl.parentNode&&bl.parentNode.parentNode)bl.parentNode.parentNode.removeChild(bl.parentNode);   /* 人物(キング・ルル・影)のグループを除く */
 st.insertBefore(bg,GS.box);
 /* タスク173: 先生ルルは新デザイン(キング作画 2026-12-11・メガネ＋指し棒)のドット画 PNG(84×87・透明背景)。以前は #phoView の SVG(g.lulu)の複製だった。
    #phoView の絵は背景(黒板の教室)の複製元としてだけ読む。単体のフォニックス画面の先生は変えない。 */
 var t=el('div','fr on');t.id='mtTch';t.setAttribute('aria-hidden','true');   /* 外側=金色の光(.fr.on の spkLulu)・左右反転。内側のimg=上下のゆれ */
 var im=new Image();im.alt='';im.draggable=false;im.src=mthTeacher().img;t.appendChild(im);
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
 MT.rec[k]=r&&r.blob?r:null;
 if(!MT.rec[k]){mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readwrite');tx.objectStore(MTH_ST).delete(k);tx.oncomplete=tx.onerror=tx.onabort=done});return}   /* 164: 空(無音)の録音は残さない。前の回の声が聞き比べに出ないよう消す */
 var ty=r.blob.type||'audio/mp4',ms=r.ms,vc=r.voiced;
 try{r.blob.arrayBuffer().then(function(buf){mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readwrite');tx.objectStore(MTH_ST).put({buf:buf,type:ty,ms:ms,voiced:vc,ts:Date.now()},k);tx.oncomplete=function(){if(MT)MT.saved[k]=1;done()};tx.onerror=tx.onabort=done})},function(){})}catch(e){}}
function mthLoad(cb){   /* 聞き比べは専用の置き場から読む(読めなければメモリの声) */
 var out={},n=0,fin=false;function end(){if(fin)return;fin=true;cb(out)}
 if(!window.__CHK){out=MT.rec;end();return}
 mthIdb(function(db,done){var tx=db.transaction(MTH_ST,'readonly'),st=tx.objectStore(MTH_ST);
  ['before','after'].forEach(function(k){var q=st.get(k);q.onsuccess=function(){var v=q.result,own=MT.rec.hasOwnProperty(k);if(own&&!MT.rec[k]){}else if(v&&v.buf)out[k]={blob:new Blob([v.buf],{type:v.type}),ms:v.ms,voiced:v.voiced,from:'idb'};else if(MT.rec[k])out[k]=MT.rec[k];if(++n>=2)end()};q.onerror=function(){if(MT.rec[k])out[k]=MT.rec[k];if(++n>=2)end()}});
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
/* ---- タスク164: ルルの台詞(速さを本編の決定値に合わせる)と、声の先読み ----
   gsLine は rate を省略すると .85 で、これは AZV.rate が 1.15 に置きかえる値(.95)ではない。口の形の流れのルルの台詞は MTH.rateLine(.95)で読んで、本編と同じ 1.15 にする。台詞のあとの間も短くする */
function mthLine(text,cb){var T=mthTeacher();who.textContent=T.en;setMsgInstant(text,T.en);spSay=true;
 if(T.lulu)say(text,MTH.rateLine,1.35,gd(function(){spSay=false;later(MTH.gapMs,cb)}));
 else say(text,T.rate,1.35,gd(function(){spSay=false;later(MTH.gapMs,cb)}),T.sp)}   /* タスク209: ルル以外の先生は、その先生の声(話者ID)・速さで */
/* 流れで使う声(台詞・お手本)を、GO を押した直後に先に作っておく。Azure のライブ合成は1本ごとに待ちが出るため(事前に作った声のファイルは無い)。使えないとき(声なし・オフライン・Azure オフ)は何もしない */
function mthWarm(){
 try{if(typeof AZV==='undefined'||!AZV||!AZV.prep)return;
  var L=[],seen={};function add(t,r){var k=t+'|'+r;if(!seen[k]){seen[k]=1;L.push([t,r])}}
  function addT(t,r){var k=t+'|'+r+'|T';if(!seen[k]){seen[k]=1;L.push([t,r,1])}}
  if(MTH.flow==='old'){Object.keys(MTH.lines).forEach(function(k){add(MTH.lines[k],MTH.rateLine)});
   add('you',MTH.rateDemo);MTH.words.forEach(function(w){add(w,MTH.anim[w]?MTH.rateDemo:MTH.rateWord)})}
  else{   /* タスク209: 使う声だけ先に作る(台詞3つ＋お手本=紙の全文)。お手本は say()・重ね聞き(overlay.js)と同じ条件で作るので、どちらも同じ声のキャッシュを使う */
   var T0=mthTeacher();['copy','listen','again'].forEach(function(k){addT(MTH.lines[k],T0.lulu?MTH.rateLine:T0.rate)});addT(MTH.sent,T0.rate)}
  var i=0,N=2;function nxt(){
   if(!MT||i>=L.length)return;var q=L[i++],pr=AZV.prep(q[0],q[1],1.35,q[2]?mthTeacher().sp:'lulu');
   if(!pr){nxt();return}
   AZV.get(pr.vo,q[0],pr.rate).then(nxt,nxt)}
  for(var k=0;k<N;k++)nxt();
  if(MT)MT.warm=L.length}catch(e){}}
/* ---- タスク164: マイクを開く前の間・聞き取れなかったときの扱い・認識の補助(setupAction の start/onend/onresult から呼ばれる。口の形の流れのときだけ) ---- */
function mthOn(){return !!(MT&&GS&&GS.mth)}
function mthBusy(){try{return !!((typeof AZV!=='undefined'&&AZV&&AZV.cur&&AZV.audio&&!AZV.audio.paused&&!AZV.audio.ended)||(window.speechSynthesis&&(speechSynthesis.speaking||speechSynthesis.pending)))}catch(e){return false}}
function mthMicWait(fn){   /* 直前の声が鳴り終わってから micGapMs あけて、マイクを開く(Android は読み上げの直後にマイクを開くと音を取りこぼす)。true=いったん待った(あとで fn を呼ぶ) */
 if(!mthOn())return false;
 if(MT.micOk){MT.micOk=0;return false}
 if(MT.micPend)return true;MT.micPend=1;var sd=G.sid;
 (function chk(){setTimeout(function(){
  if(!MT||G.sid!==sd){if(MT)MT.micPend=0;return}
  if(mthBusy()){chk();return}
  MT.micPend=0;if(!(G.phase==='cue'||G.phase==='retry'||G.phase==='assist'))return;
  MT.micOk=1;fn()},MTH.micGapMs)})();return true}
function mthGhost(it){   /* 認識が始まらないまま(onaudiostart なし)終わったとき、2回までは同じ項目の聞き取りを黙ってやり直す */
 if(!mthOn()||!GS.cur||GS.cur.take)return false;GS.cur.ghost=(GS.cur.ghost||0)+1;if(MT)MT.ghosts=(MT.ghosts||0)+1;return GS.cur.ghost<=2}
function mthNoWord(it){   /* 単語で聞き取れなかったのが noResCap 回続いたら、ルルが言って先へ(止まらない)。true=先へ進めた */
 if(!mthOn()||it.take)return false;it.nrc=(it.nrc||0)+1;if(it.nrc<MTH.noResCap)return false;
 var sd=G.sid;G.phase='gsfail';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}gsRecDrop();
 MT.skipped=(MT.skipped||0)+1;
 gsModelOnce(it.text,function(){if(G.sid===sd)gsAfter()});return true}
var MTH_ALT={a:['a','uh','ah','eh','er','ay','huh','uhh']};
function mthAlt(rs,tg){   /* 1語の練習: 候補(maxAlternatives)のどれかに目標の語があれば、それを聞こえた語にする。弱形の「a」は uh なども通す */
 if(!mthOn()||!tg||tg.length!==1||!rs)return null;
 var t=String(tg[0]).toLowerCase().replace(/[^a-z']/g,''),ok=MTH_ALT[t]||[t],i,j;
 for(i=0;i<rs.length;i++){var a=rs[i],ws=String(a&&a.transcript||'').toLowerCase().split(/[^a-z']+/).filter(Boolean);
  for(j=0;j<ws.length;j++)if(ok.indexOf(ws[j])>=0)return {transcript:t,confidence:a.confidence||0}}
 return null}
/* ---- タスク164: ビフォー/アフターは「録音だけ」(音声認識と同時にマイクを開かない)。話し終えて静かになったら終わる。声が入ったかも音量で見る ---- */
function mthRecNow(){return mthOn()&&!!(GS.cur&&GS.cur.take)&&gsRecOK()}
function mthRecListen(onLive,onDone){
 var st={fin:false,stream:null,mr:null,parts:[],ty:'',t0:0,ctx:null,tm:0},voiced=null,frames=0,lastV=0,floor=null,thr=.02,ana=null,buf=null;
 function rel(){try{if(st.tm)clearInterval(st.tm)}catch(e){}st.tm=0;try{if(st.stream)st.stream.getTracks().forEach(function(t){try{t.stop()}catch(e){}})}catch(e){}st.stream=null;try{if(st.ctx&&st.ctx.close)st.ctx.close()}catch(e){}st.ctx=null}
 function finish(report){
  if(st.fin)return;st.fin=true;var mr=st.mr,parts=st.parts,ty=st.ty,ms=Date.now()-st.t0;
  function out(){rel();if(!report)return;var b=null;try{if(parts.length)b=new Blob(parts,{type:ty})}catch(e){}
   onDone({blob:b&&b.size?b:null,ms:ms,voiced:voiced,peak:Math.round((st.peak||0)*1000)/1000})}
  if(!mr||mr.state==='inactive'){out();return}
  var d=false;function once(){if(d)return;d=true;out()}
  mr.onstop=once;try{mr.stop()}catch(e){once()}setTimeout(once,parts.length?150:700)}
 st.abort=function(){st.fin=true;try{if(st.mr){st.mr.ondataavailable=null;st.mr.onstop=null;if(st.mr.state!=='inactive')st.mr.stop()}}catch(e){}st.parts=[];rel()};
 st.stop=function(){finish(true)};
 try{navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
  if(st.fin){try{stream.getTracks().forEach(function(t){t.stop()})}catch(e){}return}
  st.stream=stream;
  try{var ty=gsRecTy(),mr=ty?new MediaRecorder(stream,{mimeType:ty}):new MediaRecorder(stream);st.mr=mr;st.ty=mr.mimeType||ty||'audio/mp4';
   mr.ondataavailable=function(e){if(e.data&&e.data.size)st.parts.push(e.data)};st.t0=Date.now();mr.start(100)}
  catch(e){rel();st.fin=true;onDone({blob:null,ms:0,voiced:null,err:'rec'});return}
  try{var AC=window.AudioContext||window.webkitAudioContext;if(AC){var cx=new AC();st.ctx=cx;if(cx.state==='suspended'&&cx.resume)cx.resume();
   ana=cx.createAnalyser();ana.fftSize=1024;cx.createMediaStreamSource(stream).connect(ana);buf=new Float32Array(ana.fftSize)}}catch(e){ana=null}
  st.peak=0;var t0=Date.now(),calib=[];
  st.tm=setInterval(function(){
   if(st.fin)return;var now=Date.now(),el0=now-t0,rms=-1;
   if(ana&&st.ctx&&st.ctx.state==='running'){try{ana.getFloatTimeDomainData(buf);var sum=0;for(var i=0;i<buf.length;i++)sum+=buf[i]*buf[i];rms=Math.sqrt(sum/buf.length)}catch(e){rms=-1}}
   if(rms>=0){
    if(rms>st.peak)st.peak=rms;
    if(el0<400){calib.push(rms)}else{
     if(floor===null){floor=calib.length?Math.min.apply(null,calib):0;thr=Math.max(.02,floor*3)}
     if(rms>thr){frames++;lastV=now;if(frames>=4)voiced=true}}
    if(voiced===true&&now-lastV>MTH.recSilenceMs){finish(true);return}
    if(voiced!==true&&el0>MTH.recNoVoiceMs){voiced=false;finish(true);return}
   }else if(el0>4000){finish(true);return}          /* 音量が測れない(解析が動かない)ときは、決めた長さ(4秒)で終わる。声が入ったかは分からない(voiced=null) */
   if(el0>MTH.recMaxMs){if(voiced===null&&rms>=0)voiced=false;finish(true)}},50);
  if(onLive)onLive()
 },function(){st.fin=true;onDone({blob:null,ms:0,voiced:false,err:'mic'})});
  setTimeout(function(){if(!st.stream&&!st.fin){st.fin=true;onDone({blob:null,ms:0,voiced:false,err:'mic'})}},12000)   /* タスク206: マイクが開かないまま12秒たったら先へ(「聞いています」を出したまま止まらない) */
 }catch(e){return null}
 return st}
/* タスク206: 録音が実際に始まった瞬間の合図(短い「ピッ」。表示の「聞いています」と同時)。マイクが開くまでの遅れ(許可・端末による)を、合図で正しく伝える。音を鳴らせたら true */
function mthBeep(){
 var T=MTH.start;if(!T||!T.beep)return false;
 var ok=false;try{ok=!!(typeof Snd!=='undefined'&&Snd.notes&&Snd.notes([[0,440*Math.pow(2,(T.midi-69)/12),T.len,'triangle',T.vol]]))}catch(e){}
 if(MT){MT.beeps=(MT.beeps||0)+1;if(MT.log)MT.log.push({beep:ok,t:performance.now()})}
 return ok}
function mthValid(r){return !!(r&&r.blob&&r.blob.size>=(MTH.flow==='read'?MTH.rec209.minBytes:MTH.recMinBytes)&&r.voiced!==false)}   /* タスク209: 本番(read)は短い一語の録音も通す(minBytes を低く) */
/* 録れた声を受けとる。空(無音・録れていない)なら、褒めずに「One more time.」で録り直し(上限 maxRetake 回)。上限を超えたら先へ(その声は使わない) */
function mthTakeDone(it,r){
 if(!MT)return;
 G.phase='idle';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}
 var k=it.key||'',ok=mthValid(r),sd=G.sid;
 MT.tries=MT.tries||{};MT.tries[k]=(MT.tries[k]||0)+1;
 if(MT.log)MT.log.push({take:k,ok:ok,n:MT.tries[k],size:r&&r.blob?r.blob.size:0,voiced:r?r.voiced:null,peak:r&&r.peak});
 if(!ok&&!(r&&r.err==='mic')&&MT.tries[k]<=MTH.maxRetake){   /* マイクが許可されていないとき(err=mic)は、録り直しを繰り返さず先へ */
 mthLine(MTH.lines.again,function(){if(G.sid===sd&&MT)gsAsk(it)});return}
 var f=it.take;it.take=null;if(f)f(ok?r:null);later(300,gsAfter)}
function mthTakeItem(k,npc){return {cue:gsStar(MTH.sent),i:null,text:MTH.sent,kind:'whole',npc:npc,key:k,take:function(r){mthStore(k,r)}}}
function mthRun(){
 MT={gs:GS,rec:{},saved:{},played:[],log:[],sync:[],step:'',busy:0,t:{}};
 try{if(typeof AZV!=='undefined'&&AZV){AZV.weak=MTH.weak;AZV.weakOn=true}}catch(e){}   /* 164: 1語の a・of は文中の弱形で読む */
 if(!GS.mtCard)mthCardInit();
 mthWarm();if(MTH.flow==='old')mthStepOld1();else mthStep1()}
function mthStep(s){MT.step=s;try{$m('sceneView').setAttribute('data-mth',s)}catch(e){}}
/* ===== タスク209: 紙を読む(お手本→真似る→重ね聞き→もう一度) ===== */
/* マイクを先に開いて待たせておく(録音はまだ始めない)。お手本が言い終わった瞬間に録音を始められる(getUserMedia の遅れで声の頭が欠けない)。
   開いた直後の約 calibMs は、静かなうちの雑音の量(floor)を測る。録音が終わったら閉じる(iPhone は、マイクが開いたままだと再生が小さくなることがある=実機未確認。重ね聞きの前に必ず閉じる) */
function mthRms(mo){
 if(!mo||!mo.ana||!mo.ctx||mo.ctx.state!=='running')return -1;
 try{mo.ana.getFloatTimeDomainData(mo.buf);var sum=0;for(var i=0;i<mo.buf.length;i++)sum+=mo.buf[i]*mo.buf[i];return Math.sqrt(sum/mo.buf.length)}catch(e){return -1}}
function mthMicOpen(){
 var mo={closed:false,fail:false,stream:null,ctx:null,ana:null,buf:null,floor:0,calib:[],cal:0,w:[],t0:Date.now()};
 function wake(){var w=mo.w;mo.w=[];w.forEach(function(f){try{f()}catch(e){}})}
 mo.wake=wake;
 try{
  if(!gsRecOK()){mo.fail=true;setTimeout(wake,0);return mo}
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
   if(mo.closed){try{stream.getTracks().forEach(function(t){t.stop()})}catch(e){}return}
   mo.stream=stream;mo.t0=Date.now();
   try{var AC=window.AudioContext||window.webkitAudioContext;if(AC){var cx=new AC();mo.ctx=cx;if(cx.state==='suspended'&&cx.resume)cx.resume();
    mo.ana=cx.createAnalyser();mo.ana.fftSize=1024;cx.createMediaStreamSource(stream).connect(mo.ana);mo.buf=new Float32Array(mo.ana.fftSize)}}catch(e){mo.ana=null}
   mo.cal=setInterval(function(){
    if(mo.closed){clearInterval(mo.cal);return}
    var r=mthRms(mo);if(r>=0)mo.calib.push(r);
    if(Date.now()-mo.t0>=MTH.rec209.calibMs){clearInterval(mo.cal);mo.cal=0;mo.floor=mo.calib.length?Math.min.apply(null,mo.calib):0}},50);
   wake()},function(){mo.fail=true;wake()})}
 catch(e){mo.fail=true;setTimeout(wake,0)}
 setTimeout(function(){if(!mo.stream&&!mo.fail&&!mo.closed){mo.fail=true;wake()}},12000)   /* 許可の画面が出たまま12秒たったら、止まらず先へ */
 if(MT)MT.mics=(MT.mics||0)+1;
 return mo}
function mthMicClose(mo){
 if(!mo||mo.closed)return;mo.closed=true;try{if(mo.cal)clearInterval(mo.cal)}catch(e){}
 try{if(mo.stream)mo.stream.getTracks().forEach(function(t){try{t.stop()}catch(e){}})}catch(e){}mo.stream=null;
 try{if(mo.ctx&&mo.ctx.close)mo.ctx.close()}catch(e){}mo.ctx=null;mo.ana=null}
/* 録音を「今」始める。声が入ったか(音量)を見て、話し終えて静かになったら終わる。onLive=録音が実際に始まった瞬間(表示を出す)。終わったら onDone({blob,ms,voiced,peak,err?}) */
function mthRecGo(mo,onLive,onDone){
 var R=MTH.rec209,st={fin:false,mr:null,parts:[],ty:'',t0:0,tm:0,peak:0,mo:mo},voiced=null,frames=0,lastV=0,thr=.02;
 function rel(){try{if(st.tm)clearInterval(st.tm)}catch(e){}st.tm=0;mthMicClose(mo)}
 function out(report,err){rel();if(!report)return;var b=null;try{if(st.parts.length)b=new Blob(st.parts,{type:st.ty})}catch(e){}
  onDone({blob:b&&b.size?b:null,ms:st.t0?Date.now()-st.t0:0,voiced:voiced,peak:Math.round(st.peak*1000)/1000,err:err||''})}
 function finish(report){
  if(st.fin)return;st.fin=true;var mr=st.mr;
  if(!mr||mr.state==='inactive'){out(report);return}
  var d=false;function once(){if(d)return;d=true;out(report)}
  mr.onstop=once;try{mr.stop()}catch(e){once()}setTimeout(once,st.parts.length?150:700)}
 st.abort=function(){st.fin=true;try{if(st.mr){st.mr.ondataavailable=null;st.mr.onstop=null;if(st.mr.state!=='inactive')st.mr.stop()}}catch(e){}st.parts=[];rel()};
 st.stop=function(){finish(true)};
 function begin(){
  if(st.fin)return;
  if(mo.fail||!mo.stream){st.fin=true;rel();onDone({blob:null,ms:0,voiced:false,peak:0,err:'mic'});return}
  try{var ty=gsRecTy(),mr=ty?new MediaRecorder(mo.stream,{mimeType:ty}):new MediaRecorder(mo.stream);st.mr=mr;st.ty=mr.mimeType||ty||'audio/mp4';
   mr.ondataavailable=function(e){if(e.data&&e.data.size)st.parts.push(e.data)};st.t0=Date.now();mr.start(100)}
  catch(e){st.fin=true;rel();onDone({blob:null,ms:0,voiced:false,peak:0,err:'rec'});return}
  thr=Math.max(.02,Math.min((mo.floor||0)*3,R.floorCap));
  if(MT&&MT.log)MT.log.push({rec209:1,t:performance.now(),thr:+thr.toFixed(4)});
  st.tm=setInterval(function(){
   if(st.fin)return;var now=Date.now(),el0=now-st.t0,rms=mthRms(mo);
   if(rms>=0){
    if(rms>st.peak)st.peak=rms;
    if(el0>=R.guardMs&&rms>thr){frames++;lastV=now;if(frames>=R.frames)voiced=true}   /* 録音を始めた直後(guardMs)は、お手本の残響を声と間違えない。録音そのものは最初から入っている */
    if(voiced===true&&now-lastV>R.silenceMs){finish(true);return}
    if(voiced!==true&&el0>R.noVoiceMs){voiced=false;finish(true);return}
   }else if(el0>8000){finish(true);return}   /* 音量が測れない端末は、決めた長さで終わる(声が入ったかは分からない=voiced は null) */
   if(el0>R.maxMs){if(voiced===null&&rms>=0)voiced=false;finish(true)}},50);
  if(onLive)onLive()}
 if(mo.stream||mo.fail)begin();else mo.w.push(begin);
 return st}
/* 録音中の表示(音ではなく目に見えるだけ。お手本・自分の声を邪魔しない)。マイクの絵＋ふちが点滅する丸。文字は出さない */
function mthRecCue(on){
 try{clearPanel();if(!on)return;var c=el('div','mtRec209');c.setAttribute('role','img');c.setAttribute('aria-label','mic');c.appendChild(el('i','ring'));c.appendChild(el('span','ic','🎤'));panel.appendChild(c)}catch(e){}}
function mthStep1(){   /* タスク209: 紙を読む。①先生「Listen, then copy me!」②お手本(紙の全文) ③言い終わった瞬間にマイクを開いて録音開始(2026-12-22夜: お手本の間はマイクを開かない=声が小さくならない) */
 mthStep('copy');mthCardSent();if(!MTH.rec209.noOv)mthOvWarm('after');   /* 2026-12-16: カールの練習は重ね聞きをしない(noOv)ので、重ね聞きの用意もしない */
 /* 2026-12-22夜(キング実機「カールの手紙のお手本の声が、いつもの場面より小さい」):
    声の大きさの設定は、ほかの場面のお手本と同じ(PREF.voice×volMul・Azure のゲインも同じ1か所)。違いは、この場面だけ「お手本が鳴っている間、マイク(getUserMedia)を開いていた」こと。
    スマホはマイクが開いている間、通話用の出力に切りかわって再生が小さくなる(上の注の iPhone と同じ。Android も同じ)。
    決まり: お手本と先生の一言が鳴っている間は、マイクを開かない(ほかの場面と同じ)。お手本が言い終わった瞬間に開いて、開きしだい録音を始める(mthRecRound)。 */
 var sd=G.sid;MT.rounds=0;MT.bad=0;MT.mic=null;
 later(MTH.rec209.leadMs,function(){if(!MT||G.sid!==sd)return;
  mthLine(MTH.lines.copy,function(){if(!MT||G.sid!==sd)return;
   var T=mthTeacher();who.textContent=T.en;spSay=true;MT.t.model0=performance.now();
   say(MTH.sent,T.rate,1.35,function(){spSay=false;if(!MT||G.sid!==sd)return;
    MT.t.model1=performance.now();mthRecRound('model')},T.sp)})})}   /* お手本の声が終わった callback の中で、そのまま録音を始める(later も間も挟まない) */
/* 録音の1回。why='model'(お手本の直後)|'again'(ボタン)|'retry'(空だった録り直し) */
function mthRecRound(why){
 var sd=G.sid;if(!MT)return;mthStep('rec');MT.rounds++;
 if(!MT.mic||MT.mic.closed)MT.mic=mthMicOpen();
 MT.rst=mthRecGo(MT.mic,function(){if(!MT||G.sid!==sd)return;MT.t.rec0=performance.now();MT.t.why=why;mthRecCue(true)},function(r){
  if(!MT||G.sid!==sd)return;MT.rst=null;MT.mic=null;mthRecCue(false);mthRecDone(r)})}
function mthRecDone(r){
 var sd=G.sid,ok=mthValid(r);
 if(MT.log)MT.log.push({take:'after',ok:ok,n:MT.rounds,size:r&&r.blob?r.blob.size:0,voiced:r?r.voiced:null,peak:r&&r.peak,err:r&&r.err||''});
 if(!ok){
  MT.bad=(MT.bad||0)+1;
  if(!(r&&r.err==='mic')&&MT.bad<=MTH.maxRetake){   /* 空(無音)のとき: 褒めずに「One more time.」→マイクをまた先に開いて録り直し(上限 maxRetake)。マイクが許可されないときは繰り返さず先へ */
   MT.mic=null;mthLine(MTH.lines.again,function(){if(MT&&G.sid===sd)mthRecRound('retry')});return}   /* 2026-12-22夜: 先生の「One more time.」が鳴っている間もマイクは開かない(声が小さくならないように)。言い終わってから開く */
  mthStore('after',null);later(300,mthFin);return}   /* 上限を超えたら、その声は使わず先へ(止まらない) */
 MT.bad=0;mthStore('after',r);
 if(MTH.rec209.noOv){later(MTH.rec209.beatMs,function(){if(MT&&G.sid===sd)mthFin()});return}   /* 2026-12-16(KING): 重ね聞きをやめた。話し終えたら一拍おいて、そのまま終わる(カールの小話へ) */
 later(MTH.rec209.beatMs,function(){   /* 一拍 → 先生の一言 → 重ね聞き(突然に鳴らさない) */
  if(!MT||G.sid!==sd)return;mthStep('cue');
  mthLine(MTH.lines.listen,function(){if(!MT||G.sid!==sd)return;later(MTH.rec209.cueMs,function(){if(!MT||G.sid!==sd)return;mthStep('ov');mthOverlay('after',mthAgain)})})})}
/* 重ね聞きのあと: 「もう一度発音する」。終わるボタンは無し。3秒(againMs)何も押されなければ自然に終わる(カールのお礼へ) */
function mthAgain(){
 var sd=G.sid;if(!MT)return;mthStep('again');clearPanel();
 var mo=MT.mic=mthMicOpen();   /* 押されたらすぐ録音を始められるよう、先にマイクを開いて待つ(重ね聞きの再生が終わってから開く) */
 var b=el('button','btn go again209');b.type='button';b.setAttribute('data-k','again');b.appendChild(el('span','tx','🎤 もう一度発音する'));var cd=el('i','cd');cd.style.animationDuration=MTH.rec209.againMs+'ms';b.appendChild(cd);panel.appendChild(b);
 var t0=Date.now(),tm=0;
 function endNow(){if(!MT||G.sid!==sd)return;if(MT.againTm){clearTimeout(MT.againTm);MT.againTm=0}b.disabled=true;mthMicClose(MT.mic);MT.mic=null;mthFin()}
 MT.againTm=tm=setTimeout(endNow,MTH.rec209.againMs);MT.againAt=t0;
 b.addEventListener('click',function(){
  if(!MT||G.sid!==sd||b.disabled)return;if(Date.now()-t0<MTH.rec209.againGuardMs)return;   /* 重ね聞きを飛ばしたタップが、そのままボタンに当たらないように */
  clearTimeout(tm);MT.againTm=0;b.disabled=true;MT.pressed=(MT.pressed||0)+1;stopSay();mthRecRound('again')})}
function mthFin(){later(300,function(){if(MT){mthMicClose(MT.mic);MT.mic=null;gsEnd()}})}   /* 終わるボタンは無い。重ね聞きのあと、3秒押されなければここへ(そのままカールの画面へ) */
/* ---- 以下 旧①〜⑥はタスク206でカールの流れから外した(将来の別場面用に部品だけ残す。MTH.flow==='old' のときだけ通る=常設テストだけ。本番は通らない) ---- */
function mthStepOld1(){   /* (旧)① ビフォー録音 */
 mthStep('before');mthCardSent();mthOvWarm('before');
 mthLine(MTH.lines.before,function(){gsPlayList([mthTakeItem('before',MTH.lines.before)],function(){mthOverlay('before',mthStep2)})})}
function mthStep2(){   /* ② 口の形の実演: 大きな口のパネル(下の枠)。カードには "you" */
 mthStep('show');mthCardWord('you',true);   /* 実演のあいだ、カードは語だけ(口は下の大きいパネルだけ) */
 clearPanel();
 var m=mthMouth('big');panel.appendChild(m.el);mthTap(m,'you');GS.mtBig=m;
 mthLine(MTH.lines.show,function(){
  MT.busy=1;mthSay(m,'you',MTH.rateDemo,function(){
   later(300,function(){who.textContent='Lulu';setMsgInstant(MTH.lines.again,'Lulu');
    mthSay(m,'you',MTH.rateDemo,function(){MT.busy=0;mthWait(mthStep3)})})})})}
function mthStep3(){   /* ③ "you" の口まね(合宿の発音の流れ。点数は出ない) */
 mthStep('you');GS.mtBig=null;mthCardWord('you');   /* カードの語に小さい口(タップで口をもう一度) */
 gsPlayList([{cue:'*you*',i:null,text:'you',kind:'word',npc:MTH.lines.you}],function(){later(300,mthStep4)})}
function mthStep4(){   /* ④ 1語ずつ: カード＋お手本(you・cube は小さい口も)＋口まね */
 mthStep('words');
 mthLine(MTH.lines.words,function(){
  (function next(k){
   if(k>=MTH.words.length){later(300,mthStep5);return}
   var w=MTH.words[k],m=mthCardWord(w);MT.wi=k;clearPanel();gsBig(w);
   var go=function(){gsPlayList([{cue:'*'+w+'*',i:null,text:w,kind:'word'}],function(){later(250,function(){next(k+1)})})};
   if(m)mthSay(m,w,MTH.rateWord,go);
   else{spSay=true;say(w,MTH.rateWord,1.35,gd(function(){spSay=false;later(MTH.gapMs+50,go)}))}})(0)})}
function mthStep5(){   /* ⑤ アフター録音 */
 mthStep('after');mthCardSent();clearPanel();mthOvWarm('after');
 mthLine(MTH.lines.after,function(){gsPlayList([mthTakeItem('after',MTH.lines.after)],function(){mthOverlay('after',mthStep6)})   /* タスク204: 録った直後に、先生ルル(左)と自分の声(右)を重ねて自動で流す(overlay.js)。タップで飛ばせる */})}
function mthStep6(){   /* ⑥ 聞き比べ: ビフォー→アフターを続けて再生。ボタンでいつでも聞き直せる。点数・合否は出さない。アフターが録れていない(空)ときは褒めない */
 mthStep('cmp');mthCardSent();clearPanel();
 mthLoad(function(rec){
  if(!MT)return;
  if(!mthValid(rec.before))rec.before=null;if(!mthValid(rec.after))rec.after=null;
  MT.cmp=rec;
  var box=el('div','mtCmp'),bb=el('button','btn sub','▶ Before'),ba=el('button','btn sub','▶ After'),ok=el('button','btn go','OK');
  [bb,ba,ok].forEach(function(b){b.type='button'});bb.setAttribute('data-k','before');ba.setAttribute('data-k','after');
  if(!rec.before)bb.disabled=true;if(!rec.after)ba.disabled=true;
  var row=el('div','row');row.appendChild(bb);row.appendChild(ba);box.appendChild(row);ok.hidden=true;box.appendChild(ok);panel.appendChild(box);
  var auto=true;
  bb.addEventListener('click',function(){if(auto)return;stopSay();mthPlay(rec.before,bb)});
  ba.addEventListener('click',function(){if(auto)return;stopSay();mthPlay(rec.after,ba)});
  ok.addEventListener('click',function(){ok.disabled=true;mthStopPlay();gsEnd()});
  function done(){auto=false;ok.hidden=false}
  if(!rec.after){   /* アフターが無い: 褒めない。ビフォーだけ聞けるようにして、先へ */
   MT.noPraise=1;mthLine(MTH.lines.skip,function(){if(rec.before)mthLine(MTH.lines.cmp,function(){mthPlay(rec.before,bb,done)});else done()});return}
  if(!rec.before){mthLine(MTH.lines.cmp2,function(){mthPlay(rec.after,ba,function(){mthLine(MTH.lines.react,done)})});return}
  mthLine(MTH.lines.cmp,function(){mthPlay(rec.before,bb,function(){
   mthLine(MTH.lines.cmp2,function(){mthPlay(rec.after,ba,function(){
    mthLine(MTH.lines.react,done)})})})})})}
/* camp.js から: ビフォー/アフターの項目(take)が判定を終えたら、録れた声を受けとって先へ(合否は見せない) */
function mthTakeEnd(it){
 G.phase='idle';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}
 gsRecTake(function(r){mthTakeDone(it,r&&r.blob?{blob:r.blob,ms:r.ms,voiced:null}:null)})}
/* camp.js から(認識を使う経路のとき=録音だけの聞き取りが使えない端末): ビフォー/アフターで聞き取れなかったとき。録れた声があればそれを受けとる。
   なければもう一度聞く(2回目も聞き取れなければ受けとって、空なら録り直しの上限まで) */
function mthNoRes(it){
 G.phase='gsfail';G.tries=0;if(G.mute){try{G.mute()}catch(e){}}
 MT.nr=(MT.nr||0)+1;var sd=G.sid;
 gsRecTake(function(r){if(G.sid!==sd)return;
  if((r&&r.blob&&r.blob.size>2000)||MT.nr>=2){MT.nr=0;mthTakeDone(it,r&&r.blob?{blob:r.blob,ms:r.ms,voiced:null}:null)}
  else gsAsk(it)})}
function mthOff(){if(MT&&MT.wait){clearTimeout(MT.wait.id)}if(MT){try{if(MT.againTm)clearTimeout(MT.againTm)}catch(e){}try{if(MT.rst)MT.rst.abort()}catch(e){}mthMicClose(MT.mic)}mthStopPlay();if(typeof mthOvStop==='function')mthOvStop();MT=null;try{if(typeof AZV!=='undefined'&&AZV)AZV.weakOn=false}catch(e){}
 ['mtBg','mtTch'].forEach(function(id){var o=document.getElementById(id);if(o&&o.parentNode)o.parentNode.removeChild(o)});try{var sv=$m('sceneView');if(sv){sv.classList.remove('mth');sv.removeAttribute('data-mth')}}catch(e){}}
