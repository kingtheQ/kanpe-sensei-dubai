/* ===== タスク197: UI指摘の残り(177 の 第5・6章) =====
   #7 設定・✕・🌏 を舞台(.stage)から メッセージ枠(#msg)の上辺へ移す(舞台の絵に重ならない)。
   #9 窓口(d.win)の係員の吹き出しは1文まで(089)。複数文の台詞(T.npc と あとの一言 T.rep)は、1文ずつ出して・読み上げる。 */
(function(){
 function move(){var m=document.getElementById('msg');if(!m)return;
  var els=[].slice.call(document.querySelectorAll('#sceneView .stage .setbtn'));   /* タスク239: ✕(exitBtn)は舞台の左上の「マップにもどる」にしたので、もう移さない */
  els.forEach(function(b){m.appendChild(b)})}
 move();setTimeout(move,0);window.addEventListener('load',move);   /* ボタンを作る初期化より先に走っても、あとで必ず移る(何度呼んでも同じ) */
 window.sents197=function(t){return String(t||'').trim().split(/(?<=[.!?])\s+/).filter(Boolean)};
 /* 窓口の場面の台詞を1文ずつ。speak(文, 終わったとき) は呼び出し側の読み上げ(sayNpc / paSay)。1文しかないときは今までと同じ1回 */
 window.stg197=function(text,w,speak,done){
  var S=G.scene,parts=(S&&S.d&&S.d.win)?sents197(text):[String(text||'')],sid=G.sid;if(!parts.length)parts=[String(text||'')];
  (function one(i){
   if(G.sid!==sid)return;
   npcMsg(parts[i],w);spSay=true;
   speak(parts[i],gd(function(){spSay=false;if(G.sid!==sid)return;if(i<parts.length-1)later((window.gap213?gap213('sent',350):350),function(){if(G.sid===sid)one(i+1)});else done()}))})(0)};
 /* 話す番(カンペ・分かれ目)のあいだも、窓口の係員の吹き出しは1文まで: いま問いかけている最後の1文だけを残す */
 function last1(){var S=G.scene,T=S&&S.turns&&S.turns[G.ti];if(!S||!S.d||!S.d.win||!T||!T.npc||npcHide())return;
  var p=sents197(T.npc);if(p.length>1){clearInterval(G.typeTimer);msgText.textContent=p[p.length-1]}}
 var __sc197=showCue;showCue=function(){var r=__sc197.apply(this,arguments);last1();return r};
 function wrapWO(){if(typeof winOpts==='function'&&!winOpts.w197){var o=winOpts;winOpts=function(){var r=o.apply(this,arguments);last1();return r};winOpts.w197=1}}
 wrapWO();setTimeout(wrapWO,0);window.addEventListener('load',wrapWO);
 var __n197=npcTurn;
 npcTurn=function(){
  var S=G.scene,T=S&&S.turns&&S.turns[G.ti];
  if(!S||!S.d||!S.d.win||!T||!T.npc||sents197(T.npc).length<2)return __n197.apply(this,arguments);
  clearPanel();G.phase='npc';if(T.ctx)applyCtx(T.ctx);
  who.textContent=T.ctx?T.ctx.who:S.d.who;spSay=true;panel.appendChild(el('div','stat',''));
  stg197(T.npc,who.textContent,function(t,cb){(paTurn(S,T)?paSay:sayNpc)(t,T.fast||.95,S.pitch,cb)},function(){if(G.phase==='npc')later((window.gap213?gap213('cue',250):250),showCue)})};
})();
