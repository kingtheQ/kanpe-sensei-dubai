/* ===== 未来の声の水晶(試作。キング 2026-12-15「試作まで作ってください」) =====
   流れ: (1)(2) 旅の3日目からの夢で、賢者が「未来の声の水晶が、ほしいかい？」と聞く。「ほしい」なら、その夢の中で宣言の日本語5文を声に残し
             (前の版のオープニングで残した声があれば それを使う)、水晶をくれて、声のしくみの読みこみと声作りを裏で始める。
             ダウンロードするかは聞かない。％も出さない。プレイヤーはそのまま旅を続ける(KING 2026-12-15)
             アプリを閉じて止まった分は、次に開いたときに続きから作る(3回続けて止まったら「作れなかった」)
         (3) もらって約3分たち、声ができあがっていたら、次に地図にもどったときに、ルルが「カバンが光ってる！」(できていなければ、できてから)→ とり出す → ▶ 水晶をなでる / 水晶をしまう
             作れなかったら(空き・通信など)、ルルが「水晶、何も言わないね」。次に眠った夢で、賢者が「もういちど チャレンジしてみますか？」
             → その場で「1〜2分お待ちください」と％(戻らない・ボタン固定)→ できたら その場で聞ける。だめなら賢者「水晶は 復活しなかった」で目がさめる
         (4) ルルのポケット(地図の 🎒)で、▶ 水晶をなでる・水晶を消す(「…は削除されます。削除しますか？」の確認つき)
   声の扱い(必須):
     1. 日本語の声・できた英語の声は、この端末の IndexedDB(kanpe-crystal-v1)だけに置く。送り先はない。
        このファイルに fetch / XMLHttpRequest / sendBeacon / WebSocket は無い。
        声を作る部品(../ptts/ = pocket-tts-js 0.1.0, MIT)が取りに行くのは、声のしくみのファイル(モデル・ONNX Runtime)だけ。声は Worker に渡すだけで、外には出ない。
        作り方の改善(手本をゆっくり・間と伸ばしで毎分150語。2026-12-16)の計算は、同じサイトの ../lab/myvoice-en/core.js(計算だけ。通信・録音・保存はしない)。声はここでも端末の中だけ。
     2. ポケットの「水晶を消す」(と点検モードの欄)で、日本語の声・水晶の声・声のしくみのファイル(Cache Storage)・水晶の印が消える。
        せってい「こえの きろくを けす」は 238 でキングの文言(比べる記録だけ消す)に合わせてあるので、ここにはつながない。
     3. 16さい未満(ルルが聞く)は声を残さない。水晶の中身は賢者の声のお手本になる(計画書 v1 のおすすめ)。
     4. 作れなかったときに、賢者の声には切りかえない(KING 実機 2026-12-15)。％は戻らない。
   画面に「録音」「テスト」「測定」は出さない(116 と同じ)。 */
