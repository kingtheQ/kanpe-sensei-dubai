/* ===== タスク240: 新しい絵(1536×960)の場面の「話している人」と、場面の切り替え =====
   1) 話す人の場所を、描いたときに控える: ルル=artLit('lulu',…) の箱 / キング=キングの絵(…king-…)を artSpr・artSprH で描いた箱 /
      話し相手=頭の上の「…」(artBubble)の場所から足もとの線までの箱(同じ場面のあいだ覚えておく。相手はほとんど動かない)。
   2) 毎コマ、絵を描き終えたあとに、話す人のまわりだけ明るいまま、ほかを暗くする(talk240.js の dimPaint240)。
   3) 場面の切り替え(キング 2026-12-15「場面の切り替え時に昔のビット画が瞬間的に入る。全場面の切り替えを確認して直す」):
      会話のあいだの暗転(ANIM.fade)と間(ANIM.wait)は、今までは絵を止めて古いドットの画面に落としてから暗転していた。
      絵の場面では、絵を描いたまま、その上に同じ暗転を重ねる(ドットの画面を出さない)。絵が読めない場面だけ今までどおりドットで暗転。 */
var REC240={lulu:null,king:null},NPC240=null,ARTB240=null;
function rec240(k,cx,by,w,h){REC240[k]={x:cx,by:by,w:w,h:h}}
(function(){
 var al=artLit;artLit=function(who,cx,by,w,h,draw){if(who==='lulu')rec240('lulu',cx,by,w,h);return al.apply(this,arguments)};
 var ap=artLitPoly;artLitPoly=function(who,pts){if(who==='lulu'&&pts&&pts.length){var x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;pts.forEach(function(p){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1])});rec240('lulu',(x0+x1)/2,y1,x1-x0,y1-y0)}return ap.apply(this,arguments)};
 function isKing(img){var s=String(img&&img.src||'').split('/').pop();return /^(?:[a-z0-9]+-)?king-/.test(s)}
 var s1=artSpr;artSpr=function(img,cx,by,flip){if(isKing(img))rec240('king',cx,by,img.naturalWidth,img.naturalHeight);return s1.apply(this,arguments)};
 var s2=artSprH;artSprH=function(img,cx,by,h,flip){if(isKing(img))rec240('king',cx,by,Math.round(img.naturalWidth*h/img.naturalHeight),h);return s2.apply(this,arguments)};
 var bb=artBubble;artBubble=function(cx,cy){
  if(TALK240.w==='npc'){var top=cy+18,foot=ARTB240!=null&&ARTB240>top+120?ARTB240:top+300,h=foot-top,w=h*.42;NPC240={x:cx-w*.3,by:foot,w:w,h:h,sid:G.sid}}
  return bb.apply(this,arguments)};
 var af=ARTframe;ARTframe=function(S,A0,dt){
  REC240.lulu=REC240.king=null;
  var cf0=null;try{var id0=(S&&typeof artIdFor==='function')?artIdFor(S):null;cf0=id0&&ART[id0];ARTB240=cf0&&cf0.base!=null?cf0.base:null}catch(e){ARTB240=null}
  var fade=A0&&S&&S.anim&&(A0===ANIM.fade||A0===ANIM.wait),ok=af(S,fade?null:A0,dt);
  if(!ok||!ARTSHOW)return ok;
  talkPoll240();
  var w=focusW240(),b=w==='lulu'?REC240.lulu:w==='king'?REC240.king:(w==='npc'&&NPC240&&NPC240.sid===G.sid?NPC240:null);
  if(S&&S.anim)b=null;   /* 場面の切り替え(暗転・動き)のあいだは暗くしない */
  var a=focusAlpha240(b);if(b||a>.003)dimPaint240(ca,AW,AH,b||TALK240.box,a);if(b)TALK240.box=b;
  if(fade&&A0===ANIM.fade){var h=S.anim.ms/2000,p=t-S.anim.t0,q=p<h?p/h:Math.max(0,2-p/h);if(q<0)q=0;if(q>1)q=1;ca.save();ca.globalAlpha=q;ca.fillStyle='#05070f';ca.fillRect(0,0,AW,AH);ca.restore()}
  return ok}})();
