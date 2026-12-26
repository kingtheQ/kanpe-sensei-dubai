/* ===== 発話のAzure化(タスク127): 場面の台詞・ルルの声・英会話カフェの先生の声を Azure Speech で読む =====
   声の割り当て表の正本は docs/voice-assignment.md。ページに差しこむ対応表(AZV_MAP)は voice_data.py が作る。
   ・キー(鍵)はゲームに置かない。既存の中継(relay/worker.js)の GET /token から、10分だけ使えるトークンをもらう(voice.js の voiceToken を共用)。
   ・声は「話者ID → 声」で引く。国は場面ID(nbo_ など)から決める。場面ごとに声名を直書きしない。
   ・ルル = en-US-AnaNeural(ピッチ -6%)。先生 = en-GB-ThomasNeural。この2つは本人だけ。
   ・キングの台詞(プレイヤーの声)・カンペ・おてほん(見本)・選択肢の読み上げは Azure にしない(タスク114)。ここでは who==='king'/無印の pitch 1 は従来の読み上げのまま。
   ・固定の台詞は、事前に作った音声ファイル(tour/assets/voice/<キー>.mp3 と manifest.json)があればそれを先に使う。無いもの(動的な返事など)だけライブで作る(無料枠を遊びの中で消費しない)。
   ・失敗(オフライン・トークン取得失敗・SDKが読めない・時間切れ)は、静かに従来の読み上げ(sayNative)に戻す。エラー画面は出さない。2回続けて失敗したら60秒は Azure を試さない。
   ・声を出す文字(ゲームの台詞)だけを送る。本人の声・個人情報は送らない。URL に ?azv=off を付けると Azure を使わない(確認用)。
   say(text,rate,pitch,done,who): who = 'npc'(いまの場面の話者) / 'lulu' / 'king'(Azureにしない) / 話者ID(例 'singer') / 省略。
     省略のときは、強化合宿(G.camp)の中・ピッチ 1.35/1.75(ルルの印)ならルル、それ以外は従来の読み上げ。 */
