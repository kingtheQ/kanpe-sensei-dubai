/* ===== リズムのテーブル(rhythmtable.js)を、ゲームにつなぐ所(2026-12-25・試作) =====
 *  - 入口: ナイロビの英会話カフェ(nbo_eikaiwa1)のメニューに1行(cafe242.js の menu)。終わると先生のメニューへ戻る。
 *  - 音声認識は voice.js の micGate1224 を通した SR だけを使う(「こえを ださない モード」では開かない)。
 *  - 設定に1行: 引っかかった単語の記録(kanpe-rtable-v1)だけを消す。旅の記録・ほかの発音の記録にはさわらない。
 *  - 進行・日付・お金・「済み」には何も足さない。 */
(function(){
 var KEY='kanpe-rtable-v1';
 RTABLE.MENU="Let's play at the rhythm table.";
 RTABLE.want=function(S){return !!S&&S.vid==='nbo_eikaiwa1'};
 RTABLE.enter=function(back){
  var S=G.scene,sid=G.sid,st=document.querySelector('#sceneView .stage');if(!S||!st){back();return}
  clearPanel();G.phase='rtable';G.kick=null;G.mute=null;
  function live(){return G.sid===sid&&G.view==='scene'&&G.phase==='rtable'}
  RTABLE.open({stage:st,panel:panel,art:ARTBASE,clap:RHY_CLAP,key:KEY,alive:live,
   SR:function(){return SR||null},silent:function(){return !!PREF.silent},
   clapVol:function(){return rhySoundOff()?0:PREF.beat/80},voiceVol:function(){return PREF.voice/100},
   duck:function(b){Snd.duck(b)},paused:function(){return !$m('setView').hidden},
   msg:function(t,w){setMsgInstant(t,w)},tname:whoNow(),
   pick:function(t,next){var ok=false;function k(){if(ok)return;ok=true;if(live())next()}sayD(t,.9,1,k);setTimeout(k,6000)},
   done:function(){if(!live())return;clearPanel();back()}})};
 /* せってい: 「こえの おくりさき」のいちばん下に1行 */
 var v0=voiceSetSection;
 voiceSetSection=function(b){
  v0(b);var s=b.lastElementChild;if(!s)return;
  var T='リズムの きろくを けす',x=el('button','btn sub',T),armed=false;x.type='button';x.id='rtClear';
  x.addEventListener('click',function(){
   if(!armed){armed=true;x.textContent='ほんとうに けす？ もういちど おす';setTimeout(function(){if(armed){armed=false;x.textContent=T}},4000);return}
   RTABLE.REC(KEY).clear();armed=false;x.textContent='けしました'});
  s.appendChild(x);s.appendChild(el('div','dd2','リズムのテーブルで ひっかかった 単語だけ 消します。旅の記録と、ほかの発音の記録は そのままです'))}})();
