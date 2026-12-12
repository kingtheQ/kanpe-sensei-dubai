/* ===== カールおじさんのテーマ(タスク167): 登場のたびに毎回同じ短いモチーフを鳴らす。差し替えはこのファイルだけ =====
   ・ゲームの流儀(少ない音数・チップ音・ドライ。残響なし)。音は既存の効果音の部品(Snd.notes。四角波/三角波・強化合宿のクリア音と同じ作り)で鳴らす。
   ・音の ON/OFF・BGM の音量(せってい)に従う(BGM と同じ出口 master を通る)。音がオフなら鳴らない。
   ・差し替え方:
     (1) 音を変える  … 下の CARL_THEME.notes を書きかえる。1行 = [始まり(秒), 音の高さ(MIDI番号 60=ド4), 長さ(秒), 波形, 音量]
     (2) 録音や作曲ファイルにする … tour/assets/audio/ などに mp3 を置き、CARL_THEME.file にそのパス(ページからの相対)を入れる。
         file があれば notes は使わない(読めなかったときだけ notes で鳴らす)。
   ・初版: メロディ8音(四角波)＋低音3音(三角波)＝11音・約1.7秒。
     「タタタ・ターン」と上がって目の前に現れ、「トッ・トッ・トッ」と杖で下りてきて「ポーン」と落ち着く。 */
var CARL_THEME={
 file:'',
 vol:.08,
 notes:[
  [0.00,67,.09,'square'],[0.10,72,.09,'square'],[0.20,76,.09,'square'],[0.30,79,.20,'square'],   /* ソ・ド・ミ・ソ(上がって現れる) */
  [0.62,77,.11,'square'],[0.80,74,.11,'square'],[0.98,71,.11,'square'],                          /* ファ・レ・シ(杖でとことこ) */
  [1.20,72,.50,'square'],                                                                         /* ド(落ち着く) */
  [0.30,48,.26,'triangle',.11],[0.98,43,.18,'triangle',.11],[1.20,48,.50,'triangle',.11]           /* 低音 */
 ]};
/* 鳴らす。鳴らせたら true */
function carlTheme(){
 var T=CARL_THEME;
 if(T.file){try{var on=localStorage.getItem('kd_snd')!=='off';if(on){var a=new Audio(T.file);a.volume=Math.max(0,Math.min(1,(PREF.bgm==null?70:PREF.bgm)/100));
  var p=a.play();if(p&&p.catch)p.catch(function(){carlThemeChip()});carlTheme.last={src:'file'};return true}}catch(e){}}
 return carlThemeChip()}
function carlThemeChip(){
 var T=CARL_THEME,L=T.notes.map(function(n){return [n[0],440*Math.pow(2,(n[1]-69)/12),n[2],n[3]||'square',n[4]||T.vol]});
 var ok=false;try{ok=!!(typeof Snd!=='undefined'&&Snd.notes&&Snd.notes(L))}catch(e){}
 carlTheme.last={src:'chip',n:L.length,ok:ok,len:Math.max.apply(null,T.notes.map(function(n){return n[0]+n[2]}))};
 return ok}

/* ===== タスク200: 先生ルルが現れる合図の音(短いチャイム・3音・約0.5秒)。差し替えはここだけ =====
   カールのテーマと同じ作り(Snd.notes・音の ON/OFF とBGM の出口に従う)。1行 = [始まり(秒), 音の高さ(MIDI番号), 長さ(秒), 波形, 音量] */
var CARL_TEACH_CHIME={vol:.09,notes:[[0,79,.09,'triangle'],[.10,83,.09,'triangle'],[.20,88,.30,'triangle']]};   /* ソ・シ・ミ(上がって「ピロリン」) */
function carlTeachChime(){
 var T=CARL_TEACH_CHIME,L=T.notes.map(function(n){return [n[0],440*Math.pow(2,(n[1]-69)/12),n[2],n[3]||'triangle',n[4]||T.vol]});
 var ok=false;try{ok=!!(typeof Snd!=='undefined'&&Snd.notes&&Snd.notes(L))}catch(e){}
 carlTeachChime.last={n:L.length,ok:ok,len:Math.max.apply(null,T.notes.map(function(n){return n[0]+n[2]}))};
 return ok}