var AZV_MAP=/*AZV_MAP*/{sp:{},pitch:{},rate:{}};
var AZV=(function(){
 /* タスク171: ルルの声・ピッチ・速さ・出力形式・ゲインの決定値は voice_data.py の LULU/AZ_OUT の1か所。ページには AZV_MAP.dec で入り、ここ(A.dec)だけが読む。ルルの全経路は voiceOf('lulu') と rate() を通る */
 var DEC=AZV_MAP.dec||{lulu:{},fmt:'',gain:1};   /* dec が無いページ(無いはず)では、ルルは声なし(従来の読み上げ)・ゲインなし */
 var A={map:AZV_MAP,dec:DEC,trace:[],cache:{},order:[],man:null,manP:null,audio:null,unlocked:false,fails:0,downUntil:0,
  off:/[?&]azv=off\b/.test(location.search),START_MS:4500,CACHE_MAX:60};
 var SIL='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQAAAAA=';
 function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&apos;')}
 function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
 A.country=function(vid){vid=String(vid||'');var m=/^(nbo|doh|rvn|ath|rom|zur|fra|lon|lis|nyc|hnl|syd|sin|bkk|hnd)_/.exec(vid);return m?m[1]:(/^(ticket|win)_/.test(vid)?'hnd':null)};
 /* 話者ID → {v:声名, p:ピッチ} (声が決まっていなければ null) */
 /* タスク208(先生チェンジ): 選んだ先生の話者ID(tch_xxx)。未選択は null(=先生ルルのまま)。カールの重ね聞き(overlay.js)の左耳と、宣言の相手が使う */
 A.tsp=function(){try{if(typeof SCH208!=='undefined'&&SCH208.sp)return SCH208.sp()||null;   /* 先生えらびの部品が無いページ(エンディング)は、端末に保存された選択(kanpe-teacher-v1)だけを読む */
  var o=JSON.parse(localStorage.getItem('kanpe-teacher-v1')||'null'),sp=o&&typeof o.sel==='string'?'tch_'+o.sel:null;return sp&&A.map.tch&&A.map.tch[sp.slice(4)]?sp:null}catch(e){return null}};
 A.declT=function(){try{var t=A.tsp();if(!t)return null;var S=(typeof G!=='undefined')?G.scene:null;if(!S)return null;var T=S.turns&&S.turns[G.ti];
  return(S.vid==='win_decl'||(T&&(T.diag==='decl'||T.diag==='decl_end')))?t:null}catch(e){return null}};
 /* タスク222: 賢者の声は1つだけ(en-GB-AlfieNeural)。賢者が話す所(広間・最初の5行・sage_1〜3・水晶の一言・夢の中の賢者)はすべて話者ID 'sage' に寄せる。
    夢の場面(dream_1)の絵の話者IDは 'dream' だが、話しているのは同じ賢者なので、声だけ 'sage' として引く。賢者の声を別の場所で決めない */
 A.ALIAS={dream:'sage'};
 A.isSage=function(sp){return sp==='sage'};
 A.SAGE_START_MS=10000;
 /* タスク223(キング指摘 2026-12-14): 羽田(日本)とチケット窓口のスタッフは日本語で話す。日本語の台詞(かな・漢字を含む行)は、日本語の Azure の声で読む。
    声は絵の性別(speaker_gender.py が正本。ビルドが map.ja.g に入れる)で、普通のスタッフは女性=Shiori・男性=Daichi、CA・アナウンス級は Nanami・Keita(2026-12-22 キング判定)。声名は ja223.py の1か所。
    ルル・賢者・キングの行は対象外(今までどおり)。日本語の行は、端末の機械の読み上げ(speechSynthesis)には絶対に落とさない: Azure が使えない・始まらないときは字幕だけで進む(222 の賢者と同じ sayQuiet)。 */
 A.JA_START_MS=8000;   /* 日本語の行が鳴りはじめるのを待つ時間(最初の1行は SDK・トークンの読み込みがある)。間に合わなければ字幕だけ */
 A.isJa=function(t){return /[\u3040-\u30ff\u3400-\u9fff]/.test(String(t==null?'':t))};
 A.jaLine=function(text,sp,who){
  if(who==='king'||who==='lulu'||sp==='lulu'||A.isSage(sp)||!A.isJa(text))return null;
  var J=A.map.ja;if(!J||!J.f)return null;var g=(J.g||{})[sp],C=J.ca,tx=String(text);
  /* 2026-12-22(キング判定): 普通のスタッフ=J.f/J.m(Shiori・Daichi)。CA・アナウンス級=J.ca(Nanami・Keita): J.cas の話者と、J.pa の言葉で始まる行(館内放送)だけ */
  if(C&&C.f&&(J.pa||[]).some(function(w){return tx.indexOf(w)===0}))return {v:C.f,p:'',r:+J.r||1,ja:1,pa:1};   /* pa=館内放送の音にする(2026-12-26) */
  if(C&&C.f&&(J.cas||[]).indexOf(sp)>=0)return {v:g==='m'?C.m:C.f,p:'',r:+J.r||1,ja:1};
  return {v:g==='m'?J.m:J.f,p:'',r:+J.r||1,ja:1}};   /* 2026-12-21: 日本語の台詞の基準の速さ(ja223.JA_RATE=1.15)。基準 .95 で呼ばれた行だけ置きかえる(A.rate) */   /* タスク222: 賢者の行は、声が鳴りはじめるのをここまで待つ(最初の1行は SDK・トークンの読み込みがあり 4.5 秒では間に合わないことがある)。間に合わなければ字幕だけ */
 /* 2026-12-21(キング決定): ルルの日本語は、羽田より前の案内の文(map.ja.luok)だけ。声は map.ja.lu(Aoi・速さ1.15・ピッチ+5%)。ほかの日本語の文は今までどおり字幕だけ */
 A.luJa=function(text){var J=A.map.ja;if(!J||!J.lu||!J.lu.v||!Array.isArray(J.luok)||J.luok.indexOf(String(text))<0)return null;return {v:J.lu.v,p:J.lu.p||'',r:+J.lu.r||1,ja:1,luja:1}};
 A.voiceOf=function(sp){
  if(!sp)return null;sp=A.ALIAS[sp]||sp;if(sp==='lulu'&&A.declT()){sp=A.declT()}   /* タスク208: 宣言の相手は、選んだ先生の声(未選択ならルルのまま) */
  if(sp==='lulu'){var L=A.dec.lulu;return L&&L.v?{v:L.v,p:L.p||'',r:L.r,lu:1}:null}
  if(sp.indexOf('pa_')===0){var PV=(A.map.pa||{})[sp.slice(3)];return PV?{v:PV.v,p:'',r:PV.r}:null}   /* 2026-12-26: 放送の声(pa_ann=館内放送・pa_cap=機長)。voice_data.PA_VOICE の1か所 */
  if(sp.indexOf('tch_')===0){var TC=(A.map.tch||{})[sp.slice(4)];return TC?{v:TC.v,p:'',r:TC.r}:null}   /* タスク208: 英語スクールの先生(声・速さは tch の表) */
  var m=A.map.sp||{},pt=A.map.pitch||{},rt=A.map.rate||{},v=m[sp];
  if(v)return {v:v,p:pt[sp]||'',r:rt[sp]||0,ml:(A.map.ml&&A.map.ml[sp])?1:0};   /* 2026-12-20: ml=多言語の声(韓国・日本・中国の旅行者)。英語として読ませる(ssml の lang) */
  var S=(typeof G!=='undefined')?G.scene:null,c=S&&A.country(S.vid);
  if(c&&m[c+':'+sp])return {v:m[c+':'+sp],p:pt[c+':'+sp]||'',r:rt[c+':'+sp]||0};   /* 2026-12-15: 国つきの鍵もピッチを引く(サンタ rvn:r_santa の低め。ほかの国つきの鍵にピッチの指定はないので変わらない) */
  return null};
 /* タスク135(原則2): プロ役(CA・入国審査・空港係員・ホテル・案内・駅員など)は通常の速さ(map.rate=1)。NPC標準の .95 で呼ばれたときだけ置きかえる(わざとゆっくり頼む .8 などはそのまま)。地元の人の役は .95 のまま */
 /* タスク170: ルルのおてほん・台詞の「基準の速さ」。本編のNPC標準 .95 と同じ値で、ルルでは決定値 1.15 に置きかえられる。ルルを読む経路は、わざとゆっくりにする所(口の実演 rateDemo など)以外、この値で呼ぶ。
    タスク171: 値は voice_data.py の LULU.base(1か所)から */
 A.luStd=+A.dec.lulu.base||.95;
 /* タスク173: 相槌(発音のあとの「Understood.」「Oh, close!」。say(th,…) の経路)の速さ。話し相手がルルのときは基準 A.luStd(→ A.rate が決定値 1.15 に置きかえる)で、
    ふつうの台詞と同じ速さにする(ルルの声は元がゆっくりで、相槌だけ遅いと会話のリズムが崩れる。キング決定 2026-12-11)。人間のNPC(スタッフなど)は従来どおり 1.0。値の直書きはせず voice_data.py の LULU(決定値)だけを参照 */
 A.ackRate=function(text,pitch){var sp=A.who(text,pitch,'npc'),vo=sp?A.voiceOf(sp):null;return(vo&&vo.lu)?A.luStd:1};
 A.rate=function(vo,rate){
  if(vo&&vo.lu){var L=A.dec.lulu;return Math.abs((+rate||1)-A.luStd)<.001?L.r:rate}   /* タスク171: ルルは決定値(dec)から。基準 .95 で呼ばれた台詞が 1.15。ほかの速さ(口の実演 .85・ゆっくり言い直し)はそのまま */
  return(vo&&vo.r&&Math.abs((+rate||1)-.95)<.001)?vo.r:rate};
 /* だれの声か。null なら Azure にしない */
 A.who=function(text,pitch,who){var r=A.who0(text,pitch,who);return(r&&A.ALIAS[r])||r};   /* タスク222: 夢の賢者('dream')も 'sage' */
 A.who0=function(text,pitch,who){
  var S=(typeof G!=='undefined')?G.scene:null;
  if(who==='king')return null;
  if(who==='lulu')return 'lulu';
  if(who==='npc'&&typeof G!=='undefined'&&G.camp)return 'lulu';
  if(who==='npc')return S&&S.lastSp?S.lastSp:null;
  if(who)return who;
  if(typeof G!=='undefined'&&G.camp)return 'lulu';
  if(Math.abs(pitch-1.35)<.01||Math.abs(pitch-1.75)<.01)return 'lulu';
  return null};
 /* タスク164: 弱形。weakOn のあいだ(口の形の流れ=mouth.js が入れる/切る)だけ、1語だけの「a」「of」を文中の音で読む。Azure は IPA(ph)、端末の読み上げは置きかえ語(nat)。本編・ほかの画面は weakOn=false のまま */
 A.weakOn=false;A.weak={a:'ə',of:'əv'};A.weakNat={a:'uh'};
 A.weakKey=function(text){var t=String(text==null?'':text).trim();return /^[A-Za-z]+$/.test(t)?t.toLowerCase():''};
 A.withWeak=function(vo,text){var k=A.weakKey(text);return(vo&&A.weakOn&&k&&A.weak[k])?{v:vo.v,p:vo.p,r:vo.r,lu:vo.lu,ph:A.weak[k]}:vo};
 A.natText=function(text){var k=A.weakKey(text);return(A.weakOn&&k&&A.weakNat[k])?A.weakNat[k]:text};
 /* 先読み用: say() が実際に使う(声・速さ)を同じ式で返す。使えないときは null */
 A.prep=function(text,rate,pitch,who){var sp=A.who(text,pitch,who),vo=sp?A.voiceOf(sp):null;if(!vo||!A.enabled())return null;return {vo:A.withWeak(vo,text),rate:A.rate(vo,rate)}};
 A.enabled=function(){
  try{return !A.off&&voiceRelayOn()&&PREF.voice>0&&Date.now()>=A.downUntil&&typeof Audio!=='undefined'&&navigator.onLine!==false}catch(e){return false}};
 A.note=function(sp,vo,text,src){A.trace.push({sp:sp||'',v:vo?vo.v:'',t:String(text).slice(0,80),src:src});if(A.trace.length>300)A.trace.shift()};
 A.fail=function(e){A.fails++;if(A.fails>=2){A.fails=0;A.downUntil=Date.now()+60000}};
 A.ok=function(){A.fails=0};

 /* ---- ひとつの再生用の <audio>。最初のタップで無音を鳴らして「再生してよい」状態にする(iOS対策) ---- */
 /* タスク153: Azure側の再生だけ、お手本(端末TTS)と同程度に聞こえるよう小さなゲインを足す。audio.volume は上限1.0なので WebAudio の GainNode で持ち上げる。
    ここ1か所(AZ_GAIN)で調整する。目安 1.2〜1.3(歪みが出ない範囲)。1.0 にすれば従来どおり。SSMLには焼き込まない(キャッシュキーが変わらない)。
    iOSでは AudioContext が止まったままだと無音になるので、動いている(running)と確認できたときだけ <audio> をつなぐ。つながらなければ従来どおり素のまま鳴らす。 */
 var AZ_GAIN=+A.dec.gain||1;   /* タスク171: 値は voice_data.py の AZ_OUT.gain(1か所) */
 function audioEl(){if(!A.audio){A.audio=new Audio();A.audio.preload='auto'}return A.audio}
 function gainCtx(){
  try{if(!A.ctx){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return null;A.ctx=new AC()}
   if(A.ctx.state==='suspended'&&A.ctx.resume){var rp=A.ctx.resume();if(rp&&rp.catch)rp.catch(function(){})}
   return A.ctx}catch(e){return null}}
 function wireGain(a){
  if(A.gainNode||A.gainTried||AZ_GAIN<=1)return;
  var c=gainCtx();
  if(!c||c.state!=='running'||!c.createMediaElementSource||!c.createGain)return;   /* まだ動いていなければ次の再生でもう一度試す */
  A.gainTried=true;
  try{var src=c.createMediaElementSource(a),g=c.createGain();g.gain.value=AZ_GAIN;src.connect(g);g.connect(c.destination);A.gainNode=g}
  catch(e){A.gainNode=null}}
 /* ---- 放送の音(2026-12-26 キング実機「放送特有の少し聞こえづらい音にする(反響、少しこもった放送の音)」) ----
    paGraph(ctx,kind) が、天井のスピーカーを通した音の道を作る: 低い音と高い音を落とす(こもり)→ 中音を持ち上げる(ラッパ型スピーカーのひびき)→ 少しだけ歪ませる → 遠くのスピーカーの遅れ2つ＋広い部屋の反響。
    kind='hall'(空港のロビー)/'cabin'(機内。反響は短い)。言葉は聞き取れる強さにとどめる(恒常テスト test_letterchat1226.py が、帯域・反響・聞き取りやすさ・大きさを測る)。
    ルル・店員など、ほかの声は通さない。反響の素は計算で作る(録音・外部の音は使わない)。毎回同じ音になる */
 var PAK={hall:{hp:360,lp:3100,pk:4.5,rt:1.7,wet:.30,pre:.03,slap:[[.085,.24],[.16,.14]],g:.42},cabin:{hp:420,lp:3300,pk:5,rt:.35,wet:.16,pre:.008,slap:[],g:.5}};
 A.PAK=PAK;
 A.paGraph=function(c,kind){
  var K=PAK[kind]||PAK.hall,i=c.createGain(),o=c.createGain(),x=i;o.gain.value=K.g;
  function bq(t,f,q,g){var b=c.createBiquadFilter();b.type=t;b.frequency.value=f;b.Q.value=q;if(g!=null)b.gain.value=g;x.connect(b);x=b}
  bq('highpass',K.hp,.7);bq('highpass',K.hp,.7);bq('peaking',1650,.9,K.pk);bq('lowpass',K.lp,.7);bq('lowpass',K.lp,.7);
  var ws=c.createWaveShaper(),cv=new Float32Array(1025),n;for(n=0;n<1025;n++){var v=n/512-1;cv[n]=Math.tanh(2.2*v)/Math.tanh(2.2)}ws.curve=cv;x.connect(ws);x=ws;bq('lowpass',3800,.7);   /* 歪みで生まれた高い音も落とす */
  var dry=c.createGain();dry.gain.value=.8;x.connect(dry);dry.connect(o);
  K.slap.forEach(function(s){var d=c.createDelay(1),l=c.createBiquadFilter(),g=c.createGain();d.delayTime.value=s[0];l.type='lowpass';l.frequency.value=2200;g.gain.value=s[1];x.connect(d);d.connect(l);l.connect(g);g.connect(o)});
  var len=Math.floor(c.sampleRate*K.rt),ir=c.createBuffer(1,len,c.sampleRate),h=ir.getChannelData(0),sd=20261226,e=0,lp=0;
  for(n=0;n<len;n++){sd=(sd*1103515245+12345)&0x7fffffff;lp+=.35*((sd/0x3fffffff-1)-lp);h[n]=lp*Math.exp(-6.9*n/len);e+=h[n]*h[n]}
  e=1/Math.sqrt(e||1);for(n=0;n<len;n++)h[n]*=e;
  var pd=c.createDelay(1),cn=c.createConvolver(),wt=c.createGain();cn.normalize=false;cn.buffer=ir;pd.delayTime.value=K.pre;wt.gain.value=K.wet;x.connect(pd);pd.connect(cn);cn.connect(wt);wt.connect(o);
  return {i:i,o:o,g:K.g}};
 /* いま鳴らす声の行き先を決める。fx があれば放送の音の道、無ければそのまま。gainNode が無い(AudioContext が動いていない)ときは、声だけ替わって音はそのまま */
 function route(fx){
  if(!A.gainNode||!A.ctx)return;
  try{var c=A.ctx,P=null;if(fx){A.paN=A.paN||{};P=A.paN[fx];if(!P){P=A.paN[fx]=A.paGraph(c,fx);P.o.connect(c.destination)}}
   A.gainNode.disconnect();
   if(P){P.o.gain.cancelScheduledValues(0);P.o.gain.setValueAtTime(P.g,c.currentTime);A.gainNode.connect(P.i);A.paOn=P}
   else A.gainNode.connect(c.destination)}
  catch(e){try{A.gainNode.connect(A.ctx.destination)}catch(x){}}}
 function unlock(){
  if(A.unlocked||A.cur)return;
  try{var a=audioEl();gainCtx();a.src=SIL;var p=a.play();A.unlocked=true;if(p&&p.catch)p.catch(function(){A.unlocked=false})}catch(e){}}
 try{['pointerdown','touchend','click','keydown'].forEach(function(ev){document.addEventListener(ev,unlock,{capture:true,passive:true})})}catch(e){}
 A.stop=function(){try{if(A.paOn&&A.ctx){A.paOn.o.gain.cancelScheduledValues(0);A.paOn.o.gain.setTargetAtTime(0,A.ctx.currentTime,.05);A.paOn=null}}catch(e){}   /* 放送の反響の残りも、すっと消す */
  try{A.cur=null;A.curWho=null;if(A.audio){A.audio.onended=A.audio.onerror=null;A.audio.pause()}}catch(e){}};
 /* タスク222: 賢者の声と別の声を同時に鳴らさない。賢者の行が始まるときは、鳴っている声(Azure・端末の読み上げ)を止める。
    ほかの人の行が始まるときに賢者の声がまだ鳴っていれば、それも止める(2つの声が重ならない) */
 A.hush=function(sage){try{if(sage||(A.cur&&A.curWho==='sage')){A.stop();if(sage&&typeof speechSynthesis!=='undefined')speechSynthesis.cancel()}}catch(e){}};
 A.play=function(url,onStart,onEnd,onErr,who,fx){
  var a=audioEl(),tok={};A.cur=tok;A.curWho=who||null;
  a.onended=function(){if(A.cur===tok){A.cur=null;onEnd()}};
  a.onerror=function(){if(A.cur===tok){A.cur=null;onErr('audio_error')}};
  try{wireGain(a);route(fx);a.src=url;a.volume=clamp((+PREF.voice||0)/100*(typeof volMul==='function'?volMul(who):1),0,1);   /* 134: 聞こえの音量をそろえる(volMul は本体の VOLX) */a.playbackRate=clamp(+PREF.rate||1,.5,2);try{a.preservesPitch=true;a.webkitPreservesPitch=true}catch(e){}
   var p=a.play();
   if(p&&p.then)p.then(function(){if(A.cur===tok)onStart()},function(e){if(A.cur===tok){A.cur=null;onErr(String(e&&e.name||e))}});
   else onStart()}
  catch(e){A.cur=null;onErr(String(e))}};

 /* ---- 声の合成の文(SSML)。rate は say() の rate(1 が基準)を相対の%にする。ピッチはルルだけ -6% ---- */
 A.ssml=function(vo,text,rate){
  var rp=Math.round(((+rate||1)-1)*100),pr='';
  if(rp)pr+=' rate="'+(rp>0?'+':'')+rp+'%"';
  if(vo.p)pr+=' pitch="'+vo.p+'"';
  var tx=vo.ph?'<phoneme alphabet="ipa" ph="'+esc(vo.ph)+'">'+esc(text)+'</phoneme>':esc(text);   /* タスク164: 文中の弱形(a=ə など)で読ませる語だけ。vo.ph が無ければ従来どおり */
  var body=pr?'<prosody'+pr+'>'+tx+'</prosody>':tx;
  if(vo.ml)body='<lang xml:lang="en-US">'+body+'</lang>';   /* 2026-12-20: 多言語の声は英語として読む(その国の人の英語になる) */
  return '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="'+vo.v.slice(0,5)+'"><voice name="'+vo.v+'">'+body+'</voice></speak>'};
 /* 事前に作った音声ファイルを探すキー(voice_pregen.py と同じ式): sha256(声|ピッチ|rate(小数2桁)|文) の先頭20文字 */
 A.keyStr=function(vo,text,rate){return vo.v+'|'+(vo.p||'')+'|'+(+rate||1).toFixed(2)+'|'+text+(vo.ph?'|ph:'+vo.ph:'')};   /* ph(弱形)つきは別のキー。無ければ従来と同じ式 */
 A.hash=function(s){
  try{if(!(window.crypto&&crypto.subtle&&window.TextEncoder))return Promise.resolve('');
   return crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)).then(function(b){var h='',u=new Uint8Array(b);for(var i=0;i<u.length;i++)h+=('0'+u[i].toString(16)).slice(-2);return h.slice(0,20)},function(){return ''})}
  catch(e){return Promise.resolve('')}};
 A.preBase=function(){try{return (typeof ARTBASE==='string'&&ARTBASE?ARTBASE.replace(/art\/$/,'voice/'):'assets/voice/')}catch(e){return 'assets/voice/'}};
 A.loadMan=function(){
  if(A.manP)return A.manP;
  A.manP=new Promise(function(res){
   try{fetch(A.preBase()+'manifest.json',{cache:'no-cache'}).then(function(r){return r.ok?r.json():{}}).then(function(j){res(j&&typeof j==='object'?j:{})},function(){res({})})}catch(e){res({})}});
  return A.manP};

 A.fmt=function(){try{var m=/[?&]azfmt=(cur|mid|hi)(&|$)/.exec(location.search);return m?m[1]:A.dec.fmt}catch(e){return A.dec.fmt}};   /* タスク171: 既定は voice_data.py の AZ_OUT.fmt */   /* タスク153: 既定を hi(48kHz/192kbps)に。?azfmt=mid／cur は比較用に残す */
 /* ---- ライブ合成(Speech SDK。トークンは中継から) ---- */
 A.live=function(vo,text,rate){
  return Promise.all([voiceToken(),voiceSdk()]).then(function(r){
   var tk=r[0],S=r[1];
   return new Promise(function(res,rej){
    var syn,done=false,tm;
    try{var cfg=S.SpeechConfig.fromAuthorizationToken(tk.token,tk.region);
     var OF=S.SpeechSynthesisOutputFormat,AF=A.fmt();cfg.speechSynthesisOutputFormat=(AF==='hi'&&OF.Audio48Khz192KBitRateMonoMp3)||(AF==='mid'&&OF.Audio24Khz160KBitRateMonoMp3)||OF.Audio24Khz48KBitRateMonoMp3;   /* タスク134 ⑥: 出力フォーマットの試作。従来の既定(cur)は 24kHz/48kbps(タスク153で既定は hi に変更)。?azfmt=mid → 24kHz/160kbps、?azfmt=hi → 48kHz/192kbps。同じ場面を各URLで開いて聞き比べる(事前生成ファイルは無いのでライブ合成だけが対象) */
     syn=new S.SpeechSynthesizer(cfg,null)}catch(e){rej('init');return}
    function end(){clearTimeout(tm);try{syn.close()}catch(e){}}
    tm=setTimeout(function(){if(done)return;done=true;end();rej('synth_timeout')},9000);
    try{syn.speakSsmlAsync(A.ssml(vo,text,rate),function(rs){
      if(done)return;done=true;end();
      var good=rs&&rs.reason===S.ResultReason.SynthesizingAudioCompleted&&rs.audioData&&rs.audioData.byteLength>0;
      if(good)res(rs.audioData);else rej('synth_fail')},
     function(err){if(done)return;done=true;end();rej(String(err))})}
    catch(e){if(!done){done=true;end();rej('speak')}}})})};
 function remember(k,url){
  A.cache[k]=url;A.order.push(k);
  while(A.order.length>A.CACHE_MAX){var old=A.order.shift();try{URL.revokeObjectURL(A.cache[old])}catch(e){}delete A.cache[old]}}
 /* 再生できる URL を返す: 端末の中のキャッシュ → 事前に作った音声ファイル → ライブ合成 */
 A.pend={};
 A.get=function(vo,text,rate){
  var ks=A.keyStr(vo,text,rate);
  if(A.cache[ks])return Promise.resolve({url:A.cache[ks],src:'cache'});
  if(A.pend[ks])return A.pend[ks];   /* タスク222: 先読みと本番で同じ行を2回作らない(作っている途中の約束をそのまま使う) */
  var pr=A.pend[ks]=A.get0(vo,text,rate,ks);
  pr.then(function(){delete A.pend[ks]},function(){delete A.pend[ks]});
  return pr};
 A.get0=function(vo,text,rate,ks){
  return A.loadMan().then(function(man){
   return A.hash(ks).then(function(h){
    var f=h&&man&&man[h];
    var viaLive=function(){return A.live(vo,text,rate).then(function(buf){var u=URL.createObjectURL(new Blob([buf],{type:'audio/mpeg'}));remember(ks,u);A.ok();return {url:u,src:'live'}})};
    if(!f)return viaLive();
    return fetch(A.preBase()+f).then(function(r){if(!r.ok)throw 'pre_'+r.status;return r.blob()}).then(function(b){var u=URL.createObjectURL(b);remember(ks,u);return {url:u,src:'pre'}}).catch(viaLive)})})};
 A.warm=function(){if(!A.enabled())return;try{voiceToken().catch(function(){});voiceSdk().catch(function(){})}catch(e){}};
 /* 次の相手の台詞を、いまの台詞を読んでいるあいだに作っておく(待ち時間を減らす。事前ファイルがあれば何も作らない) */
 A.prefetchNext=function(text){
  try{var S=G.scene,T=S&&S.turns&&S.turns[G.ti];if(!T||T.npc!==text||G.camp)return;
   var N=S.turns[G.ti+1];
   if(N&&N.npc&&A.enabled()){var jn=A.jaLine(N.npc,(N.ctx&&N.ctx.sp)||S.lastSp,'npc');if(jn){A.get(jn,N.npc,A.rate(jn,N.fast||.95)).catch(function(){});return}}   /* タスク223: 次が日本語の台詞なら、日本語の声で先に作る(英語の声では作らない) */
   if(!N||!N.npc||!N.ctx)return;
   var vo=A.voiceOf(N.ctx.sp);if(!vo)return;
   A.get(vo,N.npc,A.rate(vo,N.fast||.95)).catch(function(){})}catch(e){}};   /* タスク184: 早口の番は、その速さで作っておく */
 /* タスク222: 賢者の次の行を、いまの行を読んでいるあいだに作っておく(最初の5行など。行が変わるたびに待たない) */
 A.pre=function(sp,text,rate){try{var vo=A.voiceOf(sp);if(!vo||!A.enabled()||!text)return;A.get(vo,text,A.rate(vo,rate)).catch(function(){})}catch(e){}};
 if(!/[?&]check=1(&|$)/.test(location.search||''))setTimeout(function(){try{A.warm()}catch(e){}},2000);   /* 2026-12-21: チェックモード(?check=1)では先に中継へ行かない(遊ぶ人のページは今までどおり) */
 return A})();