var CRYS=(function(){
 var DBN='kanpe-crystal-v1',STO='c',CAP=25000,PCACHE='pocket-tts-js-v1';
 var EN=/*CRYSEN*/[],JP=/*CRYSJP*/[];   /* 宣言A(1・2・7・8・9文目)。build.py が window_data.DECL_SENT から入れる */
 var TEXT=EN.join(' ');
 var IMP=function(u){return import(u)};   /* 声を作る部品の読みこみ(同じサイトの ../ptts/ だけ。恒常テストはここを作り物に差しかえる) */
 var LK=0,LET={busy:0},LOV=false,LSID=null,STORE=null,HAS={ja:false,fut:false},FUT=null,ST={ph:'idle',pct:0},LS=[],REC=null,NR=0,CUR=null,MK=0;
 var LU_PAPER='文章を、伝わるようにゆっくり声に出して読んでね。（声はこのスマホの中だけに記録されます）';
 /* 2026-12-21夜(キング「誓いと同じ英文を水晶でもう一度宣言させるのはくどい」): 水晶の場面は日本語の録音だけ。英語のビフォーは旅立ちの誓い(sage_decl)で DREC が残した声を使う。
    日本語の録音の文は、英語・発音の豆知識に差しかえる予定(キングの判定待ち)。差しかえ口: window_data.CRYS_JP_TEXT(文の並び)・CRYS_LU(ルルの合いの手)。
    None のあいだは今までの文(宣言Aの日本語5文・LU_PAPER)のまま。恒常テスト tour-src/tests/test_crystal1221.py */
 var JPT=/*CRYSJPT*/null,LUT=/*CRYSLU*/null;if(JPT&&JPT.length)JP=JPT;if(LUT)LU_PAPER=LUT;   /* 日本語の宣言の画面でのルルの一言(夢の中も外も同じ。KING 2026-12-16) */
 var RULE_JP='「● 声を のこす」を押したら、上の5文を読んでね。25秒たつと、じどうで とまるよ。';
 if(JPT&&JPT.length)RULE_JP='「● 声を のこす」を押したら、上の文を読んでね。25秒たつと、じどうで とまるよ。';
 function st(){try{if(!save.crys||typeof save.crys!=='object')save.crys={};return save.crys}catch(e){return {}}}
 function keep(){try{storeSave()}catch(e){}}
 function vol(){return Math.max(0,Math.min(1,(typeof PREF!=='undefined'&&PREF.voice!=null?PREF.voice:100)/100))}
 function micOk(){try{return typeof MediaRecorder!=='undefined'&&!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)&&!(typeof PREF!=='undefined'&&PREF.silent)}catch(e){return false}}
 /* Android の Chrome は webm(opus) を先に。mp4 で録ると声を作る前の読みこみ(decodeAudioData)で失敗する機種がある。iPhone(Safari)は mp4 のまま */
 function chromeLike(){try{return !!window.chrome||/Android/i.test(navigator.userAgent||'')}catch(e){return false}}
 function typ(){var L=chromeLike()?['audio/webm;codecs=opus','audio/webm','audio/mp4','audio/ogg;codecs=opus']:['audio/mp4','audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus'];try{for(var i=0;i<L.length;i++)if(MediaRecorder.isTypeSupported(L[i]))return L[i]}catch(e){}return ''}

 /* ---- 端末内の保存(IndexedDB) ---- */
 function idb(fn,fail){var called=false;function bad(){if(!called){called=true;if(fail)fail()}}
  try{var q=indexedDB.open(DBN,1);q.onupgradeneeded=function(){try{q.result.createObjectStore(STO)}catch(e){}};
   q.onsuccess=function(){var db=q.result;try{fn(db,function(){try{db.close()}catch(e){}})}catch(e){try{db.close()}catch(e2){}bad()}};q.onerror=bad;q.onblocked=bad}catch(e){bad()}}
 function get(k,cb){idb(function(db,close){var tx=db.transaction(STO,'readonly'),r=tx.objectStore(STO).get(k),v=null;r.onsuccess=function(){v=r.result||null};
   tx.oncomplete=function(){close();cb(v)};tx.onerror=tx.onabort=function(){close();cb(null)}},function(){cb(null)})}
 /* 声を作るあいだ画面を消さない(Android は画面が消えると作るのが止まる)。消えないようにするだけで、表示は変えない */
 var WL=null,WG=0;function wakeOn(){try{if(navigator.wakeLock&&!WL){var g=++WG;WL='p';navigator.wakeLock.request('screen').then(function(w){if(g===WG&&WL==='p')WL=w;else try{w.release()}catch(e){}},function(){if(g===WG)WL=null})}}catch(e){WL=null}}
 function wakeOff(){WG++;try{if(WL&&WL!=='p')WL.release()}catch(e){}WL=null}
 /* スマホの空きが少ないとき、ブラウザが勝手に録音を消さないようにたのむ(Chrome は聞かずに決める) */
 function keepStore(){try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().then(function(){},function(){})}catch(e){}}
 function put(k,v,cb){if(k==='ja')keepStore();idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).put(v,k);
   tx.oncomplete=function(){close();HAS[k]=true;if(cb)cb(true)};tx.onerror=tx.onabort=function(){close();if(cb)cb(false)}},function(){if(cb)cb(false)})}
 function refresh(cb){get('ja',function(a){HAS.ja=!!(a&&a.buf);get('fut',function(b){HAS.fut=!!(b&&b.buf);FUT=b&&b.buf?{gen:b.gen,ms:b.ms}:null;STORE=true;if(cb)cb()})})}
 (function probe(){var done=false;setTimeout(function(){if(!done){done=true;if(STORE===null)STORE=false}},3000);
  try{if(typeof indexedDB==='undefined'){STORE=false;return}}catch(e){STORE=false;return}
  refresh(function(){done=true})})();
 /* 全部消す(ルルのポケットの「水晶を消す」): 日本語の声・水晶の声・声のしくみのファイル・水晶をもらった印。
    作っている途中なら止める(MK を進めて、あとから届いた声は残さない) */
 function clearAll(cb){MK++;stopPlay();HAS={ja:false,fut:false};FUT=null;ST={ph:'idle',pct:0};note();
  try{var s=st();['jd','ok','got','gt','bag','quiet','mk','no','cl','n','rm','tune'].forEach(function(k){delete s[k]});keep()}catch(e){}
  try{LK++;LET.busy=0;LOV=false;LSID=null}catch(e){}
  try{pocketBtn()}catch(e){}
  try{if(typeof caches!=='undefined')caches.delete(PCACHE)}catch(e){}
  idb(function(db,close){var tx=db.transaction(STO,'readwrite'),os=tx.objectStore(STO);os.delete('ja');os.delete('fut');os.delete('cv');os.delete('cvb');
   tx.oncomplete=tx.onerror=tx.onabort=function(){close();if(cb)cb()}},function(){if(cb)cb()})}

 /* ---- 声を残す(マイクは押したときだけ開き、止めたらすぐ閉じる) ---- */
 function relS(s){try{if(s)s.getTracks().forEach(function(t){try{t.stop()}catch(e){}})}catch(e){}}
 function drop(){NR++;var r=REC;REC=null;if(!r)return;clearTimeout(r.tm);try{r.mr.ondataavailable=null;r.mr.onstop=null;if(r.mr.state!=='inactive')r.mr.stop()}catch(e){}relS(r.stream);r.parts=null}
 function recStart(ok,ng,auto){
  if(!micOk()){ng();return}drop();var n=NR;
  try{navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
   if(n!==NR){relS(stream);return}
   try{var ty=typ(),mr=ty?new MediaRecorder(stream,{mimeType:ty}):new MediaRecorder(stream),r={stream:stream,mr:mr,parts:[],ty:mr.mimeType||ty||'audio/mp4',t0:Date.now(),sid:G.sid,tm:0};
    mr.ondataavailable=function(e){if(e.data&&e.data.size&&r.parts)r.parts.push(e.data)};
    REC=r;mr.start(100);r.tm=setTimeout(function(){if(REC===r&&auto)auto()},CAP);ok()}
   catch(e){relS(stream);ng()}},function(){ng()})}catch(e){ng()}}
 function recStop(cb){var r=REC;NR++;REC=null;if(!r){cb(null);return}clearTimeout(r.tm);var fin=false;
  function done(){if(fin)return;fin=true;relS(r.stream);var b=null;try{if(r.parts&&r.parts.length)b=new Blob(r.parts,{type:r.ty})}catch(e){}r.parts=null;
   if(!b||!b.size){cb(null);return}
   try{b.arrayBuffer().then(function(buf){cb({buf:buf,type:r.ty,ms:Date.now()-r.t0,ts:Date.now()})},function(){cb(null)})}catch(e){cb(null)}}
  r.mr.onstop=done;try{if(r.mr.state!=='inactive')r.mr.stop();else done()}catch(e){done()}setTimeout(done,700)}
 setInterval(function(){try{if(REC&&(REC.ov?!document.querySelector('.crysov'):(G.sid!==REC.sid||G.view!=='scene')))drop()}catch(e){}},700);   /* ov=地図の上の重ね画面(作り直しの読み直し 2026-12-22)で残している声: 重ね画面が閉じたら閉じる */   /* 場面をはなれたら、マイクを閉じる */

 /* ---- 水晶の英語の速さ ----
    声を作る部品(ptts)には速さの指定がなく、速さは「声の元の録音の話しぶり」と生成モデルで決まる(日本語を速く録ると英語も速くなる)。
    そこで鳴らすとき、できた声の長さ(ms)と文の語数から毎分の語数を出し、WPM_T をこえていたら playbackRate で WPM_T に落とす(下限 .6)。165 は、前の試作の約13秒(36語)と同じ速さ。
    遅い声は速くしない。すでにできている声にも効く(作り直し不要)。WPM_T はここ1か所 */
 var WPM_T=165;
 /* 水晶の英語を、自然な速さで作る(KING 実機の聞き比べ 2026-12-16: 3回とも改善版のほうが抑揚がついて自然)。計算は ../lab/myvoice-en/core.js(計算だけの部品。同じサイト)。
    ① 作る前: 日本語の声の手本を、音の高さを変えずに STRETCH_T 倍ゆっくりにする(prepRef)。声のモデルは手本の話しぶりをまねるので、早口の手本から早口の英語ができるのを防ぐ
    ② 作ったあと: 文の区切りの間を長くし、声を最大1.25倍に伸ばして、話している部分を毎分 PACE_T 語へ寄せる(paceOut。遅い声は速くしない)
    ②を入れた声(pace=1)は長さがもう整っているので、鳴らすとき再生を遅くしない(fitRate は1を返す)。以前に作った声(pace なし)は、これまでどおり WPM_T で落とす
    core.js が読みこめないときだけ、①②なしで作る(これまでと同じ。声は作れる) */
 var STRETCH_T=1.3,PACE_T=150;
 function mvLoad(cb){var d=0;function fin(v){if(d)return;d=1;cb(v)}
  try{if(window.MVCORE){fin(window.MVCORE);return}
   var s=document.createElement('script');s.src=new URL('../lab/myvoice-en/core.js',location.href).href;
   s.onload=function(){fin(window.MVCORE||null)};s.onerror=function(){fin(null)};document.head.appendChild(s);
   setTimeout(function(){fin(window.MVCORE||null)},8000)}catch(e){fin(null)}}
 /* ===== 作り直し(直しパック 2026-12-22・キング新設計) =====
    水晶を聞いたあと、ルルが「キングの声に聞こえる？」と聞く。「にてない／抑揚がない／はやすぎる／おそすぎる」なら作り直せる。
    水晶は合計3こまで(最初の1こ＋作り直し2回。キング「3回までで、3回目の時に賢者がこれが最後の水晶玉のプレゼントだ、と伝えてからあげるの」)。
    3こめは、わたす前に賢者が「これが最後の水晶玉のプレゼントだ」と言う。
    作り直しのたびに変えるもの(REMK の1か所。画面にも同じ内容を出す):
      voice=声のもと(日本語の5文)を読み直す / flat=気持ちをこめて読み直す＋手本をのばす量を 1.3→1.15倍 /
      fast=話す速さの目安を 毎分150→130語 / slow=手本をのばさない(1.3→1.0倍)＋目安を 毎分170語
    声を作るしくみ(Pocket TTS)は作るたびに乱数を使うので、同じ設定でも毎回すこし違う声になる(同じ声がそのまま返ることはない)。
    前の水晶は、新しいのができるまで消さない(作り直しに失敗しても聞ける。失敗した回は数えない)。
    印は save.crys の n(できた水晶の数)・rm(たのんだ作り直し {why,ok})・tune(作り方 {st,pace})。声は今までどおり端末の IndexedDB だけ。賢者の声での代用はしない。 */
 var NMAX=3;
 var REMK={voice:{rec:1,lab:'声が にてない',say:'声のもとを取りかえよう。日本語の5文を、ふだん話す声で、はっきり読み直してね。',tip:'ふだん話す声で、はっきり。静かな場所で、マイクに近づいて。',chg:function(u){return '声のもと(日本語の5文)を読み直します。'}},
  flat:{rec:1,st:1.15,lab:'抑揚がない',say:'上げ下げをつけよう。日本語の5文を、気持ちをこめて読み直してね。',tip:'大げさなくらい、声の高さを上げ下げして。大事なことばは強く。',chg:function(u){return '声のもとを、気持ちをこめて読み直します。手本をのばす量を '+u.st+'倍 → 1.15倍 にへらします(読んだときの上げ下げを残すため)。'}},
  fast:{pace:130,lab:'はやすぎる',say:'ゆっくりにしよう。声のもとはそのままで、話す速さを下げるね。',chg:function(u){return '話す速さの目安を 毎分'+u.pace+'語 → 130語 に下げます。'}},
  slow:{pace:170,st:1,lab:'おそすぎる',say:'少し速くしよう。声のもとはそのままで、のばさずに作るね。',chg:function(u){return '手本をのばすのをやめます('+u.st+'倍 → 1倍)。話す速さの目安は 毎分'+u.pace+'語 → 170語。'}}};
 /* 2026-12-23 キング「おすすめどおり」: 日本語の録音の文が差しかえ口(CRYS_JP_TEXT)の文になったので、作り直しの説明の「日本語の5文」は「日本語の文」と言う(差しかえ口が null なら今までどおり) */
 if(JPT&&JPT.length){['voice','flat'].forEach(function(k){REMK[k].say=REMK[k].say.replace('日本語の5文','日本語の文')});(function(c0){REMK.voice.chg=function(u){return c0(u).replace('日本語の5文','日本語の文')}})(REMK.voice.chg)}
 function cnt(){var s=st();return s.n||(HAS.fut?1:0)}
 function pend(){var r=st().rm;return !!(r&&!r.ok)}
 function tune(){var u=st().tune||{};return {st:u.st||STRETCH_T,pace:u.pace||PACE_T}}
 function wordsN(){var n=0,i,t=String(TEXT||'').split(/\s+/);for(i=0;i<t.length;i++)if(t[i])n++;return n}
 function wpmOf(c){return(c&&c.ms>0)?wordsN()/(c.ms/60000):0}
 function fitRate(c){if(!c||c.gen!=='pocket'||c.pace)return 1;var w=wpmOf(c);return w>WPM_T?Math.max(.6,Math.round(WPM_T/w*100)/100):1}

 /* ---- 鳴らす(端末内の blob: だけ) ---- */
 function stopPlay(){var o=CUR;CUR=null;if(!o)return;try{if(o.au)o.au.pause()}catch(e){}try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}try{if(o.stop)o.stop()}catch(e){}}
 function playClip(c,cb){var o={},fin=false;stopPlay();CUR=o;
  function end(){if(fin)return;fin=true;try{if(o.url)URL.revokeObjectURL(o.url)}catch(e){}if(CUR===o)CUR=null;if(cb)cb()}
  try{o.url=URL.createObjectURL(new Blob([c.buf],{type:c.type}));o.au=new Audio(o.url);o.au.volume=vol();o.au.onended=end;o.au.onerror=end;
   var fr=fitRate(c);if(fr<1){try{o.au.preservesPitch=true;o.au.webkitPreservesPitch=true}catch(e){}try{o.au.playbackRate=fr}catch(e){}}   /* 水晶の英語は、毎分 WPM_T 語をこえたら、その速さに落として鳴らす(声の高さは変えない) */
   var p=o.au.play();if(p&&p.catch)p.catch(end);setTimeout(end,Math.min(60000,(c.ms||15000)/fr+2500))}catch(e){end()}}
 function playKey(k,cb){get(k,function(c){if(c&&c.buf)playClip(c,cb);else if(cb)cb()})}
 /* 賢者の声のお手本(16さい未満だけ)。1文ずつ(賢者の声は長い文で字幕だけになるため。222) */
 function playSage(cb){var i=0,o={stop:function(){i=99;try{stopSay()}catch(e){}}};stopPlay();CUR=o;
  function nx(){if(CUR!==o||i>=EN.length){if(CUR===o)CUR=null;if(cb)cb();return}var t=EN[i++];try{say(t,.9,.8,function(){setTimeout(nx,350)},'sage')}catch(e){nx()}}nx()}

 /* ---- 声を作る(スマホの中。../ptts/ を必要なときだけ読みこむ) ---- */
 function on(fn){LS.push(fn)}
 function note(){if(ST.ph==='load'||ST.ph==='make')wakeOn();else wakeOff();LS.slice().forEach(function(f){try{f(ST)}catch(e){}})}
 function trim(x,sr){var th=.02,a=0,b=x.length-1;while(a<x.length&&Math.abs(x[a])<th)a++;while(b>a&&Math.abs(x[b])<th)b--;
  a=Math.max(0,a-Math.floor(sr*.1));b=Math.min(x.length,b+Math.floor(sr*.2));return x.subarray(a,b)}
 function decode(c,cb){var C=window.AudioContext||window.webkitAudioContext;if(!C){cb(null);return}var ac=null;
  try{ac=new C()}catch(e){cb(null);return}
  function fin(v){try{ac.close()}catch(e){}cb(v)}
  try{var p=ac.decodeAudioData(c.buf.slice(0),function(b){fin(b)},function(){fin(null)});if(p&&p.catch)p.catch(function(){fin(null)})}catch(e){fin(null)}}
 function mono(b){var n=b.length,x=new Float32Array(n),ch=b.numberOfChannels,i,k;for(k=0;k<ch;k++){var d=b.getChannelData(k);for(i=0;i<n;i++)x[i]+=d[i]/ch}return x}
 var EXPB=146e6,EXPS=13;   /* 声のしくみの合計(約146MB)と、できる英語の長さ(約13秒)の見こみ */
 /* 止まった声作りの見はり(2026-12-16 KING 実機「カバンの中で光をためている」のまま聞けない)。
    声を作る部品(Worker)が落ちたり、読みこみが止まったりすると、知らせ(進み具合・声のかけら)が来ないまま待ちつづけていた。
    画面が見えているあいだに STALL ミリ秒、何の知らせもなければ、部品を閉じて「作れなかった」にする(ルルの「何も言わないね」→ 次の夢で賢者がもういちど)。
    画面が消えている・アプリの裏にいる時間は数えない(Android はその間止まるため)。1回の見回りで数えるのは最大10秒(眠っていた時間を数えないため) */
 var STALL=180000,STL=0,WLAST=0,KILL=null;
 function beat(){STL=0}
 function hidden(){try{return document.visibilityState==='hidden'}catch(e){return false}}
 function watch(){try{if(ST.ph!=='load'&&ST.ph!=='make'){STL=0;WLAST=0;return}
  var now=Date.now();if(!WLAST){WLAST=now;return}var d=Math.min(10000,Math.max(0,now-WLAST));WLAST=now;
  if(hidden())return;STL+=d;if(STL>=STALL&&KILL){var k=KILL;KILL=null;k()}}catch(e){}}   /* 声のしくみの合計(約146MB)と、できる英語の長さ(約13秒)の見こみ */
 function make(force){
  if(ST.ph==='load'||ST.ph==='make')return;
  if(HAS.fut&&!force)return;
  /* ％は読みこみ0〜80・作る80〜99・できたら100 の1本。戻らない(KING 実機 2026-12-15)。
     ファイルは1つずつ読みこむので、合計は先に約146MB(INT8 5本)と置く。残り時間は読みこみの速さから出す */
  var t0=Date.now(),P=0,my=++MK,TTS=null,TU=tune();ST={ph:'load',pct:0,eta:-1,t0:t0};STL=0;WLAST=0;note();
  KILL=function(){if(!live())return;MK++;try{if(TTS)TTS.destroy()}catch(e){}try{delete st().mk;keep()}catch(e){}ST={ph:'fail',pct:0,why:'stall'};note()};
  /* 作っている途中の印。途中でページが閉じたら、次に開いたとき「作れなかった」にする(Android で同じ所で落ちつづけないように) */
  try{var s0=st();s0.mk=(s0.mk||0)+1;keep()}catch(e){}
  function live(){return my===MK}
  function prog(ph,pct,eta){if(!live())return;beat();P=Math.max(P,Math.min(99,Math.floor(pct)));ST={ph:ph,pct:P,eta:eta,t0:t0};note()}
  function fail(why){if(!live())return;try{delete st().mk;keep()}catch(e){}ST={ph:'fail',pct:0,why:String(why||'')};note()}
  get('ja',function(c){
   if(!c||!c.buf){fail('nojp');return}
   decode(c,function(b){
    if(!b){fail('decode');return}
    var pcm=trim(mono(b),b.sampleRate),sr=b.sampleRate,tot={},got={},tts=null,tl=0,ll=0;
    if(pcm.length<sr*1.5){fail('short');return}
    var url;try{url=new URL('../ptts/index.js',location.href).href}catch(e){fail('url');return}
    mvLoad(function(MV){
    if(!live())return;beat();
    var ref=pcm,rr=sr,pre=0;   /* ① 手本をゆっくりに(音の高さは変えない) */
    if(MV){try{var pp=MV.prepRef(pcm,sr,TU.st);if(pp&&pp.pcm&&pp.pcm.length>0){ref=pp.pcm;rr=pp.rate;pre=1}}catch(e){ref=pcm;rr=sr;pre=0}}
    IMP(url).then(function(m){
     if(!live())return;
     tts=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});TTS=tts;
     return tts.load(function(p){if(live())beat();if(p&&p.label&&p.total){tot[p.label]=p.total;got[p.label]=p.loaded||0;var T=0,L=0,k;for(k in tot){T+=tot[k];L+=got[k]}
       T=Math.max(T,EXPB);var now=Date.now(),eta=-1;if(!tl){tl=now;ll=L}else if(now-tl>=3000&&L>ll){eta=Math.round((T-L)*(now-tl)/(L-ll)/1000)}
       prog('load',L*80/T,eta)}})
      .then(function(){prog('make',80,-1);return tts.cloneVoice(ref,{inputSampleRate:rr})})
      .then(function(v){var ch=[],sec=0,m0=Date.now();return tts.generate(TEXT,{voice:v,onChunk:function(a){ch.push(new Float32Array(a));sec+=a.length/(tts.sampleRate||24000);
        var f=Math.min(1,sec/EXPS),dt=(Date.now()-m0)/1000;prog('make',80+19*f,f>.05?Math.max(0,Math.round(dt*(1-f)/f)):-1)}}).then(function(met){
        if(!live()){try{tts.destroy()}catch(e){}return}
        var sr2=tts.sampleRate||24000,blob=null,ms=0,pace=0;   /* ② 間を足し、最大1.25倍に伸ばして毎分 PACE_T 語へ */
        if(MV){try{var pr=MV.paceOut(MV.concat(ch),sr2,wordsN(),TU.pace);if(pr&&pr.pcm&&pr.pcm.length>0){blob=m.chunksToWavBlob([pr.pcm],sr2);ms=Math.round(pr.pcm.length/sr2*1000);pace=1}}catch(e){blob=null;pace=0}}
        if(!pace){blob=m.chunksToWavBlob(ch,sr2);ms=Math.round(((met&&met.audioDuration)||0)*1000)}
        return blob.arrayBuffer().then(function(buf){return new Promise(function(ok){put('fut',{buf:buf,type:'audio/wav',ms:ms,ts:Date.now(),gen:'pocket',pace:pace,pre:pre,rtfx:met&&met.rtfx},ok)})}).then(function(saved){
         try{tts.destroy()}catch(e){}
         if(!live()){try{idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).delete('fut');tx.oncomplete=tx.onerror=tx.onabort=function(){close()}})}catch(e){}return}
         if(!saved){fail('save');return}
         KILL=null;HAS.fut=true;FUT={gen:'pocket',ms:ms};var s2=st();s2.ok=1;delete s2.mk;if(s2.rm&&!s2.rm.ok){s2.n=Math.min(NMAX,(s2.n||1)+1);s2.rm.ok=1}else if(!s2.n)s2.n=1;keep();ST={ph:'done',pct:100,rtfx:met&&met.rtfx,gen:met&&met.genTime};note()})})})
    }).catch(function(e){try{if(tts)tts.destroy()}catch(x){}fail(e&&e.message)})
    })})})}

 /* 作れなかった理由を、ふつうのことばで(賢者の声には切りかえない。KING 2026-12-15) */
 function why2jp(w){w=String(w||'');
  if(w==='nojp')return '日本語の声が見つかりませんでした。';
  if(w==='decode')return '日本語の声を、このスマホで読みとれませんでした。';
  if(w==='short')return '日本語の声が短すぎました(1.5秒より長く話してね)。';
  if(w==='save'||/quota/i.test(w))return 'スマホの空きが足りなくて、声を残せませんでした。';
  if(w==='stall')return '声を作る部品が、とちゅうで止まったままになりました(3分 何も進まなかった)。';
  if(w==='stopped')return 'アプリが3回つづけて、作るとちゅうで閉じました。';
  if(/memory|allocat|RangeError|out of/i.test(w))return 'スマホのメモリが足りなくて、とちゅうで止まりました。ほかのアプリを閉じてから作ってね。';
  if(w==='url'||/fetch|network|import|load|40\d|50\d|Failed/i.test(w))return '声のしくみを読みこめませんでした。通信(Wi-Fi)を確かめてね。';
  return '声を作るとちゅうで止まりました。'}

 /* ---- 場面の共通(ホテルの部屋 roomRest と同じ作り。会話の型は使わない) ---- */
 function css(){if(document.getElementById('crys245css'))return;var s=document.createElement('style');s.id='crys245css';
  s.textContent='.crys{margin:6px auto;max-width:420px;box-sizing:border-box;max-height:calc(100% - 12px);overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding:10px 12px;border:2px solid #b9a7ff;border-radius:10px;background:rgba(24,20,56,.92);color:#fff;font-size:14px;line-height:1.5}'+
   '.crys h4{margin:0 0 6px;font-size:15px;color:#ffe9a8;display:flex;align-items:center;gap:8px}.crys .gem{display:inline-block;width:16px;height:20px;background:linear-gradient(160deg,#e8e2ff,#8a7ad0 60%,#4a3a8a);clip-path:polygon(50% 0,100% 35%,50% 100%,0 35%);animation:crysG 1.6s ease-in-out infinite}'+
   '@keyframes crysG{50%{filter:brightness(1.6) drop-shadow(0 0 4px #fff3c0)}}.crys ol{margin:4px 0 8px 18px;padding:0}.crys li{margin:2px 0}.crys ol.decl{margin:6px 0 10px 24px}.crys ol.decl li{margin:6px 0;font-size:clamp(18px,5.2vw,22px);line-height:1.6;font-weight:700}.crys .rule{font-size:15px;color:#fff;margin:6px 0}'+
   '.crys .bar{height:10px;border:1px solid #b9a7ff;border-radius:6px;background:#2a2c54;overflow:hidden;margin:4px 0}.crys .fill{height:100%;width:0;background:#ffe9a8;transition:width .4s}'+
   '.crys .st{font-size:12px;color:#d9d2f0;margin:4px 0}.crys .ai{font-size:12px;color:#ffe9a8;margin:2px 0}.crys .cr{font-size:10px;color:#9a92c0;margin-top:6px}'+
   '.crys .bs{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.crys button{flex:1 1 130px;min-height:44px;font:700 14px system-ui,sans-serif;color:#10131f;background:#ffe9a8;border:2px solid #fff;border-radius:8px}'+
   '.crysov{position:fixed;left:0;right:0;bottom:0;z-index:60;padding:8px 8px calc(8px + env(safe-area-inset-bottom));background:rgba(8,8,24,.55)}.crys .lu{margin:4px 0;color:#ffe9a8}'+
   '.crys.cdecl .bs button{flex:1 1 0;min-width:0;min-height:44px;padding:0 4px;font-size:clamp(12px,3.8vw,14px)}.crys.cdecl{padding-bottom:0}.crys.cdecl .bs{position:sticky;bottom:0;margin:6px -12px 0;padding:8px 12px 10px;background:#181438;border-radius:0 0 8px 8px;box-shadow:0 -10px 10px -6px rgba(0,0,0,.65)}.crysov .crys{max-height:calc(100vh - 16px)}'+
   '.crys button.sub{background:#2a2c54;color:#fff;border-color:#8a7ad0}.crys button[disabled]{opacity:.45}.crys .rec{color:#ff8a8a;font-weight:700}'+
   '.crys .copts{border:5px double #f4f1e8;border-radius:6px;background:#05070f;padding:8px 10px;display:flex;flex-direction:column;gap:2px;margin-top:8px}.crys .copts button.copt{flex:none;background:none;border:0;border-radius:0;text-align:left;min-height:52px;padding:8px 6px 8px 32px;position:relative;display:flex;align-items:center;color:#fff;font:800 19px "M PLUS Rounded 1c",system-ui,sans-serif}'+
   '.crys .copt .cur{position:absolute;left:8px;font-size:20px;visibility:hidden;color:#fff}.crys .copt.sel .cur{visibility:visible;animation:crysBl 1.1s steps(1,end) infinite}@keyframes crysBl{50%{opacity:0}}.crys .copt:focus-visible{outline:none}.crys .copt[disabled]{opacity:1}'+
   '.crys .chg{margin:6px 0;padding:6px 8px;border:2px solid #ffe9a8;border-radius:6px;font-size:14px;color:#fff}.crys.last{border:4px double #ffd34d;background:#241a05}.crys.last h4{color:#ffd34d;font-size:17px}.crys.last .gem{background:#ffd34d;animation:crysL .8s steps(2,end) infinite}@keyframes crysL{50%{background:#fff6c8}}.crys .sg{font:800 clamp(20px,6vw,26px) system-ui,sans-serif;color:#ffd34d;margin:10px 0 4px;text-align:center}.crys .sgj{font-size:16px;color:#fff;margin:0 0 10px;text-align:center}';
  document.head.appendChild(s)}
 function sceneOn(bg,who){
  G.sid++;clearTimers();stopSay();try{Snd.go(null)}catch(e){}resetOUT();
  var pl={id:'crys',name:'Crystal',v:[]};
  G.scene={id:pl.id,vid:null,pl:pl,d:{id:'crys',bg:bg,who:who,lines:[]},turns:[],words:[],pitch:1.35,from:null,anim:null,lastSp:null,tables:null};
  speaker=null;applyCtx({bg:bg,who:who,sp:null,hero:'blue',lulu:'plain',gold:0});
  cam=0;spX=360;spSay=false;luTalk=false;G.view='scene';G.ti=0;G.tries=0;$m('mapView').hidden=true;$m('sceneView').hidden=false;
  clearPanel();G.phase='crys';css();return G.sid}
 function lu(t){luTalk=true;setMsgInstant(t,'Lulu');var s=G.sid;later(1600,function(){if(G.sid===s)luTalk=false})}
 function btn(t,fn,sub){var b=el('button',sub?'sub':'',t);b.type='button';b.addEventListener('click',function(){if(b.disabled)return;fn(b)});return b}
 function box(){var c=el('div','crys');var h=el('h4','');h.appendChild(el('span','gem',''));c.appendChild(h);return [c,h]}

 /* ===== (1) 日本語の宣言を残す(3日目の夢で「ほしい」を選んだあと、その夢の中で。KING 2026-12-15 書き直し。
        前の版でオープニングに残した声があれば、それを使う) ===== */
 /* (2026-12-21夜) 日本語のあとの英語の宣言の写し(win_decl_crys・declEn)は外した。英語のビフォーは旅立ちの誓いの声(DREC) */
 function jpScene(next,opt){
  opt=opt||{};var sid=sceneOn(opt.bg||'tdesk','Lulu'),s=st(),clip=null;
  function fin(){drop();stopPlay();s.jd=1;keep();next()}   /* 2026-12-21夜: 日本語のあとの英語の宣言(declEn)はやめた。英語は旅立ちの誓いの声を使う */
  var D=!!opt.dream;
  function ask(){clearPanel();lu(D?'水晶に、キングの声をあずけるんだって。日本語で1回読むよ。':'日本語で1回読むよ。');
   var b=box(),c=b[0];b[1].appendChild(el('span','','ひとつ、聞かせて'));
   c.appendChild(el('p','','16さい以上？'));c.appendChild(el('p','st','答えは このスマホの中にだけ のこります。'));
   var r=el('div','bs');r.appendChild(btn('はい',function(){s.age='y';keep();paper()}));r.appendChild(btn('いいえ',function(){s.age='n';keep();
    clearPanel();lu(D?'じゃあ、水晶には賢者の声を入れてもらおう。':'じゃあ、日本語はやめておこう。');later(1800,fin)},1));c.appendChild(r);panel.appendChild(c)}
  function paper(){clearPanel();lu(LU_PAPER);
   var b=box(),c=b[0];b[1].appendChild(el('span','','水晶にあずける声(日本語)'));c.className+=' cdecl';
   var ol=el('ol','decl');JP.forEach(function(t){ol.appendChild(el('li','',t))});c.appendChild(ol);
   var stl=el('p',clip?'st':'rule',clip?'声が のこりました。':RULE_JP);c.appendChild(stl);
   var r=el('div','bs');c.appendChild(r);
   function idle(){r.textContent='';
    r.appendChild(btn(clip?'● もういちど':'● 声を のこす',start));
    if(clip){r.appendChild(btn('▶ きく',function(){playClip(clip)},1));r.appendChild(btn('これで決まり ▶',function(){stopPlay();put('ja',clip,function(ok){if(ok){HAS.ja=true;HAS.fut=false;FUT=null;s.ok=0;keep();try{idb(function(db,close){var tx=db.transaction(STO,'readwrite');tx.objectStore(STO).delete('fut');tx.oncomplete=tx.onerror=tx.onabort=function(){close()}})}catch(e){}}fin()})}))}
    else r.appendChild(btn('あとにする',fin,1))}
   function start(){stopPlay();r.textContent='';stl.textContent='じゅんび中…';
    recStart(function(){if(G.sid!==sid){drop();return}var t0=Date.now();stl.textContent='';var tx=el('span','rec','● 0秒');stl.appendChild(tx);
      var iv=setInterval(function(){if(G.sid!==sid||!REC){clearInterval(iv);return}tx.textContent='● '+Math.floor((Date.now()-t0)/1000)+'秒'},300);
      r.textContent='';r.appendChild(btn('■ おわり',stop));},
     function(){if(G.sid!==sid)return;stl.textContent='マイクが使えないみたい。';r.textContent='';r.appendChild(btn('つぎへ ▶',fin))},stop)}
   function stop(){recStop(function(c2){if(G.sid!==sid)return;if(c2&&c2.ms>1500)clip=c2;stl.textContent=clip?'声が のこりました。▶ で聞けます。':'うまく のこらなかった。もういちど押してね。';idle()})}
   idle();panel.appendChild(c)}
  if(s.age==='y')paper();else if(s.age==='n'&&!opt.force)fin();else ask()}

 /* ===== (2) 夢: 3日目から、賢者が「水晶がほしいか」と聞く。ほしい → 声のしくみの読みこみと声作りを裏で始める
        (ダウンロードするかは聞かない。KING 2026-12-15「その場で1〜2分待たせるのをやめ、裏で作る形にします」) ===== */
 var WAIT=180000;   /* もらってから約3分たった場面で、ルルのカバンが光る */
 function dayNow(fromRoom){try{var t=TRIP.state();if(!fromRoom&&t.days&&t.days.length)return t.days[t.days.length-1].d;return t.day}catch(e){return 0}}
 function kid(){return st().age==='n'}
 function own(){var s=st();return s.age!=='n'&&(HAS.ja||HAS.fut)}
 function has(){return !!st().got}
 function ready(){return kid()||HAS.fut}
 /* 作れなかった(ルルが「何も言わないね」と気づいた)水晶 → 次に眠ったとき、賢者がもういちど聞く */
 function broken(){var s=st();return !!(s.got&&s.quiet&&!ready())}
 /* 2026-12-16(KING): 「いらない」で断った人にも、あとの国の夢で賢者がもう一度聞く(チャンスは1回で終わらない)。断った都市を s.no に覚え、別の都市の夢で聞き直す。
    まだもらっていない人は、3日目からの夢のたびに聞かれる。作れなかった人は、夢のたびに「もういちど」を聞かれる(broken)。同じ都市の2日目に何度も聞かれることはない */
 function cityKey(){try{return (typeof carlCity==='function'&&carlCity())||'-'}catch(e){return '-'}}
 function due(fromRoom){var s=st();if(dayNow(fromRoom)<3)return false;if(!s.got&&(!s.no||s.no!==cityKey()))return true;return broken()}
 function dreamGo(vid,L,after){
  /* 2026-12-22(fix1221 段階4で見つけた前からの不具合): 会話の組み立て(turnsOf)は「賢者の台詞＋キングの台詞」の組しか場面にしない。
     ・賢者だけが話す夢(再チャレンジ dream_c245r)は場面が空になり、始めたとたんにページのエラーで止まっていた。
     ・水晶をもらう夢(dream_c245)は、キングの「贈りもの？」のあとの賢者の台詞(水晶の説明)が飛ばされていた。
     キングの台詞のあとに残った賢者の台詞は、夢の背景(縦長)のまま1つずつ(声＋字幕)流す。最後の台詞はパネル(after)が出すので流さない */
  var k=-1;L.forEach(function(x,i){if(x&&x.y!==undefined)k=i});
  var rest=L.slice(k+1,L.length-1);
  function seq(){var sid=G.sid,i=0;
   (function nx(){if(G.sid!==sid)return;if(i>=rest.length){after();return}
    var x=rest[i++],ok=false,fw=function(){if(ok||G.sid!==sid)return;ok=true;later(500,nx)};
    clearPanel();css();try{setMsgInstant(x.n,'Sage')}catch(e){}
    var b=box(),c=b[0];b[1].appendChild(el('span','','未来の声の水晶'));c.appendChild(el('p','',x.jp||''));panel.appendChild(c);
    try{say(x.n,.9,.8,fw,'sage')}catch(e){fw()}later(9000,fw)})()}
  DLG[vid]={who:'Sage',story:1,bg:'dream',sp:'dream',hero:'blue',lulu:'plain',nogold:1,inter:[],intro:'Zzz…',lines:L,words:[],ev:1,auto:1,kind:'ev',dream:1};   /* lines は全部残す(場面になるのはキングの台詞までの組だけ) */
  if(k<0){var go2=function(){sceneOn('dream','Sage');G.scene.vid=vid;seq()};try{dreamIn229(go2)}catch(e){go2()}return}
  var pl={id:'dream',name:'Dream',snd:'dream',tip:['Zzz…',''],v:[]};
  G.evCont=function(){seq()};
  try{dreamIn229(function(){startVid(pl,vid,'ev')})}catch(e){startVid(pl,vid,'ev')}}
 /* 夢の場面のまま、パネルに賢者の一言(英語＋日本語)とボタンだけ出す */
 function sagePanel(n,jp,title){clearPanel();css();try{setMsgInstant(n,'Sage')}catch(e){}try{say(n,.9,.8,null,'sage')}catch(e){}
  var b=box(),c=b[0];b[1].appendChild(el('span','',title||'未来の声の水晶'));c.appendChild(el('p','',jp));panel.appendChild(c);return c}
 function bye(n,jp,done){var sid=G.sid;sagePanel(n,jp);later(2600,function(){if(G.sid===sid)done()})}
 function giveNow(){var s=st();s.got=1;s.gt=Date.now();delete s.bag;delete s.quiet;delete s.no;keep();pocketBtn()}
 function ask(done){
  var L=[{n:'Welcome back, King. Tonight, I have a gift for you.',jp:'おかえり、キング。今夜は、きみに贈りものがある。'},{y:'*A* *gift*?',jp:'贈りもの？'},
   {n:'This is the Crystal of Your Future Voice.',jp:'これは「未来の声の水晶」。'},
   kid()?{n:'For now, my voice will be inside. It will say your promise in English.',jp:'いまは、わたしの声が入る。きみの約束を、英語で話してくれる。'}
        :{n:'Your own voice will sleep inside, and say your promise in English.',jp:'きみの声が中で眠り、きみの約束を英語で話してくれる。'},
   {n:'Do you want it?',jp:'未来の声の水晶が、ほしいかい？'}];
  dreamGo('dream_c245',L,function(){
   var c=sagePanel('Do you want it?','未来の声の水晶が、ほしいかい？'),r=el('div','bs');
   r.appendChild(btn('ほしい',yes));r.appendChild(btn('いらない',no,1));c.appendChild(r)});
  var GIVE=['Then it is yours. When it is ready, it will shine.','では、きみのものだ。できあがったら、光って知らせる。'];
  function yes(){
   if(kid()||HAS.fut){giveNow();bye(GIVE[0],GIVE[1],done);return}
   if(HAS.ja){giveNow();make();bye(GIVE[0],GIVE[1],done);return}
   /* 日本語の声がまだない(オープニングで残さなかった): 夢の中で残してから */
   if(!micOk()){bye('Come back on a night when you can leave your voice.','声を あずけられる夜に、また会おう。',done);return}
   jpScene(function(){
    if(kid()){giveNow();bye(GIVE[0],GIVE[1],done)}
    else if(HAS.ja){giveNow();make();bye(GIVE[0],GIVE[1],done)}
    else bye('Come back on a night when you can leave your voice.','声を あずけられる夜に、また会おう。',done)},{bg:'dream',force:1,dream:1,en:1})}
  function no(){var s=st();s.no=cityKey();keep();bye('Very well. Sleep well, King.','わかった。ゆっくりおやすみ。',done)}}

 /* ===== (3) 作れなかったあと、次に眠った夢: 賢者が「もういちどチャレンジしてみますか？」 ===== */
 function retry(done){
  var L=[{n:'King, your crystal is silent.',jp:'キング、きみの水晶が だまっているね。'},
   {n:'Where there is Wi-Fi, and room on your phone, it can wake again.',jp:'Wi-Fiのあるところで、スマホの空きを つくれたら、水晶は また目をさます。'},
   {n:'Do you want to try once more?',jp:'もういちど チャレンジしてみますか？'}];
  dreamGo('dream_c245r',L,function(){
   var c=sagePanel('Do you want to try once more?','もういちど チャレンジしてみますか？'),r=el('div','bs');
   r.appendChild(btn('チャレンジする',go));r.appendChild(btn('いまは しない',function(){bye('Another night, then.','では、また別の夜に。',done)},1));c.appendChild(r)});
  function go(){var sid=G.sid;make(true);wait();
   function wait(){if(G.sid!==sid)return;clearPanel();css();
    var b=box(),c=b[0];b[1].appendChild(el('span','','水晶を目ざめさせています'));
    var t1=el('p','st',''),bar=el('div','bar'),fill=el('div','fill');bar.appendChild(fill);
    c.appendChild(el('p','','1〜2分お待ちください。この画面のまま待ってね。'));c.appendChild(t1);c.appendChild(bar);panel.appendChild(c);
    function upd(){var p=(ST.ph==='load'||ST.ph==='make')?ST.pct:0;t1.textContent=(ST.ph==='make'?'声を作っています':'声のしくみを読みこんでいます')+'　'+p+'%';fill.style.width=p+'%'}
    upd();
    var off=function(){if(G.sid!==sid){var i=LS.indexOf(off);if(i>=0)LS.splice(i,1);return}
     if(ST.ph==='load'||ST.ph==='make'){upd();return}
     var i2=LS.indexOf(off);if(i2>=0)LS.splice(i2,1);
     if(ST.ph==='done'&&HAS.fut){var s=st();delete s.quiet;s.bag=1;keep();woke()}
     else bye('The crystal did not wake.','水晶は 復活しなかった。',done)};on(off);
    if(ST.ph==='done'||ST.ph==='fail')off()}
   function woke(){var c=sagePanel('Your crystal is awake. Listen.','水晶が目をさました。聞いてごらん。');
    c.appendChild(el('p','ai','この声はAIで作りました(きみの日本語の声をもとに、このスマホの中で)。'));
    var r=el('div','bs');r.appendChild(btn('▶ 水晶をなでる',function(){playKey('fut')}));r.appendChild(btn('目をさます ▶',function(){stopPlay();done()},1));c.appendChild(r);
    c.appendChild(el('p','cr',CREDIT))}}}
 function take(done,fromRoom){
  if(!due(fromRoom))return false;
  if(broken())retry(done);else ask(done);return true}

 /* ===== (4) もらって約3分たった場面で、ルルのカバンが光る(地図にいるときに、突然) ===== */
 var OV=null,TK=0,CREDIT='声のしくみ: Pocket TTS(Kyutai, CC BY 4.0)・pocket-tts-js(MIT)';
 function tick(){watch();try{
  var s=st();if(!s.got||s.bag||OV||G.view!=='map'){TK=0;return}
  if(Date.now()-(s.gt||0)<WAIT)return;
  var rmk=!!s.rm,ok=rmk?!!s.rm.ok:ready(),bad=!ok&&ST.ph==='fail';   /* 作り直し中(rm)は、前の水晶があっても「新しいのができたか」で見る */
  if(!ok&&!bad){if(ST.ph==='idle'&&own())make(rmk);return}   /* まだ作っている途中なら、できるまで待つ */
  if(++TK<2)return;TK=0;   /* 地図に落ち着いてから(2回続けて地図のとき) */
  s.bag=1;if(bad&&!rmk)s.quiet=1;keep();if(ok)bagEvent();else if(rmk)remakeFail();else silentEvent()}catch(e){}}
 setInterval(tick,700);   /* 地図に約1.4秒いたら知らせる(前は2秒ごと×2回=約4秒。すぐ次の場所を押すと毎回数えなおしになり、知らせが来なかった) */
 function ovOpen(){ovClose(1);css();var o=document.createElement('div');o.className='crysov';OV=o;document.body.appendChild(o);return o}
 function ovClose(keepBtn){stopPlay();if(OV){try{OV.parentNode.removeChild(OV)}catch(e){}}OV=null;if(!keepBtn)pocketBtn()}
 function lulu(c,t){c.appendChild(el('p','lu','ルル「'+t+'」'))}
 function hearIt(c,lab){var r=el('div','bs');
  r.appendChild(btn(lab||'▶ 水晶をなでる',function(){if(kid())playSage(af);else playKey('fut',af)}));
  r.appendChild(btn('水晶をしまう',function(){ovClose()},1));c.appendChild(r);
  if(!kid())c.appendChild(el('p','ai','この声はAIで作りました(きみの日本語の声をもとに、このスマホの中で)。'));
  c.appendChild(el('p','cr',CREDIT));
  var said=false;function af(){if(said||!OV)return;said=true;
   if(kid()){lulu(c,'賢者の声だね。16さいになったら、キングの声で聞こう。');return}
   if(cnt()>=NMAX){lulu(c,'キングの声だ…！ これが最後の水晶だね。大事にしよう。');return}
   if(pend()||!HAS.ja){lulu(c,'キングの声だ…！ 英語で約束してる。');return}
   /* 聞いたあと、ルルが聞く(2026-12-22)。「うん」以外は作り直しの説明へ */
   lulu(c,'キングの声に聞こえる？');
   var rows=[['うん、キングの声だ',function(){lulu(c,'よかった！ 英語で約束してるね。')}]];
   ['voice','flat','fast','slow'].forEach(function(k){rows.push([REMK[k].lab,function(){remakeAsk(k)}])});
   choose(c,rows)}}
 /* 作り直しの説明: 何が変わるかを見せてから、たのむ(読み直しがいる理由は、その場で声を残す) */
 function remakeAsk(k){var R=REMK[k],o=ovOpen(),b=box(),c=b[0],u=tune(),nx=cnt()+1;b[1].appendChild(el('span','','水晶を作り直す（'+nx+'こめ／'+NMAX+'こまで）'));
  lulu(c,R.say);c.appendChild(el('p','chg','変わるところ: '+R.chg(u)));
  c.appendChild(el('p','st','声は作るたびに少しずつ変わります。前の水晶は、新しいのができるまで そのままです。声はこのスマホの中だけです。'));
  if(nx>=NMAX)lulu(c,'つぎが最後の1こだよ。');
  var r=el('div','bs');c.appendChild(r);o.appendChild(c);
  function go(clip){var s=st(),t=s.tune||{};if(R.st)t.st=R.st;if(R.pace)t.pace=R.pace;s.tune=t;s.rm={why:k,t:Date.now()};delete s.bag;delete s.quiet;s.gt=Date.now();keep();
   function run(){make(true);var o2=ovOpen(),b2=box(),c2=b2[0];b2[1].appendChild(el('span','','ルルのカバン'));
    lulu(c2,'水晶を賢者にあずけたよ。作り直せたら、またカバンが光るからね。');
    var r2=el('div','bs');r2.appendChild(btn('とじる',function(){ovClose()}));c2.appendChild(r2);o2.appendChild(c2)}
   if(clip)put('ja',clip,function(ok){if(ok)HAS.ja=true;run()});else run()}
  if(!R.rec){r.appendChild(btn('作り直しを たのむ',function(){go(null)}));r.appendChild(btn('やめる',function(){ovClose()},1));return}
  if(!micOk()){lulu(c,'いまは、声を残せないみたい。');r.appendChild(btn('とじる',function(){ovClose()},1));return}
  /* 読み直し: 日本語の5文を、この場で残す(夢の中の画面と同じ文・同じ決まり。25秒で自動で止まる) */
  var ol=el('ol','decl');JP.forEach(function(t){ol.appendChild(el('li','',t))});c.insertBefore(ol,r);c.insertBefore(el('p','rule','コツ: '+R.tip),r);
  var stl=el('p','rule',RULE_JP),clip=null,me=o;c.insertBefore(stl,r);
  function idle(){r.textContent='';r.appendChild(btn(clip?'● もういちど':'● 声を のこす',start));
   if(clip){r.appendChild(btn('▶ きく',function(){playClip(clip)},1));r.appendChild(btn('この声で 作り直す',function(){stopPlay();go(clip)}))}
   r.appendChild(btn('やめる',function(){drop();ovClose()},1))}
  function start(){stopPlay();r.textContent='';stl.textContent='じゅんび中…';
   recStart(function(){if(OV!==me){drop();return}if(REC)REC.ov=1;var t0=Date.now();stl.textContent='';var tx=el('span','rec','● 0秒');stl.appendChild(tx);
     var iv=setInterval(function(){if(OV!==me||!REC){clearInterval(iv);return}tx.textContent='● '+Math.floor((Date.now()-t0)/1000)+'秒'},300);
     r.textContent='';r.appendChild(btn('■ おわり',stop))},
    function(){if(OV!==me)return;stl.textContent='マイクが使えないみたい。';r.textContent='';r.appendChild(btn('とじる',function(){ovClose()},1))},stop)}
  function stop(){recStop(function(c2){if(OV!==me)return;if(c2&&c2.ms>1500)clip=c2;stl.textContent=clip?'声が のこりました。▶ で聞けます。':'うまく のこらなかった。もういちど押してね。';idle()})}
  idle()}
 function remakeFail(){var s=st(),o=ovOpen(),b=box(),c=b[0];b[1].appendChild(el('span','','ルルのカバン'));
  lulu(c,'作り直しは、うまくいかなかったみたい。前の水晶は そのままだよ。');
  if(ST.ph==='fail'&&ST.why)c.appendChild(el('p','',why2jp(ST.why)));
  delete s.rm;delete s.mk;keep();ST={ph:'idle',pct:0};note();   /* 失敗した回は数えない。次に聞いたとき、また作り直しをたのめる */
  var r=el('div','bs');r.appendChild(btn('とじる',function(){ovClose()}));c.appendChild(r);o.appendChild(c)}
 function bagEvent(){var s=st(),rm=(s.rm&&s.rm.ok)?s.rm:null,last=!!rm&&cnt()>=NMAX,o=ovOpen();
  function first(){o.textContent='';var b=box(),c=b[0];b[1].appendChild(el('span','','ルルのカバン'));
   lulu(c,rm?'キング、カバンが光ってる！ 作り直した水晶だよ。':'キング、カバンが光ってる！');
   var r=el('div','bs');r.appendChild(btn('とり出す',show));c.appendChild(r);o.appendChild(c)}
  /* 3こめ(最後)は、わたす前に賢者が言う(キング 2026-12-22)。金色のふちと星・クリアの音で特別に */
  function sage(){var b=box(),c=b[0];c.className+=' last';b[1].appendChild(el('span','','✦ 賢者の声 ✦'));
   c.appendChild(el('p','sg','This is the last crystal ball gift.'));c.appendChild(el('p','sgj','これが最後の水晶玉のプレゼントだ。'));
   try{Snd.jingle('clear')}catch(e){}try{say('This is the last crystal ball gift.',.9,.8,null,'sage')}catch(e){}
   var r=el('div','bs');r.appendChild(btn('うけとる',function(){stopSay();first()}));c.appendChild(r);o.appendChild(c)}
  function show(){o.textContent='';var b2=box(),c2=b2[0];if(last)c2.className+=' last';b2[1].appendChild(el('span','',last?'最後の 未来の声の水晶':'未来の声の水晶'));
   lulu(c2,kid()?'水晶が光ってる！ 賢者の声が入ってるよ。':'水晶が光ってる！ できあがってるよ。');
   if(rm&&REMK[rm.why]){c2.appendChild(el('p','chg','前とちがうところ: '+({voice:'声のもとを読み直しました。',flat:'気持ちをこめて読み直した声から作りました。手本をのばす量もへらしました。',fast:'話す速さの目安を下げました。',slow:'手本をのばさずに作りました。'})[rm.why]));delete s.rm;keep()}
   lulu(c2,'声はこのスマホの中だけだよ。消したくなったら、ポケットから消せるよ。');
   hearIt(c2);o.appendChild(c2)}
  if(last)sage();else first()}
 function silentEvent(){var o=ovOpen(),b=box(),c=b[0];b[1].appendChild(el('span','','ルルのカバン'));
  lulu(c,'あれ？ 水晶、何も言わないね。');
  var r=el('div','bs');r.appendChild(btn('水晶をしまう',function(){ovClose()}));c.appendChild(r);o.appendChild(c)}


 /* ===== (6) 手紙の声の水晶玉(2026-12-16 KING。カールの重ね聞きをやめた代わり) =====
    カールの手紙を読んだあと、そのときの自分の発音(ビフォー)を残し、裏で、同じ手紙を自分の声のネイティブ発音(アフター)で作る(作り方は make と同じ:
    手本を STRETCH_T 倍ゆっくり＋間と伸ばしで毎分 PACE_T 語)。できたら、どの場面でもルルが光り、あとの場面でルルが「水晶玉、光ってる！」→ ▶きく / ▶しまう。
    「きく」ならビフォー→アフターを続けて鳴らす。声は端末の IndexedDB(cvb=ビフォー・cv=アフター)だけ。しまったら、その場で2つとも消す。「水晶を消す」でも消える。
    作れなかったときは、何も言わず捨てる(無理に聞かせない)。次のカールのときにまた作る。水晶(もらっていて・作れていて・16さい以上)がない人は、何も起きない。 */
 function letterOk(){var s=st();return !!(s.got&&s.age!=='n'&&HAS.ja&&HAS.fut)}
 function wordsOf(t){var n=0,a=String(t||'').split(/\s+/),i;for(i=0;i<a.length;i++)if(a[i])n++;return n}
 function synthText(text,live,cb){
  var fin=false;function done(e,r){if(fin)return;fin=true;cb(e,r)}
  get('ja',function(c){
   if(!c||!c.buf){done('nojp');return}
   decode(c,function(b){
    if(!b){done('decode');return}
    var pcm=trim(mono(b),b.sampleRate),sr=b.sampleRate,tts=null;
    if(pcm.length<sr*1.5){done('short');return}
    var url;try{url=new URL('../ptts/index.js',location.href).href}catch(e){done('url');return}
    mvLoad(function(MV){
     if(!live()){done('stop');return}
     var ref=pcm,rr=sr,pre=0;
     if(MV){try{var pp=MV.prepRef(pcm,sr,STRETCH_T);if(pp&&pp.pcm&&pp.pcm.length>0){ref=pp.pcm;rr=pp.rate;pre=1}}catch(e){ref=pcm;rr=sr;pre=0}}
     IMP(url).then(function(m){
      if(!live()){done('stop');return}
      tts=new m.PocketTTS({language:'english_2026-04',quantized:true,voiceCloning:true,maxThreads:1});LTTS=tts;
      return tts.load(function(){}).then(function(){return tts.cloneVoice(ref,{inputSampleRate:rr})})
       .then(function(v){var ch=[];return tts.generate(text,{voice:v,onChunk:function(a){ch.push(new Float32Array(a))}}).then(function(met){
         if(!live()){try{tts.destroy()}catch(e){}done('stop');return}
         var sr2=tts.sampleRate||24000,blob=null,ms=0,pace=0;
         if(MV){try{var pr=MV.paceOut(MV.concat(ch),sr2,wordsOf(text),PACE_T);if(pr&&pr.pcm&&pr.pcm.length>0){blob=m.chunksToWavBlob([pr.pcm],sr2);ms=Math.round(pr.pcm.length/sr2*1000);pace=1}}catch(e){blob=null;pace=0}}
         if(!pace){blob=m.chunksToWavBlob(ch,sr2);ms=Math.round(((met&&met.audioDuration)||0)*1000)}
         return blob.arrayBuffer().then(function(buf){try{tts.destroy()}catch(e){}done(null,{buf:buf,type:'audio/wav',ms:ms,pace:pace,pre:pre})})})})
     }).catch(function(e){try{if(tts)tts.destroy()}catch(x){}done(String(e&&e.message||'err'))})})})})}
 function idbDel(keys,cb){idb(function(db,close){var tx=db.transaction(STO,'readwrite'),os=tx.objectStore(STO);keys.forEach(function(k){os.delete(k)});
   tx.oncomplete=tx.onerror=tx.onabort=function(){close();if(cb)cb()}},function(){if(cb)cb()})}
 var LTTS=null;   /* 手紙の声を作っている部品。5分たっても作れずにあきらめたとき、止まったままの部品(Worker)を閉じる(メモリに残さない) */
 function letterDrop(cb){try{if(LTTS)LTTS.destroy()}catch(e){}LTTS=null;try{var s=st();delete s.cl;keep()}catch(e){}LET.busy=0;LSID=null;wakeOff();idbDel(['cv','cvb'],cb)}
 /* ビフォー(rec={blob,ms})を残して、text の英語を自分の声で作りはじめる。始められたら true。始められない(水晶がない・作っている最中)ときは false=何もしない */
 function letterBegin(text,rec){
  try{if(!letterOk()||LET.busy||ST.ph==='load'||ST.ph==='make'||!rec||!rec.blob||!text)return false;
   var my=++LK;LET.busy=1;LOV=false;LSID=null;var s=st();s.cl={ph:'make',t:Date.now()};keep();wakeOn();
   function live(){return my===LK}
   function fail(){if(live())letterDrop()}
   setTimeout(function(){if(live()&&LET.busy&&st().cl&&st().cl.ph==='make')fail()},300000);   /* 5分たっても作れなければ、あきらめる(次のカールのときに、また) */
   idbDel(['cv','cvb'],function(){
    if(!live())return;
    rec.blob.arrayBuffer().then(function(buf){
     if(!live())return;
     put('cvb',{buf:buf,type:rec.blob.type||'audio/mp4',ms:rec.ms||0,ts:Date.now()},function(ok){
      if(!live())return;if(!ok){fail();return}
      synthText(text,live,function(err,r){
       if(!live())return;if(err||!r){fail();return}
       put('cv',{buf:r.buf,type:r.type,ms:r.ms,text:text,pace:r.pace,pre:r.pre,gen:'pocket',ts:Date.now()},function(ok2){
        if(!live())return;if(!ok2){fail();return}
        LTTS=null;var s2=st();s2.cl={ph:'ready',t:Date.now()};keep();LET.busy=0;wakeOff()})})})},function(){fail()})});
   return true}catch(e){try{letterDrop()}catch(x){}return false}}
 /* ルルが光ってよいか: できていて、まだ聞いていなくて、カールの画面・練習・ルルのポケットの画面のどれでもないとき */
 function lit(){try{var c=st().cl;return !!(c&&c.ph==='ready'&&!LOV&&!OV&&!(typeof CE!=='undefined'&&CE)&&!(typeof CARL_RUN!=='undefined'&&CARL_RUN))}catch(e){return false}}
 function choose(c,rows){
  var box2=el('div','copts'),btns=[],cur=0,used=false;
  function sel(i){cur=i;btns.forEach(function(b,j){b.className='copt'+(j===i?' sel':'')})}
  rows.forEach(function(q,i){var b=el('button','copt');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','nm',q[0]));
   ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})});
   b.addEventListener('click',function(){if(used)return;used=true;btns.forEach(function(x){x.disabled=true});q[1]()});btns.push(b);box2.appendChild(b)});
  box2.onkeydown=function(e){if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();var n=(cur+1)%btns.length;sel(n);btns[n].focus({preventScroll:true})}};
  sel(0);c.appendChild(box2);return box2}
 function letterEnd(){stopPlay();LOV=false;letterDrop(function(){ovClose()})}
 /* ビフォー(自分の発音)→アフター(自分の声のネイティブ発音)を続けて鳴らす。終わったら、また ▶きく / ▶しまう */
 function letterPlay(done){
  get('cvb',function(bf){get('cv',function(af){
   if(!bf||!bf.buf||!af||!af.buf){letterEnd();return}
   playClip(bf,function(){if(!OV)return;setTimeout(function(){if(!OV)return;playClip(af,function(){if(done)done()})},500)})})})}
 function letterEvent(){
  var o=ovOpen(),b=box(),c=b[0];LOV=true;try{SPK.sync()}catch(e){}b[1].appendChild(el('span','','声の水晶玉'));
  lulu(c,'水晶玉、光ってる！');
  c.appendChild(el('p','ai','この声はAIで作りました(きみの日本語の声をもとに、このスマホの中で)。'));
  var holder=el('div','');c.appendChild(holder);c.appendChild(el('p','cr',CREDIT));o.appendChild(c);
  function menu(){holder.textContent='';choose(holder,[['声の水晶玉をきく',function(){letterPlay(function(){if(OV)menu()})}],['水晶玉をしまう',letterEnd]])}
  menu()}
 var LT=0;
 function letterTick(){try{var c=st().cl;
  if(!c||c.ph!=='ready'||!lit()||!st().bag){LT=0;return}
  if(LSID===null){LSID=G.sid;return}   /* 光りはじめた場面を覚える。場面が切りかわって、地図に落ち着いたら、ルルが言う */
  if(G.sid===LSID||G.view!=='map'){LT=0;return}
  if(++LT<2)return;LT=0;letterEvent()}catch(e){}}
 setInterval(letterTick,700);   /* 水晶の知らせと同じ速さ */

 /* ===== (5) ルルのポケット(持ち物): なでる・水晶を消す(確認つき) ===== */
 function pocketBtn(){try{var s=st(),b=document.getElementById('crysPocket');
  if(!s.got){if(b&&b.parentNode)b.parentNode.removeChild(b);return}
  if(b)return;var ref=document.getElementById('sndBtn');if(!ref||!ref.parentNode)return;
  b=document.createElement('button');b.id='crysPocket';b.type='button';b.className='btn sub';b.textContent='🎒';b.setAttribute('aria-label','ルルのポケット');
  b.addEventListener('click',function(){pocket()});ref.parentNode.insertBefore(b,ref)}catch(e){}}
 /* 知らない人との雑談の「きっかけ帳」(stalk.js)。たまっていればポケットの中にボタン */
 /* 2026-12-20 キング: ポケットの中に「世界マップ」(pocketmap.js。都市の地図があるページだけ) */
 function wmRow(c){try{if(typeof PKMAP!=='undefined'&&PKMAP.open){var r=el('div','bs');r.appendChild(btn('🗺 世界マップ',function(){ovClose();PKMAP.open()}));if(typeof PCARD!=='undefined'&&PCARD)r.appendChild(btn('🎴 集めたカード',function(){ovClose();PCARD.open()}));c.appendChild(r)}}catch(e){}}
 function kkRow(c){try{if(typeof STALK!=='undefined'&&STALK.cards().length){var r=el('div','bs');r.appendChild(btn('きっかけ帳',function(){ovClose();STALK.book()},1));c.appendChild(r)}}catch(e){}}
 /* ポケットの「いま」(2026-12-16 KING 実機: 「光をためている」だけでは待つ理由が分からない、聞くボタンがない)
    できている → ▶ 水晶をきく(ここで聞いたら、地図の「カバンが光ってる」はもう出さない)
    作っている → 読みこみ・作るの％と残り時間(戻らない％。閉じても旅を続けても裏で作りつづける)
    まだ始まっていない(声はあるのに止まっている) → ここで作りはじめる
    作れなかった → 理由と「次にホテルで眠ると、夢で賢者がもういちど」(ここで気づいたら、次の夢で賢者が聞く印をつける) */
 function etaJP(e){if(!(e>=0))return '';if(e<60)return '(のこり約'+Math.max(1,e)+'秒)';return '(のこり約'+Math.round(e/60)+'分)'}
 function workJP(){return (ST.ph==='make'?'声を作っています':'声のしくみを読みこんでいます')+'　'+(ST.pct||0)+'%'+etaJP(ST.eta)}
 function working(){return ST.ph==='load'||ST.ph==='make'}
 function pocket(){var o=ovOpen(),b=box(),c=b[0],s=st();b[1].appendChild(el('span','','ルルのポケット'));wmRow(c);
  if(!s.got){c.appendChild(el('p','','ポケットは からっぽ。'));kkRow(c);var r0=el('div','bs');r0.appendChild(btn('とじる',function(){ovClose()}));c.appendChild(r0);o.appendChild(c);return}
  c.appendChild(el('p','','未来の声の水晶'));
  if(STORE===null&&!ready()&&!working()){   /* 開いた直後で、まだ端末の中を読みおわっていない: 読みおわってから見せる(早まって「何も言わない」にしない) */
   c.appendChild(el('p','st','いま: たしかめています…'));var rw=el('div','bs');rw.appendChild(btn('とじる',function(){ovClose()},1));c.appendChild(rw);o.appendChild(c);
   var me0=o;setTimeout(function(){if(OV===me0)pocket()},400);return}
  if(!ready()&&!working()&&ST.ph!=='fail'&&!s.quiet&&own())make();   /* 声はあるのに作っていない(止まっていた)なら、ここで作りはじめる */
  var stl=el('p','st',''),r=el('div','bs');c.appendChild(stl);
  if(ready()&&s.rm&&s.rm.ok){s.bag=1;keep();bagEvent();return}
  if(ready()){
   if(pend())c.appendChild(el('p','st','作り直しを たのんでいます。'+(working()?workJP():'')+' 前の水晶は聞けます。'));
   if(!s.bag&&!pend()){s.bag=1;keep()}   /* ポケットで取り出した＝もう地図で「カバンが光ってる」とは言わない */
   stl.textContent='いま: 光っている(できあがり)';hearIt(c,'▶ 水晶をきく')}
  else if(working()){
   stl.textContent='いま: カバンの中で光をためている';
   var t1=el('p','',workJP()),bar=el('div','bar'),fill=el('div','fill');bar.appendChild(fill);fill.style.width=(ST.pct||0)+'%';
   c.appendChild(t1);c.appendChild(bar);
   c.appendChild(el('p','st','できあがると、ここに「▶ 水晶をきく」が出ます。とじても、旅を続けても、裏で作りつづけます。'));
   if(!HAS.fut&&ST.ph==='load')c.appendChild(el('p','st','はじめては 声のしくみ(約150MB)を読みこみます。Wi-Fiがおすすめです。'));
   var me=o,off=function(){if(OV!==me){var i=LS.indexOf(off);if(i>=0)LS.splice(i,1);return}
    if(working()){t1.textContent=workJP();fill.style.width=(ST.pct||0)+'%';return}
    var i2=LS.indexOf(off);if(i2>=0)LS.splice(i2,1);pocket()};on(off);
   r.appendChild(btn('とじる',function(){ovClose()},1))}
  else{
   stl.textContent='いま: 何も言わない';
   if(ST.ph==='fail'&&ST.why)c.appendChild(el('p','',why2jp(ST.why)));
   lulu(c,'つぎにホテルで眠ると、夢で賢者が もういちど ためしてくれるよ。');
   if(!s.quiet||!s.bag){s.quiet=1;s.bag=1;keep()}   /* ルルが気づいた印(地図の「何も言わないね」と同じ)。次の夢で賢者が「もういちど」を聞く */
   r.appendChild(btn('とじる',function(){ovClose()},1))}
  r.appendChild(btn('水晶を消す',confirmDel,1));c.appendChild(r);kkRow(c);o.appendChild(c);
  function confirmDel(){stopPlay();o.textContent='';var b2=box(),c2=b2[0];b2[1].appendChild(el('span','','水晶を消す'));
   c2.appendChild(el('p','',kid()?'未来の声の水晶は削除されます。削除しますか？':'録音した声と、未来の声と、手紙の声のデータが削除されます。削除しますか？'));
   var r2=el('div','bs');r2.appendChild(btn('削除する',function(){clearAll(function(){o.textContent='';var b3=box(),c3=b3[0];b3[1].appendChild(el('span','','ルルのポケット'));
     lulu(c3,'消したよ。ポケットは からっぽ。');var r3=el('div','bs');r3.appendChild(btn('とじる',function(){ovClose()}));c3.appendChild(r3);o.appendChild(c3)})}));
   r2.appendChild(btn('やめる',function(){pocket()},1));c2.appendChild(r2);o.appendChild(c2)}}

 /* ===== 点検モード(?check=1)の欄。check.js の build() から ===== */
 /* 点検の直行口(欄のボタンと、他の都市から ?check=1&crys=jp|dream で移ってきたとき check.js が使う。入口の動きはここ1か所だけ) */
 function chkGo(k){
  if(k==='jp'){jpScene(function(){showMap()},{force:1,en:1});return true}
  if(k==='dream'){showMap();var x=st();['got','gt','bag','quiet','no'].forEach(function(q){delete x[q]});keep();pocketBtn();ask(function(){showMap()});return true}
  return false}
 function chkSec(el2,sbtn,close,rebuild){
  var bx=el2('div','');bx.id='chkCrys';bx.appendChild(el2('h3','','未来の声の水晶'));var s=st();
  var r=el2('div','row');
  r.appendChild(sbtn('日本語の宣言を のこす',function(){close();chkGo('jp')}));
  r.appendChild(sbtn('3日目の夢へ(ほしいか聞かれる)',function(){close();chkGo('dream')}));
  r.appendChild(sbtn('カバンが光るまで待たない',function(){var x=st();if(x.got){x.gt=Date.now()-WAIT;keep()}close();showMap()}));
  r.appendChild(sbtn('作れなかったあとの夢へ',function(){close();showMap();var x=st();if(!x.got){x.got=1;x.gt=Date.now()}x.quiet=1;x.bag=1;keep();if(!ST.ph||ST.ph==='idle')ST={ph:'fail',pct:0,why:'check'};retry(function(){showMap()})}));
  r.appendChild(sbtn('ルルのポケットを開く',function(){close();showMap();pocket()}));
  r.appendChild(sbtn('水晶の声を けす',function(){clearAll(function(){rebuild()})}));
  r.appendChild(sbtn('16さいの答えを消す',function(){var x=st();delete x.age;delete x.jd;keep();rebuild()}));
  bx.appendChild(r);
  var left=s.got&&!s.bag?Math.max(0,Math.ceil((WAIT-(Date.now()-(s.gt||0)))/1000)):-1;
  bx.appendChild(el2('p','','いま: 日本語の声 '+(HAS.ja?'あり':'なし')+' / 水晶の声 '+(HAS.fut?'あり':'なし')+' / 16さい以上 '+(s.age==='y'?'はい':s.age==='n'?'いいえ':'未回答')+' / 水晶 '+(s.no?'いらない':s.got?'もらった':'まだ')+(left>=0?'(カバンが光るまで あと'+left+'秒)':'')+(s.quiet?' / 何も言わない':'')+' / 作る '+ST.ph+(ST.pct&&(ST.ph==='load'||ST.ph==='make')?' '+ST.pct+'%':'')+(ST.ph==='fail'&&ST.why?'('+why2jp(ST.why)+' '+ST.why.slice(0,60)+')':'')+(FUT&&FUT.ms?' / 話す速さ 毎分'+Math.round(wpmOf(FUT))+'語(鳴らす速さ '+fitRate(FUT)+'倍)':'')+(ST.rtfx?' / 作る速さ 実時間の'+(Math.round(ST.rtfx*100)/100)+'倍':'')));
  bx.appendChild(el2('p','','順番: ①日本語の宣言を のこす → ②3日目の夢へ(「ほしい」で裏で作りはじめる) → ③約3分後、地図でカバンが光る(「カバンが光るまで待たない」で早められる)。はじめて作るときは声のしくみ(約150MB)を読みこみます。声は端末の中だけ。'));
  return bx}

 /* ページを開いたとき: 作っている途中でアプリを閉じた(止まった)なら、続きから作る(KING 2026-12-15)。
    読みこんだ声のしくみのファイルは Cache Storage に残るので、続きは残りのファイルと声作りだけ。
    ただし3回続けて途中で止まったら、同じ所で落ちている見こみが高いので「作れなかった」にする(ルルの「何も言わないね」→ 夢でもういちど) */
 var MKMAX=3;
 (function resume(){var n=0;(function w(){if(STORE!==true&&n++<75){setTimeout(w,200);return}   /* 端末の中を読みおわるまで最大15秒待つ(前は約4秒。おそいスマホで「日本語の声がない」とまちがえて作れなかった扱いになった) */
  try{var s=st();pocketBtn();
   if(s.got&&s.rm&&!s.rm.ok&&HAS.fut&&!kid()){if((s.mk||0)>=MKMAX||!HAS.ja){delete s.mk;keep();ST={ph:'fail',pct:0,why:'stopped'};note()}else make(true)}
   else if(s.got&&s.mk&&!HAS.fut&&!kid()){if(s.mk>=MKMAX||!HAS.ja){delete s.mk;keep();ST={ph:'fail',pct:0,why:'stopped'};note()}else make()}
   else if(s.mk&&(HAS.fut||!s.got)){delete s.mk;keep()}
   if(s.cl&&s.cl.ph==='make')letterDrop()}catch(e){}})()})();   /* 手紙の声を作っている途中で閉じたら、続けず捨てる(次の機会に回す) */

 /* 聞き比べ(crystal_cmp.js・チェックモードだけ)が借りる、読み取りと計算だけの口。水晶の声・印・夢には触らない */
 var CMPAPI={get:get,decode:decode,mono:mono,trim:trim,fitRate:fitRate,wordsN:wordsN,vol:vol,why2jp:why2jp,TEXT:TEXT,PCACHE:PCACHE};
 return {cmpApi:CMPAPI,letterBegin:letterBegin,letterOk:letterOk,lit:lit,letterEvent:letterEvent,letterDrop:letterDrop,_letterTick:letterTick,jpScene:jpScene,due:due,take:take,ask:ask,retry:retry,has:has,make:make,NMAX:NMAX,REMK:REMK,_bag:bagEvent,_remakeAsk:remakeAsk,clearAll:clearAll,chkSec:chkSec,chkGo:chkGo,pocket:pocket,
  state:function(){return {store:STORE,has:HAS,st:ST,save:st()}},TEXT:TEXT,EN:EN,JP:JP,WAIT:WAIT,STALL:STALL,_tick:tick,_watch:watch,_refresh:refresh,_imp:function(f){IMP=f}};
})();
try{window.CRYS=CRYS}catch(e){}
