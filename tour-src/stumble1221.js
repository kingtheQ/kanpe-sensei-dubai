/* ===== 2026-12-21(羽田の短縮 候補3・キング決定): オープニングの語りから移した「言えないときは、ルルが助けてくれます。」 =====
   旅のなかで初めてつまずいた(発音が7割未満だった)ときに1回だけ、メッセージ枠の下に文字だけ(声なし)で出す。合宿・宣言(発音の記録)では出さない。
   出した印は save.st1221(セーブの中。はじめからでもう一度出る)。6秒で消える(次の台詞に進んでも消える)。 */
var STUMBLE1221='言えないときは、ルルが助けてくれます。';
function stumble1221(){
 try{
  if(G.camp||!G.scene||!G.scene.d||G.scene.d.camp78||save.st1221)return;
  var T=G.scene.turns&&G.scene.turns[G.ti];if(T&&T.diag)return;
  save.st1221=1;storeSave();
  if(typeof ja223Css==='function')ja223Css();
  var old=document.getElementById('st1221');if(old)old.remove();
  var p=el('p','lu223');p.id='st1221';p.setAttribute('lang','ja');p.textContent=STUMBLE1221;
  var m=$m('msgText');if(m&&m.parentNode)m.parentNode.insertBefore(p,m.nextSibling);
  setTimeout(function(){try{p.remove()}catch(e){}},6000)}catch(e){}}