/* 従来の say()(ブラウザの読み上げ)は sayNative に名前を変えてある(build.py)。say() は、声が決まった話者だけ Azure で読み、できなければ sayNative へ。 */
/* ===== 話者ハイライトの土台(タスク140): いま声を出している人の絵を光らせる =====
   TARGETS にある話者だけが光る(いまはルルだけ)。ほかの話者へ広げるときは TARGETS に足し、その人を描く所を artLit(art.js)で包む。
   say() が始めたら点き、読み終わり・stopSay()・次の発話で消える。st=その発話の sayTok(別の経路の読み上げに割りこまれたら消える)。body には spk-話者 のクラス(DOM の絵は CSS で光らせる)。 */
var SPK={TARGETS:{lulu:1},who:null,k:0,st:0,
 start:function(w){this.k++;this.who=this.TARGETS[w]?w:null;this.st=-1;this.sync();return this.k},
 end:function(k){if(k===this.k){this.who=null;this.sync()}},
 off:function(){this.k++;this.who=null;this.sync()},
 lit:function(w){return (this.who===w&&(this.st===-1||this.st===sayTok))||(w==='lulu'&&typeof CRYS!=='undefined'&&!!CRYS.lit&&CRYS.lit())},   /* 2026-12-16: 手紙の声の水晶玉ができたら、喋っていなくてもルルが光る(crystal.js の lit。カール・練習・ポケットの画面では光らない) */
 sync:function(){try{var s=this;Object.keys(s.TARGETS).forEach(function(w){document.body.classList.toggle('spk-'+w,s.lit(w))})}catch(e){}}};
setInterval(function(){SPK.sync()},200);
function say(text,rate,pitch,done,who){
 var k=SPK.start(AZV?AZV.who(text,pitch,who):null);
 sayVoiced(text,rate,pitch,function(){SPK.end(k);if(done)done()},who);
 if(k===SPK.k){SPK.st=sayTok;SPK.sync()}}
/* タスク222: 賢者の行で Azure の声(Alfie)が鳴らせないときは、端末の読み上げ(別の声)に切り替えず、字幕だけで進む。
   声の長さの目安だけ待って done を返す(場面は止まらない)。賢者の声は最初から最後まで Alfie だけ */
function sayQuiet(text,rate,done,my,ms){
 if(my==null)my=++sayTok;
 if(ms==null)ms=Math.max(1500,Math.min(15000,Math.round(String(text).length*(AZV&&AZV.isJa&&AZV.isJa(text)?150:75)/Math.max(.5,+rate||1))));   /* タスク223: 日本語の字幕は1文字150ミリ秒(読む時間) */
 setTimeout(function(){if(my===sayTok&&done)done()},ms)}
function paM26(on){try{if(typeof paMark==='function')paMark(on)}catch(e){}}   /* 放送の印(🔊)。放送の無いページ(エンディング等)には無い */
function sayVoiced(text,rate,pitch,done,who){
 var pf=AZV&&AZV.paNext||'';if(AZV)AZV.paNext='';   /* 2026-12-26: 放送の行(paSay が印を付ける) */
 if(!AZV)return sayNative(text,rate,pitch,done,who);
 var sp=AZV.who(text,pitch,who),vo=sp?AZV.voiceOf(sp):null,sg=AZV.isSage(sp);
 var lj=(sp==='lulu'&&AZV.isJa(text))?AZV.luJa(text):null;   /* 2026-12-21(キング決定): ルルの日本語は、羽田より前の案内の文(LULU_JA)だけ Aoi の声で読む */
 if(sp==='lulu'&&AZV.isJa(text)&&!lj){AZV.note(sp,null,text,'quiet:lulu-ja');return sayQuiet(text,rate,done)}   /* 2026-12-16(KING 実機): ルルは日本語を話さない。ルルに日本語の文が来ても声は付けず、字幕だけで進む(英語の声で日本語を読む・日本語の声に替える、のどちらもしない) */
 var jq=lj||AZV.jaLine(text,sp,who);if(jq)vo=jq;   /* タスク223: 日本語の台詞は日本語の声(端末の読み上げにはしない) */
 if(jq&&jq.pa)pf='hall';
 AZV.hush(sg);   /* タスク222: 賢者の声と別の声を重ねない */
 if(!vo||!AZV.enabled()){
  if(sg||jq||pf){AZV.note(sp,vo,text,'quiet');return sayQuiet(text,rate,done)}   /* 放送も端末の声にしない(お手本と同じ声になるため)。字幕だけ */   /* タスク222: 賢者は端末の声にしない。タスク223: 日本語の行も */
  AZV.note(sp,vo,text,'native');return sayNative(AZV.natText(text),rate,pitch,done,who||sp)}
 vo=AZV.withWeak(vo,text);
 var my=++sayTok,fired=false,started=false,guard,endT;
 function fin(){if(fired||my!==sayTok)return;fired=true;clearTimeout(guard);clearTimeout(endT);if(pf)paM26(0);if(done)done()}
 function toNative(why){   /* 静かに従来の読み上げへ。sayNative が done を受け持つ */
  if(fired||my!==sayTok)return;fired=true;clearTimeout(guard);clearTimeout(endT);AZV.stop();AZV.fail(why);
  if(sg||jq||pf){AZV.note(sp,vo,text,'quiet:'+why);sayQuiet(text,rate,done,my,why==='slow'?0:null);return}   /* タスク223: 日本語の行も字幕だけ */   /* タスク222: 賢者は別の声に切り替えず、字幕だけ(待った後なら、すぐ次へ) */
  AZV.note(sp,vo,text,'fallback:'+why);
  var k=SPK.k;sayNative(AZV.natText(text),rate,pitch,done,who||sp);if(k===SPK.k){SPK.st=sayTok;SPK.sync()}}
 guard=setTimeout(function(){if(!started)toNative('slow')},sg?AZV.SAGE_START_MS:(jq||pf?AZV.JA_START_MS:AZV.START_MS));
 AZV.get(vo,text,AZV.rate(vo,rate)).then(function(g){
  if(fired||my!==sayTok)return;
  AZV.play(g.url,function(){started=true;clearTimeout(guard);if(pf)paM26(1);AZV.note(sp,vo,text,g.src);
    endT=setTimeout(fin,text.length*110+8000)},   /* 'ended' が来ないときの保険 */
   fin,function(e){if(started)fin();else toNative(e)},sg?'sage':(who||sp),pf)   /* タスク222: 賢者の行は、どの経路(npc/sage)で呼ばれても賢者の音量 */
 },function(e){toNative(String(e))});
 if(who==='npc')AZV.prefetchNext(text)}
function sayNpc(text,rate,pitch,done){return say(text,rate,pitch,done,'npc')}
function sayLulu(text,rate,pitch,done){return say(text,rate,pitch,done,'lulu')}
function sayAs(sp,text,rate,pitch,done){return say(text,rate,pitch,done,sp)}
